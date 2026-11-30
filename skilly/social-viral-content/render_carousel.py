#!/usr/bin/env python3
"""Render Instagram karuselu Uptoai: slides.json -> 1.png..n.png (1080x1350) + carousel.pdf.

Pouziti: python3 render_carousel.py slides.json vystupni/slozka/
"""
import html
import json
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

W, H = 1080, 1350

THEMES = {
    "light": {"bg": "#F7F5F0", "ink": "#0E1116", "muted": "#6B7079", "card": "#FFFFFF", "line": "#DEDAD1"},
    "dark": {"bg": "#0D0F1F", "ink": "#E9ECEF", "muted": "#9299AA", "card": "#131628", "line": "#1E2340"},
}
ACCENT, ACCENT2 = "#2DBF4A", "#0BCB91"

CSS = """
@import url('https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600;9..144,700&family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@500&display=swap');
*{box-sizing:border-box;margin:0;padding:0}
body{width:%(W)spx;height:%(H)spx;background:%(bg)s;color:%(ink)s;font-family:Inter,sans-serif;overflow:hidden}
.s{position:relative;width:100%%;height:100%%;padding:110px 96px 150px;display:flex;flex-direction:column;justify-content:center;gap:44px}
.bar{position:absolute;top:0;left:0;height:14px;background:linear-gradient(90deg,%(a)s,%(a2)s)}
h1{font-family:Fraunces,serif;font-weight:700;font-size:%(h1)spx;line-height:1.04;letter-spacing:-0.02em}
h2{font-family:Fraunces,serif;font-weight:700;font-size:72px;line-height:1.08;letter-spacing:-0.01em}
.sub{font-size:44px;line-height:1.3;color:%(muted)s;font-weight:500}
.body{font-size:46px;line-height:1.38;font-weight:400}
.body b,.acc{color:%(a)s;font-weight:600}
.kicker{font-family:'JetBrains Mono',monospace;font-size:30px;color:%(a)s;letter-spacing:.08em;text-transform:uppercase}
.code{font-family:'JetBrains Mono',monospace;font-size:32px;line-height:1.45;background:%(card)s;border:2px solid %(line)s;border-left:10px solid %(a)s;border-radius:18px;padding:34px 38px;white-space:pre-wrap}
.big{font-family:Fraunces,serif;font-weight:700;font-size:200px;line-height:1;color:%(a)s}
.cta{background:%(a)s;color:#fff;border-radius:28px;padding:54px 56px;font-size:50px;line-height:1.3;font-weight:600}
.foot{position:absolute;left:96px;right:96px;bottom:64px;display:flex;justify-content:space-between;font-size:28px;color:%(muted)s;font-weight:500}
.swipe{color:%(a)s;font-weight:600}
"""


def esc(t):
    # povoli **tucne** jako zvyrazneni akcentem
    t = html.escape(t or "")
    parts = t.split("**")
    return "".join(f"<b>{p}</b>" if i % 2 else p for i, p in enumerate(parts)).replace("\n", "<br>")


def slide_html(s, i, n, theme, handle):
    t = s.get("type", "text")
    title, body = s.get("title", ""), s.get("body", "")
    inner = ""
    if t == "hook":
        size = 132 if len(title) < 40 else 108
        inner = f'<h1 style="font-size:{size}px">{esc(title)}</h1>'
        if s.get("subtitle"):
            inner += f'<p class="sub">{esc(s["subtitle"])}</p>'
    elif t == "result":
        inner = f'<div class="big">{esc(title)}</div><p class="body">{esc(body)}</p>'
    elif t == "cta":
        inner = f'<h2>{esc(title)}</h2><div class="cta">{esc(body)}</div>'
    else:
        if s.get("kicker"):
            inner += f'<div class="kicker">{esc(s["kicker"])}</div>'
        inner += f"<h2>{esc(title)}</h2>"
        if body:
            inner += f'<p class="body">{esc(body)}</p>'
        if s.get("code"):
            inner += f'<div class="code">{html.escape(s["code"])}</div>'
    swipe = '<span class="swipe">Posuň dál →</span>' if i < n else f"<span>{i}/{n}</span>"
    progress = f'<div class="bar" style="width:{i / n * 100:.1f}%"></div>'
    css = CSS % {**theme, "W": W, "H": H, "a": ACCENT, "a2": ACCENT2, "h1": 120}
    return (
        f'<!doctype html><html lang="cs"><head><meta charset="utf-8"><style>{css}</style></head>'
        f'<body><div class="s">{progress}{inner}<div class="foot"><span>{html.escape(handle)}</span>{swipe}</div></div></body></html>'
    )


def main():
    spec = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    out = Path(sys.argv[2])
    out.mkdir(parents=True, exist_ok=True)
    slides = spec["slides"]
    handle = spec.get("handle", "Adam | Uptoai")
    n = len(slides)
    with sync_playwright() as p:
        b = p.chromium.launch()
        page = b.new_page(viewport={"width": W, "height": H}, device_scale_factor=1)
        pdf_pages = []
        for i, s in enumerate(slides, 1):
            theme = THEMES[s.get("theme", spec.get("theme", "light"))]
            doc = slide_html(s, i, n, theme, handle)
            page.set_content(doc, wait_until="networkidle")
            page.evaluate("document.fonts.ready")
            page.screenshot(path=str(out / f"{i}.png"))
            pdf_pages.append(doc)
        # carousel.pdf pro LinkedIn dokument
        joined = "".join(
            f'<iframe srcdoc="{html.escape(d)}" style="width:{W}px;height:{H}px;border:0;display:block;page-break-after:always"></iframe>'
            for d in pdf_pages
        )
        page.set_content(f'<html><body style="margin:0">{joined}</body></html>', wait_until="networkidle")
        page.wait_for_timeout(800)
        page.pdf(path=str(out / "carousel.pdf"), width=f"{W}px", height=f"{H}px", print_background=True,
                 margin={"top": "0", "bottom": "0", "left": "0", "right": "0"})
        b.close()
    print(f"OK {n} slidu -> {out}")


if __name__ == "__main__":
    main()
