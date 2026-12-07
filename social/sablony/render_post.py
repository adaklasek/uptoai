#!/usr/bin/env python3
"""Jednotný renderer postů Uptoai (od 1. 12. 2026). Čte OBSAHOVÝ PODKLAD, nikdy ne hotové texty z hlavy.

Použití:
  python3 social/sablony/render_post.py obsah/social/podklady/<datum>-<slug>.md social/ig/<datum>-<slug>

Podklad je markdown, jehož první blok ```json obsahuje {"sablona","format","slides":[...]}.
Výstup: 1.png ... n.png + carousel.pdf + slides.json (kopie).

Pravidla (z feedbacku Adama, viz skilly/social-viral-content):
- vše vystředěné (texty, čísla v kroužcích, texty v boxech),
- reálné ikony nástrojů ze social/sablony/ikony/<klic>.svg (chybí-li, vznikne písmenkový odznak a lint to nahlásí),
- žádné akce, které Instagram nemá (uložit na později jako tlačítko, zkopíruj),
- lint pravopisu a zakázaných frází před renderem.
Značka: Upto + tučné ai.
"""
import base64, html, json, pathlib, re, sys
from playwright.sync_api import sync_playwright

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
CHROME = "/opt/pw-browsers/chromium-1243/chrome-linux64/chrome"
ICONS = HERE / "ikony"
PAPER, INK, HL, PT, DARK = "#F2F1ED", "#111111", "#DDF7A1", "#1F6B3A", "#0D0F1F"
GRN = "#2DBF4A"

FORBIDDEN = [  # (regex, vysvětlení)
    (r"napi č", "pravopis: napiš"), (r"—", "em dash"), (r"(?i)uložit na později", "neexistující akce na IG"),
    (r"(?i)okop[ií]r", "kopírování na IG neexistuje"), (r"(?i)zkop[ií]ruj", "kopírování na IG neexistuje"),
    (r"(?i)\bpřipnuto\b", "„Připnuto“ do postu nepatří"), (r"(?i)reels?\s*·", "popisek formátu v obálce reelsu nepatří"),
    (r"(?i)\b(click|swipe)\b", "česky: klikni, posuň"),
]
NAMES = {"gmail": "Gmail", "gcal": "Kalendář", "gdrive": "Disk", "gsheets": "Tabulky", "gmeet": "Meet", "gdocs": "Dokumenty",
         "notion": "Notion", "airtable": "Airtable", "calendly": "Calendly", "trello": "Trello", "asana": "Asana", "figma": "Figma",
         "buffer": "Buffer", "stripe": "Stripe", "make": "Make", "n8n": "n8n", "zapier": "Zapier", "claude": "Claude",
         "chatgpt": "ChatGPT", "gemini": "Gemini", "canva": "Canva", "fakturoid": "Fakturoid", "instagram": "Instagram", "whatsapp": "WhatsApp"}
BADGE = {"canva": ("C", "#7D2AE8"), "fakturoid": ("F", "#1F6B3A")}  # dokud není logo v ikony/
missing_icons = set()


def logo_png():
    svg = (ROOT / "logo.svg").read_bytes()
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=CHROME)
        pg = b.new_page(viewport={"width": 400, "height": 400})
        pg.set_content('<body style="margin:0;background:transparent"><img src="data:image/svg+xml;base64,' + base64.b64encode(svg).decode() + '" style="width:400px;height:400px"></body>')
        pg.wait_for_timeout(300)
        png = pg.screenshot(omit_background=True)
        b.close()
    return "data:image/png;base64," + base64.b64encode(png).decode()


