# Grafik: obalky highlights IG + pripnute posty 1 a 3 (ClickUp 1ampw4ucc05)
# Pouziti: python3 social/ig/profil/render_profil.py social/ig/profil
import pathlib, sys
from playwright.sync_api import sync_playwright
SRC = pathlib.Path(__file__).resolve().parents[2]/"sablony"/"render_sablony.py"
txt = SRC.read_text()
_f = __file__; __file__ = str(SRC); exec(txt[:txt.index("designs={}")]); __file__ = _f  # sdilene CSS, grid, foot, page, logo z knihovny sablon
OUT = pathlib.Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
W,H = 1080,1350
designs = {}

def lab(t,top=150,left=90,c=PT): return f'<div style="position:absolute;left:{left}px;top:{top}px;font-size:28px;font-weight:600;color:{c};letter-spacing:.12em">{t}</div>'
def head(t,top=210,size=104,left=90,right=90,c=INK): return f'<div class="serif" style="position:absolute;left:{left}px;right:{right}px;top:{top}px;font-size:{size}px;line-height:1.05;color:{c}">{t}</div>'
def small(t,top,size=34,c="#3a3a3a"): return f'<div class="small" style="position:absolute;left:90px;right:90px;top:{top}px;font-size:{size}px;color:{c}">{t}</div>'

# ===== 1) Obalky highlights 1080x1920, kruh uprostred (bezpecna zona 600 px) =====
HW,HH = 1080,1920
D = lambda x,y,r,c=INK: f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>'
dash = lambda x1,y1,x2,y2: f'<path d="M {x1} {y1} L {x2} {y2}" stroke="{INK}" stroke-width="8" stroke-dasharray="2 18" stroke-linecap="round"/>'
icons = {
 # Zacni tady: start bod (krouzek) -> tecky -> zelena tecka = cil
 "Začni tady": f'<circle cx="-95" cy="0" r="30" fill="none" stroke="{INK}" stroke-width="9"/>'+dash(-50,0,60,0)+f'<path d="M 50 -18 L 70 0 L 50 18" fill="none" stroke="{INK}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>'+D(110,0,30,PT),
 # Zdarma: darek z linek, zelena tecka jako masle
 "Zdarma": f'<rect x="-85" y="-25" width="170" height="115" rx="10" fill="none" stroke="{INK}" stroke-width="9"/><rect x="-100" y="-65" width="200" height="40" rx="8" fill="none" stroke="{INK}" stroke-width="9"/><path d="M 0 -65 L 0 90" stroke="{INK}" stroke-width="9"/>'+D(0,-88,22,PT),
 # Automatizace: tri tecky spojene teckovanou carou, posledni zelena
 "Automatizace": D(-110,0,20)+dash(-80,0,-25,0)+D(0,0,20)+dash(30,0,80,0)+D(115,0,30,PT),
}
def cover(name,ic):
    return (grid(HW,HH)+f'<div style="position:absolute;left:240px;top:660px;width:600px;height:600px;border-radius:50%;background:{HL}"></div>'
      f'<svg width="{HW}" height="{HH}" style="position:absolute;left:0;top:0"><g transform="translate(540 905)">{ic}</g></svg>'
      f'<div class="serif" style="position:absolute;left:240px;width:600px;top:1035px;text-align:center;font-size:66px;line-height:1"><i>{name}</i></div>')
designs["ig-highlights-obalky"] = (HW,HH,[cover(n,i) for n,i in icons.items()],list(icons))

# ===== 2) Pripnuty post 1: Kdo jsem a co tu najdes (Papir, 6 slidu) =====
p1 = grid(W,H)+lab("ZAČNI TADY")+head('Ahoj, jsem Adam. Tohle je účet o <span class="hl"><i>jedné</i></span> věci.',260,132)+small("Za 30 vteřin víš, jestli je to pro tebe.",1060)+foot(W,H,"Projeď  →")
tools = ["Gmail","Canva","Notion","Fakturoid","Google Disk"]
xs=[90,278,480,686,90]; ys=[880,880,880,880,990]
chips = "".join(f'<div style="position:absolute;left:{x}px;top:{y}px;background:#fff;border:2px solid {INK};border-radius:40px;padding:16px 32px;font-size:36px;font-weight:600;white-space:nowrap">{t}</div>' for t,x,y in zip(tools,xs,ys))
p2 = grid(W,H)+lab("O ČEM")+head('Jak si s AI zautomatizovat práci v nástrojích, které <i>už máš</i>.',210,96)+chips+foot(W,H,"2 / 6")
neg = ["Bez programování.","Bez nových aplikací.","Česky."]
p3 = grid(W,H,54,"#D9D7CF",dots=True)+lab("JAK")+"".join(f'<div class="serif" style="position:absolute;left:90px;right:90px;top:{320+i*250}px;font-size:110px;line-height:1;white-space:nowrap">{"<span class=hl><i>"+t+"</i></span>" if i==2 else t}</div>' for i,t in enumerate(neg))+foot(W,H,"3 / 6")
week = [("Út","Automatizace týdne"),("Čt","Nástroj za minutu"),("Pá","Prompt na pátek")]
p4 = grid(W,H)+lab("CO TU NAJDEŠ")+head("Každý týden <i>tři věci</i>",210,104)+f'<svg width="1080" height="1350" style="position:absolute;left:0;top:0"><path d="M 150 560 L 150 1000" stroke="{INK}" stroke-width="3" stroke-dasharray="4 14" stroke-linecap="round"/></svg>'+"".join(f'<div style="position:absolute;left:105px;top:{500+i*220}px;display:flex;gap:44px;align-items:center"><div class="serif" style="flex:none;width:90px;height:90px;border-radius:50%;background:{PT if i==2 else INK};color:{PAPER};font-size:44px;display:flex;align-items:center;justify-content:center">{d}</div><div class="serif" style="font-size:72px;line-height:1">{t}</div></div>' for i,(d,t) in enumerate(week))+foot(W,H,"4 / 6")
p5 = grid(W,H)+lab("KDO ZA TÍM JE")+head("Stavím AI agenty pro české firmy v Uptoai.",210,100)+f'<div style="position:absolute;left:90px;top:640px;width:80px;height:8px;background:{PT}"></div>'+head('Tady ukazuju to, co si zvládneš nastavit <span class="hl"><i>sám</i></span>.',700,84)+foot(W,H,"5 / 6")
cta = [(640,"background:rgba(255,255,255,.7);border:2px solid #111","1","Sleduj účet"),(880,"background:"+HL,"2","Napiš <i>AI</i> do komentáře. Pošlu ti návody a šablony zdarma do zpráv.")]
p6 = grid(W,H)+head("Co <i>teď?</i>",260,132)+"".join(f'<div style="position:absolute;left:90px;right:90px;top:{t}px;{bg};border-radius:24px;padding:40px 48px;display:flex;gap:34px;align-items:center"><div class="serif" style="flex:none;width:84px;height:84px;border-radius:50%;background:{INK};color:{PAPER};font-size:52px;display:flex;align-items:center;justify-content:center">{n}</div><div class="serif" style="font-size:{56 if n=="1" else 50}px;line-height:1.15">{x}</div></div>' for t,bg,n,x in cta)+foot(W,H,"6 / 6")
designs["ig-pripnuty-1-kdo-jsem"] = (W,H,[p1,p2,p3,p4,p5,p6],["Obálka","O čem","Jak","Co tu najdeš","Kdo za tím je","CTA"])

