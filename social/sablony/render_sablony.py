import base64, pathlib, sys
from playwright.sync_api import sync_playwright
OUT = pathlib.Path(sys.argv[1]); OUT.mkdir(exist_ok=True)
CHROME="/opt/pw-browsers/chromium-1243/chrome-linux64/chrome"
LOGO_SVG = pathlib.Path(__file__).resolve().parents[2]/"logo.svg"
def _logo_png():
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path=CHROME); pg=b.new_page(viewport={"width":400,"height":400})
        pg.set_content('<body style="margin:0;background:transparent"><img src="data:image/svg+xml;base64,'+base64.b64encode(LOGO_SVG.read_bytes()).decode()+'" style="width:400px;height:400px"></body>')
        pg.wait_for_timeout(300)
        png=pg.screenshot(omit_background=True); b.close()
    return "data:image/png;base64,"+base64.b64encode(png).decode()
logo = _logo_png()
FONTS = "@import url('https://fonts.googleapis.com/css2?family=EB+Garamond:ital,wght@0,500;0,600;1,500;1,600&family=Inter:wght@400;500;600&family=Caveat:wght@500;700&display=swap');"
PAPER, INK, HL, PT, DARK = "#F2F1ED", "#111111", "#DDF7A1", "#1F6B3A", "#0D0F1F"
CSS = FONTS + f"""
*{{box-sizing:border-box;margin:0;padding:0}}
body{{background:#ccc;font-variant-ligatures:none}}
.page{{position:relative;overflow:hidden;background:{PAPER};color:{INK};font-family:Inter,sans-serif;page-break-after:always}}
.grid{{position:absolute;inset:0}}
.serif{{font-family:'EB Garamond',serif;font-variant-numeric:lining-nums;font-weight:600;letter-spacing:-0.01em}}
.serif i{{font-style:italic;font-weight:500}}
.hl{{background:{HL};padding:0 .1em}}
.small{{font-size:30px;line-height:1.4;color:#3a3a3a}}
.corner{{position:absolute;display:flex;align-items:center;gap:14px;font-size:24px;font-weight:500;color:#555}}
.logo{{width:54px;height:54px}}
.save{{position:absolute;font-size:24px;font-weight:500;color:#555;letter-spacing:.02em}}
.hand{{font-family:Caveat,cursive;font-weight:700;color:#1F3FA8}}
"""
def grid(w,h,step=54,color="#D9D7CF",dots=False):
    if dots:
        pat=f'<circle cx="{step/2}" cy="{step/2}" r="1.8" fill="{color}"/>'
    else:
        pat=f'<path d="M {step} 0 L 0 0 0 {step}" fill="none" stroke="{color}" stroke-width="1"/>'
    return f'<svg class="grid" width="{w}" height="{h}"><defs><pattern id="g{step}{dots}" width="{step}" height="{step}" patternUnits="userSpaceOnUse">{pat}</pattern></defs><rect width="{w}" height="{h}" fill="url(#g{step}{dots})"/></svg>'
def foot(w,h,n=None,dark=False):
    c = "#9299AA" if dark else "#555"
    s=f'<div class="corner" style="left:80px;bottom:64px;color:{c}"><img class="logo" src="{logo}">Uptoai</div>'
    s+=f'<div class="save" style="right:80px;bottom:78px;color:{c}">{n if n else "Uložit na později"}</div>'
    return s
def page(w,h,inner,bg=None,label=""):
    st=f"width:{w}px;height:{h}px" + (f";background:{bg}" if bg else "")
    return f'<div class="page" data-label="{label}" style="{st}">{inner}</div>'
