# Grafik: karusel 3. 12. 2026 ChatGPT custom instructions (Stůl + Papír knihovna), ClickUp 1ampw4ucc38
# Spuštění: python3 render_grafik.py   (přepíše 1.png až 9.png a carousel.pdf ve stejné složce)
import base64, json, pathlib, re
from playwright.sync_api import sync_playwright
HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[2]
CHROME = "/opt/pw-browsers/chromium-1243/chrome-linux64/chrome"
data = json.loads((HERE/"slides.json").read_text())["slides"]

def _logo_png():
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=CHROME); pg = b.new_page(viewport={"width":400,"height":400})
        pg.set_content('<body style="margin:0;background:transparent"><img src="data:image/svg+xml;base64,'+base64.b64encode((ROOT/"logo.svg").read_bytes()).decode()+'" style="width:400px;height:400px"></body>')
        pg.wait_for_timeout(300); png = pg.screenshot(omit_background=True); b.close()
    return "data:image/png;base64,"+base64.b64encode(png).decode()
logo = _logo_png()
FONTS = "@import url('https://fonts.googleapis.com/css2?family=EB+Garamond:ital,wght@0,500;0,600;1,500;1,600&family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@400;600&display=swap');"
PAPER, INK, HL, PT = "#F2F1ED", "#111111", "#DDF7A1", "#1F6B3A"
MONO = "font-family:'JetBrains Mono',monospace"
CSS = FONTS + f"""
*{{box-sizing:border-box;margin:0;padding:0}}
body{{background:#ccc;font-variant-ligatures:none}}
.page{{position:relative;overflow:hidden;background:{PAPER};color:{INK};font-family:Inter,sans-serif;page-break-after:always}}
.serif{{font-family:'EB Garamond',serif;font-variant-numeric:lining-nums;font-weight:600;letter-spacing:-0.01em}}
.serif i{{font-style:italic;font-weight:500}}
.hl{{background:{HL};padding:0 .1em}}
.small{{font-size:30px;line-height:1.4;color:#3a3a3a}}
.body{{font-size:36px;line-height:1.45;color:#222}}
.body b{{font-weight:600;color:{INK}}}
.corner{{position:absolute;display:flex;align-items:center;gap:14px;font-size:24px;font-weight:500;color:#555}}
.logo{{width:54px;height:54px}}
.save{{position:absolute;font-size:24px;font-weight:500;color:#555;letter-spacing:.02em}}
"""
W, H = 1080, 1350
N = len(data)
def grid(step=54, color="#D9D7CF"):
    return f'<svg style="position:absolute;inset:0" width="{W}" height="{H}"><defs><pattern id="g" width="{step}" height="{step}" patternUnits="userSpaceOnUse"><path d="M {step} 0 L 0 0 0 {step}" fill="none" stroke="{color}" stroke-width="1"/></pattern></defs><rect width="{W}" height="{H}" fill="url(#g)"/></svg>'
def foot(n, dark=False):
    c = "#F2F1ED" if dark else "#555"
    return (f'<div class="corner" style="left:80px;bottom:64px;color:{c}"><img class="logo" src="{logo}">Uptoai</div>'
            f'<div class="save" style="right:80px;bottom:78px;color:{c}">{n}</div>')
def md(t):  # **tučně** -> <b>, nové řádky -> <br>
    return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t).replace("\n", "<br>")
def lab(t, top=150, left=90, c=PT):
    return f'<div style="position:absolute;left:{left}px;top:{top}px;font-size:28px;font-weight:600;color:{c};letter-spacing:.12em">{t}</div>'
# Pozadí Stůl: zástupné rozmazané teplé pozadí ze šablony. V Canvě vyměnit za Adamovu fotku stolu (Grafik 1 - vstupy).
photo = ('<div style="position:absolute;inset:0;background:radial-gradient(ellipse at 25% 30%, #E9D9BF 0%, transparent 55%),'
         'radial-gradient(ellipse at 75% 70%, #8C7357 0%, transparent 60%),radial-gradient(ellipse at 60% 20%, #F4E7D0 0%, transparent 50%),#5E4B3A"></div>'
         '<div style="position:absolute;inset:0;background:rgba(20,16,12,.28)"></div>')
card = "background:rgba(255,255,255,.86);border-radius:28px;padding:56px 56px;position:absolute;left:80px;right:80px"
# malá značka nástroje (text, ne kresba loga; originální logo lze v Canvě doplnit z Elements)
tool = f'<div style="display:inline-flex;align-items:center;gap:12px;background:#fff;border:1px solid #CCC;border-radius:40px;padding:10px 22px;font-size:24px;font-weight:600"><span style="width:16px;height:16px;border-radius:50%;background:{INK}"></span>ChatGPT</div>'

def italic_last(title, words=1):
    # poslední slovo (nebo dvě) nadpisu kurzívou, interpunkci nechá mimo
    m = re.match(r"^(.*?)(\S+(?:\s+\S+){%d})([.?!]?)$" % (words-1), title)
    return f"{m.group(1)}<i>{m.group(2)}</i>{m.group(3)}" if m else title