# ===== 3) Pripnuty post 3: Material zdarma (Tma, 3 slidy) =====
LT, MUT, GR = "#E9ECEF", "#9299AA", "#2DBF4A"
bgd = lambda: f'<div style="position:absolute;inset:0;background:{DARK}"></div>'+grid(W,H,60,"#2A2F4D",dots=True)
bar = lambda top: f'<div style="position:absolute;left:90px;top:{top}px;width:140px;height:8px;background:linear-gradient(90deg,#2DBF4A,#0BCB91)"></div>'
t1 = bgd()+lab("PŘIPNUTO",200,90,GR)+head(f'Všechno, co jsem tu kdy dal <i style="color:{GR}">zdarma</i>, na jednom místě.',280,118,c=LT)+bar(1020)+foot(W,H,"Projeď  →",dark=True)
mats = [("Fakturace z chatu","návod + 20 dotazů"),("Gemini v Gmailu česky","10 zadání, která fungují"),("Každých 14 dní","nový materiál")]
t2 = bgd()+lab("TEĎ TAM JE",150,90,GR)+"".join(f'<div style="position:absolute;left:90px;right:90px;top:{300+i*260}px;height:2px;border-top:2px dotted #3A3F5E"></div><div style="position:absolute;left:90px;top:{362+i*260}px;width:34px;height:34px;border-radius:50%;background:{GR if i==2 else LT}"></div><div class="serif" style="position:absolute;left:164px;right:90px;top:{336+i*260}px;font-size:76px;line-height:1.05;color:{LT}">{"<i>"+a+"</i>" if i==2 else a}<br><span style="font-family:Inter,sans-serif;font-style:normal;font-weight:400;font-size:34px;line-height:1.9;color:{MUT}">{b}</span></div>' for i,(a,b) in enumerate(mats))+foot(W,H,"2 / 3",dark=True)
t3 = bgd()+head(f'Napiš <i style="color:{GR}">AI</i> do komentáře.',260,128,c=LT)+head("Odkaz ti pošlu do zpráv.",560,84,c=LT)+bar(780)+f'<div style="position:absolute;left:90px;top:840px;font-size:34px;color:{MUT}">Nebo rovnou:</div><div style="position:absolute;left:90px;top:900px;font-family:\'JetBrains Mono\',monospace;font-size:64px;font-weight:600;color:{GR}">uptoai.cz/zdarma</div>'+foot(W,H,"3 / 3",dark=True)
designs["ig-pripnuty-3-zdarma"] = (W,H,[t1,t2,t3],["Obálka","Co tam je","CTA"])

with sync_playwright() as p:
    b = p.chromium.launch(executable_path=CHROME)
    for name,(w,h,pages,labels) in designs.items():
        html = f'<!doctype html><html lang="cs"><head><meta charset="utf-8"><title>{name}</title><style>{CSS}body{{font-kerning:none}}@page{{size:{w}px {h}px;margin:0}}</style></head><body>'+"".join(page(w,h,pg,label=l) for pg,l in zip(pages,labels))+'</body></html>'
        (OUT/f"{name}.html").write_text(html)
        pg = b.new_page(viewport={"width":w,"height":h}); pg.goto((OUT/f"{name}.html").resolve().as_uri()); pg.wait_for_load_state("networkidle"); pg.evaluate("document.fonts.ready")
        pg.pdf(path=str(OUT/f"{name}.pdf"),width=f"{w}px",height=f"{h}px",print_background=True,margin={"top":"0","right":"0","bottom":"0","left":"0"})
        for i in range(len(pages)):
            pg.screenshot(path=str(OUT/f"{name}-{i+1}.png"),clip={"x":0,"y":h*i,"width":w,"height":h},full_page=True)
        pg.close()
    b.close()
print("ok")