W,H=1080,1350
def diagram():
    # tecky: email -> automatizace -> ucetnictvi, posledni zelena pointa
    pts=[(170,"E-mail"),(540,"Automatizace"),(910,"Účetnictví")]
    s='<svg width="1080" height="380" style="position:absolute;left:0;top:520px">'
    s+=f'<path d="M 200 170 L 505 170" stroke="{INK}" stroke-width="3" stroke-dasharray="4 14" stroke-linecap="round"/>'
    s+=f'<path d="M 575 170 L 875 170" stroke="{INK}" stroke-width="3" stroke-dasharray="4 14" stroke-linecap="round"/>'
    s+=f'<path d="M 490 156 L 508 170 L 490 184" fill="none" stroke="{INK}" stroke-width="3"/><path d="M 860 156 L 878 170 L 860 184" fill="none" stroke="{INK}" stroke-width="3"/>'
    for i,(x,t) in enumerate(pts):
        col = PT if i==2 else INK
        r = 26 if i==2 else 18
        s+=f'<circle cx="{x}" cy="170" r="{r}" fill="{col}"/>'
    s+='</svg>'
    for x,t in pts:
        s+=f'<div style="position:absolute;left:{x-150}px;top:{520+220}px;width:300px;text-align:center;font-size:30px;font-weight:500">{t}</div>'
    s+=f'<div class="serif" style="position:absolute;left:{910-200}px;top:{520+55}px;width:400px;text-align:center;font-size:38px;color:{PT}"><i>0 minut ručně</i></div>'
    return s