pages = []
for i, s in enumerate(data, 1):
    num = f"{i} / {N}"
    t = s["type"]
    if t == "hook":
        title = s["title"].replace("kdo jsi.", "<i>kdo jsi</i>.")
        sub1, sub2 = s["subtitle"].split(". ", 1)
        pages.append(photo + f'<div style="{card};top:250px;height:780px"></div>'
            + lab("NÁSTROJ ZA MINUTU", 310, 136)
            + f'<div style="position:absolute;right:136px;top:296px">{tool}</div>'
            + f'<div class="serif" style="position:absolute;left:136px;right:136px;top:390px;font-size:104px;line-height:1.06">{title}</div>'
            + f'<div style="position:absolute;left:136px;top:860px;font-size:34px;font-weight:600;background:{HL};padding:6px 16px">{sub1}.</div>'
            + f'<div class="small" style="position:absolute;left:136px;top:930px">{sub2.rstrip(".")}.</div>'
            + foot("Uložit na později  →", dark=True))
    elif t == "text":
        title = italic_last(s["title"], 2 if s["title"] == "Každý chat od nuly" else 1)
        if s["title"] == "Memory": title = "<i>Memory</i>"
        pages.append(photo + f'<div style="{card};top:170px;min-height:760px">'
            + f'<div style="display:flex;justify-content:space-between;align-items:center"><div style="font-size:28px;font-weight:600;color:{PT};letter-spacing:.12em">{s["kicker"].upper()}</div>{tool}</div>'
            + f'<div class="serif" style="font-size:96px;line-height:1.04;margin-top:40px">{title}</div>'
            + f'<div style="width:80px;height:6px;background:{PT};margin:44px 0 40px"></div>'
            + f'<div class="body" style="font-size:40px">{md(s["body"])}</div></div>'
            + foot(num, dark=True))
    elif t == "steps":
        title = italic_last(s["title"], 3 if s["title"] == "Kdo jsi a pro koho" else 2 if s["title"] == "Jak má odpovídat" else 1)
        code = s["code"].replace("\n", "<br>")
        pages.append(grid() + lab(s["kicker"].upper())
            + f'<div style="position:absolute;right:90px;top:136px">{tool}</div>'
            + f'<div class="serif" style="position:absolute;left:90px;right:90px;top:205px;font-size:96px;line-height:1.05">{title}</div>'
            + f'<div class="small" style="position:absolute;left:90px;right:90px;top:340px;font-size:34px">{s["body"]}</div>'
            + f'<div style="position:absolute;left:90px;right:90px;top:520px;background:#fff;border:2px solid #111;border-radius:24px;padding:48px 52px 130px">'
            + f'<div style="{MONO};font-size:20px;color:#777;margin-bottom:22px">custom-instructions.txt</div>'
            + f'<div style="{MONO};font-size:31px;line-height:1.6">{code}</div>'
            + f'<div style="position:absolute;right:40px;bottom:36px;background:{INK};color:{PAPER};border-radius:40px;padding:16px 34px;font-size:28px;font-weight:600">Zkopíruj</div></div>'
            + foot(num))
    elif t == "result":
        pages.append(grid() + lab("VÝSLEDEK")
            + f'<div style="position:absolute;left:80px;top:440px;width:860px;height:100px;background:{HL}"></div>'
            + f'<div class="serif" style="position:absolute;left:90px;top:250px;font-size:300px;line-height:1">{s["title"]}</div>'
            + '<div class="serif" style="position:absolute;left:90px;top:660px;font-size:88px;line-height:1.1"><i>měsíčně zpátky</i></div>'
            + f'<div style="position:absolute;left:90px;right:90px;top:840px;border-top:2px dotted #999;padding-top:30px">'
            + f'<div style="{MONO};font-size:34px;line-height:1.6">10 chatů × 1 min × 4 týdny</div>'
            + f'<div style="{MONO};font-size:34px;line-height:1.6;color:{PT}">= 40 min</div></div>'
            + '<div class="small" style="position:absolute;left:90px;right:90px;top:1060px">Odhad: 10 chatů týdně × 1 minuta vysvětlování × 4 týdny. Plus lepší první odpověď.</div>'
            + foot(num))
    elif t == "cta":
        steps = [("background:rgba(255,255,255,.7);border:2px solid #111", "1", "Sleduj tenhle účet"),
                 (f"background:{HL}", "2", "Napiš do komentáře <i>AI</i>")]
        pages.append(grid()
            + f'<div class="serif" style="position:absolute;left:90px;right:90px;top:200px;font-size:104px;line-height:1.05">Chceš moje hotové instrukce <i>ke zkopírování?</i></div>'
            + "".join(f'<div style="position:absolute;left:90px;right:90px;top:{tp}px;{bg};border-radius:24px;padding:40px 48px;display:flex;gap:34px;align-items:center"><div class="serif" style="flex:none;width:84px;height:84px;border-radius:50%;background:{INK};color:{PAPER};font-size:52px;display:flex;align-items:center;justify-content:center">{n}</div><div class="serif" style="font-size:62px;line-height:1.12">{txt}</div></div>' for tp, (bg, n, txt) in zip((620, 830), steps))
            + '<div class="small" style="position:absolute;left:90px;right:90px;top:1060px">Odkaz ti pošlu do zpráv.</div>'
            + foot("Uložit na později"))

html = f'<!doctype html><html lang="cs"><head><meta charset="utf-8"><title>chatgpt-vlastni-instrukce</title><style>{CSS}@page{{size:{W}px {H}px;margin:0}}</style></head><body>' + "".join(f'<div class="page" style="width:{W}px;height:{H}px">{p}</div>' for p in pages) + "</body></html>"
out = HERE/"_grafik.html"; out.write_text(html)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=CHROME)
    pg = b.new_page(viewport={"width":W,"height":H}); pg.goto(out.as_uri()); pg.wait_for_load_state("networkidle"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(500)
    pg.pdf(path=str(HERE/"carousel.pdf"), width=f"{W}px", height=f"{H}px", print_background=True, margin={"top":"0","right":"0","bottom":"0","left":"0"})
    for i in range(len(pages)):
        pg.screenshot(path=str(HERE/f"{i+1}.png"), clip={"x":0,"y":H*i,"width":W,"height":H}, full_page=True)
    b.close()
out.unlink()
print("ok", len(pages))