def md(t, dark=False):
    """*kurzíva*, ==zvýraznění==, **tučně**; zbytek escapovaný; \\n = nový řádek."""
    t = html.escape(t)
    t = re.sub(r"==(.+?)==", r'<span class="hl">\1</span>', t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
    t = re.sub(r"\*(.+?)\*", r"<i>\1</i>", t)
    return t.replace("\n", "<br>")


def icon(key, size=84):
    f = ICONS / f"{key}.svg"
    if f.exists():
        s = f.read_text()
        s = re.sub(r'\s(width|height)="[^"]*"', "", s, count=2)
        s = re.sub(r'style="[^"]*"', "", s, count=1)
        s = s.replace("<svg ", f'<svg style="width:{size}px;height:{size}px;color:#111" ', 1)
        return s
    missing_icons.add(key)
    ch, col = BADGE.get(key, (key[:1].upper(), "#444"))
    return f'<div style="width:{size}px;height:{size}px;border-radius:{size*0.24}px;background:{col};color:#fff;font:700 {size*0.58}px/1 Inter;display:flex;align-items:center;justify-content:center;padding-bottom:{size*0.04}px">{ch}</div>'


def tile(key, label=None, w=190, last=False, dark=False):
    lab = label or NAMES.get(key, key)
    ring = f"border:4px solid {PT};" if last else "border:2px solid #E1DFD7;"
    return (f'<div class="tile" style="width:{w}px"><div class="tilebox" style="{ring}">{icon(key, 88)}</div>'
            f'<div class="tilelab">{html.escape(lab)}</div></div>')


def svg_action(kind):
    c = "currentColor"
    if kind == "save":
        return f'<svg width="58" height="58" viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="1.8" stroke-linejoin="round"><path d="M6 3h12v18l-6-4.5L6 21z"/></svg>'
    if kind == "follow":
        return f'<svg width="58" height="58" viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="10" cy="8" r="4"/><path d="M2.5 21c.8-4 3.7-6 7.5-6s6.7 2 7.5 6"/><path d="M19 7v6M16 10h6"/></svg>'
    return f'<svg width="58" height="58" viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="1.8" stroke-linejoin="round"><path d="M21 12a8 8 0 0 1-11.6 7.1L3 21l1.9-5.4A8 8 0 1 1 21 12z"/></svg>'


CSS = """
@import url('https://fonts.googleapis.com/css2?family=EB+Garamond:ital,wght@0,500;0,600;1,500;1,600&family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;600&display=swap');
*{box-sizing:border-box;margin:0;padding:0}
body{background:#ccc;font-variant-ligatures:none}
.page{position:relative;overflow:hidden;font-family:Inter,sans-serif;page-break-after:always}
.page.papir{background:%(PAPER)s;color:%(INK)s;--mut:#444;--box:rgba(255,255,255,.78);--line:#111;--acc:%(PT)s}
.page.tma{background:%(DARK)s;color:#E9ECEF;--mut:#A9B0C2;--box:rgba(255,255,255,.07);--line:#E9ECEF;--acc:%(GRN)s}
.grid{position:absolute;inset:0}
.content{position:absolute;left:90px;right:90px;top:110px;bottom:250px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;gap:34px}
.serif{font-family:'EB Garamond',serif;font-variant-numeric:lining-nums;font-weight:600;letter-spacing:-0.01em}
.serif i{font-style:italic;font-weight:500}
.hl{background:%(HL)s;color:%(INK)s;padding:0 .12em;-webkit-box-decoration-break:clone;box-decoration-break:clone}
.tma .hl{background:transparent;color:%(GRN)s;font-style:italic;padding:0}
.kick{font-size:30px;font-weight:700;color:var(--acc);letter-spacing:.14em;text-transform:uppercase}
.body{font-size:42px;line-height:1.4;color:var(--mut);max-width:880px}
.body b{color:inherit;font-weight:700;color:%(INK)s}.tma .body b{color:#fff}
.circle{flex:none;width:112px;height:112px;border-radius:50%%;background:%(INK)s;color:%(PAPER)s;display:flex;align-items:center;justify-content:center;font:600 68px/1 'EB Garamond',serif;padding-bottom:6px}
.tma .circle{background:%(GRN)s;color:%(DARK)s}
.box{background:var(--box);border:2px solid var(--line);border-radius:28px;padding:42px 50px;display:flex;align-items:center;justify-content:center;text-align:center}
.box.lime{background:%(HL)s;border-color:%(HL)s;color:%(INK)s}
.tma .box.lime{background:rgba(45,191,74,.18);border-color:%(GRN)s;color:#fff}
.code{font-family:'Inter',sans-serif;font-weight:500;font-size:38px;line-height:1.55;width:100%%}
.tile{display:flex;flex-direction:column;align-items:center;gap:14px}
.tilebox{width:150px;height:150px;border-radius:34px;background:#fff;display:flex;align-items:center;justify-content:center}
.tilelab{font-size:30px;font-weight:600;white-space:nowrap}
.chain{display:flex;align-items:flex-start;justify-content:center;gap:10px}
.arrow{width:70px;height:150px;display:flex;align-items:center;justify-content:center}
.brand{position:absolute;left:80px;bottom:62px;display:flex;align-items:center;gap:18px;font-size:46px;color:var(--mut);letter-spacing:-.01em}
.brand img{width:88px;height:88px}.brand b{font-weight:800;color:var(--line)}.brand span{font-weight:500}
.next{position:absolute;right:80px;bottom:60px;background:%(INK)s;color:%(PAPER)s;border-radius:60px;padding:26px 34px 26px 52px;font-size:44px;font-weight:700;display:flex;align-items:center;gap:20px}
.tma .next{background:%(GRN)s;color:%(DARK)s}
.next i{width:68px;height:68px;border-radius:50%%;background:%(HL)s;display:flex;align-items:center;justify-content:center;font-style:normal;color:%(INK)s;font-size:46px;font-weight:700;padding-bottom:4px}
""" % dict(PAPER=PAPER, INK=INK, HL=HL, PT=PT, DARK=DARK, GRN=GRN)


def grid_svg(w, h, theme):
    col = "#D9D7CF" if theme == "papir" else "#2A2F4D"
    if theme == "tma":
        pat = f'<circle cx="30" cy="30" r="1.8" fill="{col}"/>'; step = 60
    else:
        pat = f'<path d="M 54 0 L 0 0 0 54" fill="none" stroke="{col}" stroke-width="1"/>'; step = 54
    return f'<svg class="grid" width="{w}" height="{h}"><defs><pattern id="g" width="{step}" height="{step}" patternUnits="userSpaceOnUse">{pat}</pattern></defs><rect width="{w}" height="{h}" fill="url(#g)"/></svg>'


def arrow_svg():
    return f'<svg width="70" height="30" viewBox="0 0 70 30"><path d="M2 15 L56 15" stroke="currentColor" stroke-width="4" stroke-dasharray="2 12" stroke-linecap="round"/><path d="M50 5 L64 15 L50 25" fill="none" stroke="currentColor" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg>'


COVER_GLYPHS = {
 "start": f'<circle cx="-110" cy="0" r="30" fill="none" stroke="{INK}" stroke-width="9"/><path d="M -62 0 L 60 0" stroke="{INK}" stroke-width="8" stroke-dasharray="2 18" stroke-linecap="round"/><path d="M 52 -18 L 72 0 L 52 18" fill="none" stroke="{INK}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/><circle cx="125" cy="0" r="30" fill="{PT}"/>',
 "gift": f'<rect x="-85" y="-25" width="170" height="115" rx="10" fill="none" stroke="{INK}" stroke-width="9" transform="translate(0 -20)"/><rect x="-100" y="-65" width="200" height="40" rx="8" fill="none" stroke="{INK}" stroke-width="9" transform="translate(0 -20)"/><path d="M 0 -85 L 0 70" stroke="{INK}" stroke-width="9"/><circle cx="0" cy="-108" r="20" fill="{PT}"/>',
 "chain": f'<circle cx="-125" cy="0" r="22" fill="{INK}"/><path d="M -90 0 L -38 0" stroke="{INK}" stroke-width="8" stroke-dasharray="2 16" stroke-linecap="round"/><circle cx="0" cy="0" r="22" fill="{INK}"/><path d="M 38 0 L 90 0" stroke="{INK}" stroke-width="8" stroke-dasharray="2 16" stroke-linecap="round"/><circle cx="130" cy="0" r="32" fill="{PT}"/>',
}


def render_slide(s, i, n, theme, logo, w, h):
    t = s["type"]
    last = i == n - 1
    c = []
    if t == "hook":
        if s.get("eyebrow"): c.append(f'<div class="kick">{md(s["eyebrow"])}</div>')
        c.append(f'<div class="serif" style="font-size:{s.get("size",118)}px;line-height:1.04">{md(s["title"])}</div>')
        if s.get("subtitle"): c.append(f'<div class="body" style="font-size:44px">{md(s["subtitle"])}</div>')
        if s.get("chips"): c.append('<div class="chain" style="gap:28px">' + "".join(tile(k, w=150) for k in s["chips"]) + '</div>')
    elif t == "point":
        c.append(f'<div class="circle">{s["n"]}</div>')
        c.append(f'<div class="serif" style="font-size:88px;line-height:1.05;min-height:186px;display:flex;align-items:center;justify-content:center"><span>{md(s["title"])}</span></div>')
        ch = s["chain"]; parts = []
        for k, it in enumerate(ch):
            parts.append(tile(it["icon"], it.get("label"), last=(k == len(ch) - 1)))
            if k < len(ch) - 1: parts.append(f'<div class="arrow">{arrow_svg()}</div>')
        c.append('<div class="chain">' + "".join(parts) + '</div>')
        c.append(f'<div class="box lime" style="padding:26px 54px"><span class="serif" style="font-size:64px;line-height:1.05">{md(s["saves"])}</span></div>')
        if s.get("body"): c.append(f'<div class="body" style="font-size:42px">{md(s["body"])}</div>')
    elif t == "tools":
        if s.get("kicker"): c.append(f'<div class="kick">{md(s["kicker"])}</div>')
        c.append(f'<div class="serif" style="font-size:{s.get("size",96)}px;line-height:1.05">{md(s["title"])}</div>')
        tl = s["tools"]; per = s.get("per_row", 4); rows = [tl[k:k + per] for k in range(0, len(tl), per)]
        c.append('<div style="display:flex;flex-direction:column;gap:30px;align-items:center">' + "".join('<div class="chain" style="gap:26px">' + "".join(tile(k, w=190) for k in r) + '</div>' for r in rows) + '</div>')
        if s.get("body"): c.append(f'<div class="body" style="font-size:38px">{md(s["body"])}</div>')
    elif t in ("text", "steps"):
        if s.get("n"): c.append(f'<div class="circle">{s["n"]}</div>')
        elif s.get("kicker"): c.append(f'<div class="kick">{md(s["kicker"])}</div>')
        c.append(f'<div class="serif" style="font-size:{s.get("size",100)}px;line-height:1.05">{md(s["title"])}</div>')
        if s.get("body"): c.append(f'<div class="body">{md(s["body"])}</div>')
        if s.get("code"):
            c.append(f'<div class="box" style="width:100%"><div class="code">{html.escape(s["code"]).replace(chr(10), "<br>")}</div></div>')
        if s.get("chips"): c.append('<div class="chain" style="gap:26px">' + "".join(tile(k, w=170) for k in s["chips"]) + '</div>')
    elif t == "list":
        if s.get("kicker"): c.append(f'<div class="kick">{md(s["kicker"])}</div>')
        c.append(f'<div class="serif" style="font-size:{s.get("size",96)}px;line-height:1.05">{md(s["title"])}</div>')
        rows = []
        for k, r in enumerate(s["rows"]):
            lime = " lime" if r.get("accent") else ""
            sub = f'<div style="font-size:32px;color:var(--mut);margin-top:8px;font-weight:500">{md(r["sub"])}</div>' if r.get("sub") else ""
            rows.append(f'<div class="box{lime}" style="width:100%;gap:34px;padding:26px 36px"><div style="flex:none;display:flex;background:#fff;border-radius:22px;padding:10px">{icon(r["icon"], 64)}</div><div style="text-align:center;flex:1"><div class="serif" style="font-size:54px;line-height:1.1">{md(r["title"])}</div>{sub}</div></div>')
        c.append('<div style="display:flex;flex-direction:column;gap:22px;width:100%">' + "".join(rows) + '</div>')
        if s.get("body"): c.append(f'<div class="body" style="font-size:38px">{md(s["body"])}</div>')
    elif t == "cover":
        glyph = COVER_GLYPHS[s["glyph"]]
        c.append(f'<div style="width:620px;height:620px;border-radius:50%;background:{HL};display:flex;align-items:center;justify-content:center"><svg width="360" height="200" viewBox="-180 -100 360 200">{glyph}</svg></div>')
        c.append(f'<div class="serif" style="font-size:96px;line-height:1"><i>{md(s["title"])}</i></div>')
    elif t == "result":
        c.append(f'<div class="serif" style="font-size:{s.get("size",270)}px;line-height:1"><span class="hl">{md(s["big"])}</span></div>')
        c.append(f'<div class="serif" style="font-size:84px;line-height:1.08">{md(s["title"])}</div>')
        if s.get("body"): c.append(f'<div class="body" style="font-size:40px">{md(s["body"])}</div>')
    elif t == "cta":
        c.append(f'<div class="serif" style="font-size:{s.get("size",92)}px;line-height:1.06">{md(s["title"])}</div>')
        rows = []
        for k, ln in enumerate(s["lines"]):
            lime = " lime" if k == len(s["lines"]) - 1 else ""
            rows.append(f'<div class="box{lime}" style="width:100%;gap:30px;padding:30px 40px"><div style="flex:none;display:flex">{svg_action(ln["icon"])}</div><div class="serif" style="font-size:50px;line-height:1.12;text-align:center">{md(ln["text"])}</div></div>')
        c.append('<div style="display:flex;flex-direction:column;gap:22px;width:100%">' + "".join(rows) + '</div>')
        if s.get("note"): c.append(f'<div class="body" style="font-size:36px">{md(s["note"])}</div>')
    else:
        raise SystemExit(f"neznámý typ slidu: {t}")
    lbl = "Klepni dál" if h == 1920 else "Posuň dál"
    nxt = '' if (last or s.get("next") is False) else f'<div class="next">{lbl}<i>→</i></div>'
    brand = f'<div class="brand"><img src="{logo}"><div><span>Upto</span><b>ai</b></div></div>'
    zoom = "zoom:1.3;" if h == 1920 else ""
    cont = f'<div class="content" style="{zoom}top:{110 if h == 1350 else 260}px;bottom:{250 if h == 1350 else 330}px">' + "".join(c) + '</div>'
    return f'<div class="page {theme}" style="width:{w}px;height:{h}px">{grid_svg(w, h, theme)}{cont}{brand}{nxt}</div>'


def lint(brief, slides):
    errs = []
    blob = json.dumps(slides, ensure_ascii=False)
    for rx, why in FORBIDDEN:
        for m in re.finditer(rx, blob):
            errs.append(f"{why}: ...{blob[max(0, m.start() - 25):m.end() + 25]}...")
    return errs


def main():
    src = pathlib.Path(sys.argv[1]); out = pathlib.Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
    txt = src.read_text()
    if src.suffix == ".json": data = json.loads(txt)
    else:
        m = re.search(r"```json\s*(\{.*?\})\s*```", txt, re.S)
        if not m: raise SystemExit("v podkladu chybí blok ```json se slidy")
        data = json.loads(m.group(1))
    theme = data.get("sablona", "papir"); fmt = data.get("format", "karusel")
    w, h = (1080, 1920) if fmt in ("reel", "story") else (1080, 1350)
    slides = data["slides"]
    errs = lint(data, slides)
    if errs:
        print("LINT CHYBY:"); [print(" -", e) for e in errs]; raise SystemExit(1)
    logo = logo_png()
    pages = [render_slide(s, i, len(slides), theme, logo, w, h) for i, s in enumerate(slides)]
    doc = f'<!doctype html><html lang="cs"><head><meta charset="utf-8"><style>{CSS}@page{{size:{w}px {h}px;margin:0}}</style></head><body>' + "".join(pages) + '</body></html>'
    (out / "post.html").write_text(doc)
    (out / "slides.json").write_text(json.dumps(data, ensure_ascii=False, indent=1))
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=CHROME)
        pg = b.new_page(viewport={"width": w, "height": h})
        pg.goto((out / "post.html").resolve().as_uri()); pg.wait_for_load_state("networkidle"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(500)
        pg.pdf(path=str(out / "carousel.pdf"), width=f"{w}px", height=f"{h}px", print_background=True, margin={"top": "0", "right": "0", "bottom": "0", "left": "0"})
        for i in range(len(slides)):
            pg.screenshot(path=str(out / f"{i+1}.png"), clip={"x": 0, "y": h * i, "width": w, "height": h}, full_page=True)
        b.close()
    (out / "post.html").unlink()
    if missing_icons: print("POZOR chybí reálné logo (použit odznak):", ", ".join(sorted(missing_icons)), "-> přidej social/sablony/ikony/<klic>.svg")
    print("ok", out, len(slides), "slidů")


if __name__ == "__main__":
    main()