designs={}
# 1 Papir karusel
p1 = grid(W,H)+'<div class="serif" style="position:absolute;left:90px;right:90px;top:300px;font-size:128px;line-height:1.02"><span class="hl">5</span> automatizací, které ušetří freelancerovi <i>4 hodiny týdně</i></div><div class="small" style="position:absolute;left:90px;top:1100px;width:760px">Každá se dá zapnout za jedno odpoledne. Bez programování.</div>'+foot(W,H,"Uložit na později  →")
p2 = grid(W,H)+'<div style="position:absolute;left:90px;top:150px;font-size:30px;font-weight:600;color:'+PT+';letter-spacing:.1em">01</div><div class="serif" style="position:absolute;left:90px;right:90px;top:200px;font-size:96px;line-height:1.05">Faktury jdou <i>samy</i> do účetnictví</div>'+diagram()+'<div class="small" style="position:absolute;left:90px;right:90px;top:960px;font-size:34px">Automatizace najde fakturu v e-mailu, přečte částku a splatnost a založí ji v účetnictví. Ty jen jednou za týden zkontroluješ seznam.</div>'+foot(W,H,"2 / 7")
p3 = grid(W,H)+'<div class="serif" style="position:absolute;left:90px;right:90px;top:330px;font-size:112px;line-height:1.04">Chceš návod <i>krok za krokem?</i></div><div style="position:absolute;left:90px;right:90px;top:800px;background:'+HL+';border-radius:24px;padding:48px 52px"><div class="serif" style="font-size:64px;line-height:1.15">Napiš AI do komentáře, pošlu ti návod.</div></div>'+foot(W,H,"Sleduj pro další díly")
designs["sablona-papir-karusel"]=(W,H,[p1,p2,p3],["Obálka","Obsah","CTA"])
# 2 Stul karusel: placeholder fotka = rozmazane teple pozadi (vymeni Adam)
photo = f'<div style="position:absolute;inset:0;background:radial-gradient(ellipse at 25% 30%, #E9D9BF 0%, transparent 55%),radial-gradient(ellipse at 75% 70%, #8C7357 0%, transparent 60%),radial-gradient(ellipse at 60% 20%, #F4E7D0 0%, transparent 50%),#5E4B3A"></div><div style="position:absolute;inset:0;background:rgba(20,16,12,.28)"></div>'
card="background:rgba(255,255,255,.86);border-radius:28px;padding:44px 52px;position:absolute;left:80px;right:80px"
s1 = photo+f'<div style="{card};top:280px;height:720px"></div><div style="position:absolute;left:132px;top:330px;font-size:26px;font-weight:600;color:{PT};letter-spacing:.1em">SÉRIE · DÍL 1</div><div class="serif" style="position:absolute;left:132px;right:132px;top:390px;font-size:96px;line-height:1.08">7 nástrojů, se kterými <i>stavím automatizace</i></div><div class="small" style="position:absolute;left:132px;top:900px">Co používám každý den a k čemu.</div>'+foot(W,H,"Uložit na později  →",dark=True).replace('color:#9299AA','color:#F2F1ED')
rows=[("Make","propojí aplikace a spouští scénáře"),("n8n","složitější toky na vlastním serveru"),("Airtable","databáze klientů a zakázek"),("Claude","čte, třídí a píše texty"),("Zoho Mail","firemní e-mail s API")]
items="".join(f'<div style="display:flex;gap:28px;align-items:baseline;padding:22px 0;border-top:1px solid #DDD"><div style="width:44px;font-size:26px;font-weight:600;color:{PT}">0{i+1}</div><div><div style="font-size:40px;font-weight:600">{a}</div><div style="font-size:28px;color:#555;margin-top:6px">{b}</div></div></div>' for i,(a,b) in enumerate(rows))
s2 = photo+f'<div style="{card};top:170px"><div class="serif" style="font-size:72px;line-height:1.05;margin-bottom:24px">Základní <i>sada</i></div>{items}</div>'+foot(W,H,"2 / 4",dark=True).replace('color:#9299AA','color:#F2F1ED')
designs["sablona-stul-karusel"]=(W,H,[s1,s2],["Obálka","Seznam nástrojů"])
# 3 Tma
t1 = f'<div style="position:absolute;inset:0;background:{DARK}"></div>'+grid(W,H,60,"#2A2F4D",dots=True)+f'<div style="position:absolute;left:90px;top:200px;font-size:28px;font-weight:600;color:#2DBF4A;letter-spacing:.12em">ZDARMA KE STAŽENÍ</div><div class="serif" style="position:absolute;left:70px;top:270px;font-size:440px;line-height:1;color:#E9ECEF">27</div><div style="position:absolute;left:90px;top:760px;width:140px;height:8px;background:linear-gradient(90deg,#2DBF4A,#0BCB91)"></div><div class="serif" style="position:absolute;left:90px;right:90px;top:810px;font-size:84px;line-height:1.08;color:#E9ECEF">promptů, které freelancerovi <i style="color:#2DBF4A">vrátí pátek</i></div>'+foot(W,H,"Napiš PROMPTY do komentáře",dark=True)
designs["sablona-tma-cislo"]=(W,H,[t1],["Velké číslo"])
# 4 Rukopis
r1 = grid(W,H,54,"#D9D7CF")+'<div class="hand" style="position:absolute;left:110px;right:110px;top:380px;font-size:118px;line-height:1.15;transform:rotate(-2deg)">Neautomatizuj chaos. Nejdřív ho uklid, pak ho zautomatizuj.</div><div class="hand" style="position:absolute;right:130px;top:1000px;font-size:64px;font-weight:500">Adam</div>'+foot(W,H)
r1 = r1.replace("uklid","ukliď")
designs["sablona-rukopis"]=(W,H,[r1],["Jedna věta"])
# 5 Reels obalka
RW,RH=1080,1920
e1 = grid(RW,RH)+'<div style="position:absolute;left:90px;top:420px;font-size:30px;font-weight:600;color:'+PT+';letter-spacing:.12em">REELS · 30 SEKUND</div><div class="serif" style="position:absolute;left:90px;right:90px;top:480px;font-size:136px;line-height:1.02">Jak mi e-maily <i>třídí AI</i></div><div class="serif" style="position:absolute;left:90px;top:860px;background:'+HL+';padding:6px 26px;font-size:96px;line-height:1.1">za 0 Kč</div><div class="small" style="position:absolute;left:90px;right:120px;top:1180px;font-size:38px">Celý postup ukazuju na obrazovce.</div>'+foot(RW,RH).replace('bottom:64px','bottom:300px').replace('bottom:78px','bottom:314px')
designs["sablona-reels-obalka"]=(RW,RH,[e1],["Obálka reelsu"])
# 6 PDF A4 lead magnet (794x1123 px)
AW,AH=794,1123
a1 = grid(AW,AH,40)+f'<div style="position:absolute;left:64px;top:70px;display:flex;align-items:center;gap:12px;font-size:18px;font-weight:600"><img src="{logo}" style="width:40px;height:40px">Uptoai</div><div style="position:absolute;left:64px;top:300px;font-size:16px;font-weight:600;color:{PT};letter-spacing:.14em">PRŮVODCE ZDARMA</div><div class="serif" style="position:absolute;left:64px;right:64px;top:340px;font-size:84px;line-height:1.02"><span class="hl">5</span> automatizací pro freelancery, které <i>ušetří 4 hodiny týdně</i></div><div style="position:absolute;left:64px;right:64px;top:760px;font-size:20px;line-height:1.5;color:#3a3a3a">Konkrétní postupy krok za krokem. Nástroje, které už máš, a odhad času na každé nastavení.</div><div style="position:absolute;left:64px;bottom:64px;font-size:15px;color:#555">uptoai.cz</div><div style="position:absolute;right:64px;bottom:64px;font-size:15px;color:#555">Adam Klásek</div>'
steps=[("Najdi, co děláš ručně každý týden","Projdi poslední týden v kalendáři a e-mailu. Zapiš každou činnost, která se opakuje."),("Vyber jednu s největším časem","Začni tou, která zabere nejvíc minut a má jasná pravidla."),("Spoj nástroje, které už máš","E-mail, tabulka a účetnictví se dají propojit přes Make bez programování.")]
body="".join(f'<div style="display:flex;gap:22px;margin-top:34px"><div style="flex:none;width:44px;height:44px;border-radius:50%;background:{INK if i<2 else PT};color:#fff;font-size:18px;font-weight:600;display:flex;align-items:center;justify-content:center">{i+1}</div><div><div style="font-size:22px;font-weight:600">{a}</div><div style="font-size:17px;line-height:1.5;color:#3a3a3a;margin-top:6px">{b}</div></div></div>' for i,(a,b) in enumerate(steps))
a2 = grid(AW,AH,40)+f'<div style="position:absolute;left:64px;top:70px;font-size:15px;font-weight:600;color:{PT};letter-spacing:.14em">AUTOMATIZACE 01</div><div class="serif" style="position:absolute;left:64px;right:64px;top:105px;font-size:54px;line-height:1.05">Faktury jdou <i>samy</i> do účetnictví</div><div style="position:absolute;left:64px;right:64px;top:250px">{body}</div><div style="position:absolute;left:64px;right:64px;top:720px;background:{HL};border-radius:14px;padding:26px 30px"><div style="font-size:15px;font-weight:600;letter-spacing:.1em">ÚSPORA</div><div class="serif" style="font-size:40px;margin-top:6px">z 90 minut týdně na <i>10 minut</i></div></div><div style="position:absolute;left:64px;bottom:64px;display:flex;align-items:center;gap:10px;font-size:15px;color:#555"><img src="{logo}" style="width:28px;height:28px">uptoai.cz</div><div style="position:absolute;right:64px;bottom:64px;font-size:15px;color:#555">2</div>'
designs["sablona-pdf-lead-magnet"]=(AW,AH,[a1,a2],["Titulní strana","Obsahová strana"])

with sync_playwright() as p:
    b=p.chromium.launch(executable_path=CHROME)
    for name,(w,h,pages,labels) in designs.items():
        html=f'<!doctype html><html lang="cs"><head><meta charset="utf-8"><title>{name}</title><style>{CSS}@page{{size:{w}px {h}px;margin:0}}</style></head><body>'+"".join(page(w,h,pg,label=l) for pg,l in zip(pages,labels))+'</body></html>'
        (OUT/f"{name}.html").write_text(html)
        pg=b.new_page(viewport={"width":w,"height":h}); pg.goto((OUT/f"{name}.html").resolve().as_uri()); pg.wait_for_load_state("networkidle"); pg.evaluate("document.fonts.ready")
        pg.pdf(path=str(OUT/f"{name}.pdf"),width=f"{w}px",height=f"{h}px",print_background=True,margin={"top":"0","right":"0","bottom":"0","left":"0"})
        for i in range(len(pages)):
            pg.screenshot(path=str(OUT/f"{name}-{i+1}.png"),clip={"x":0,"y":h*i,"width":w,"height":h},full_page=True)
        pg.close()
    b.close()
print("ok")
