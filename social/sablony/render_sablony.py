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
FONTS = "@import url('https://fonts.googleapis.com/css2?family=EB+Garamond:ital,wght@0,500;0,600;1,500;1,600&family=Inter:wght@400;500;600&family=Caveat:wght@500;700&family=JetBrains+Mono:wght@400;600&display=swap');"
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
        s+=f'<div style="position:absolute;left:{x-150}px;top:{520+220}px;width:300px;text-align:center;font-size:30px;font-weight:500;white-space:nowrap">{t}</div>'
    s+=f'<div class="serif" style="position:absolute;left:{910-200}px;top:{520+55}px;width:400px;text-align:center;font-size:38px;color:{PT}"><i>0 minut ručně</i></div>'
    return s
designs={}
# 1 Papir karusel
p1 = grid(W,H)+'<div class="serif" style="position:absolute;left:90px;right:90px;top:300px;font-size:128px;line-height:1.02"><span class="hl">5</span> automatizací, které ušetří freelancerovi <i style="white-space:nowrap">4&nbsp;hodiny&nbsp;týdně</i></div><div class="small" style="position:absolute;left:90px;top:1100px;width:760px">Každá se dá zapnout za jedno odpoledne. Bez programování.</div>'+foot(W,H,"Uložit na později  →")
p2 = grid(W,H)+'<div style="position:absolute;left:90px;top:150px;font-size:30px;font-weight:600;color:'+PT+';letter-spacing:.1em">01</div><div class="serif" style="position:absolute;left:90px;right:90px;top:200px;font-size:96px;line-height:1.05">Faktury jdou <i>samy</i> do účetnictví</div>'+diagram()+'<div class="small" style="position:absolute;left:90px;right:90px;top:960px;font-size:34px">Automatizace najde fakturu v e-mailu, přečte částku a splatnost a založí ji v účetnictví. Ty jen jednou za týden zkontroluješ seznam.</div>'+foot(W,H,"2 / 7")
p3 = grid(W,H)+'<div class="serif" style="position:absolute;left:90px;right:90px;top:230px;font-size:112px;line-height:1.04">Chceš návod <i>krok za krokem?</i></div>'+''.join(f'<div style="position:absolute;left:90px;right:90px;top:{t}px;{bg};border-radius:24px;padding:40px 48px;display:flex;gap:34px;align-items:center"><div class="serif" style="flex:none;width:84px;height:84px;border-radius:50%;background:{INK};color:{PAPER};font-size:52px;display:flex;align-items:center;justify-content:center">{n}</div><div class="serif" style="font-size:58px;line-height:1.12">{txt}</div></div>' for t,bg,n,txt in [(640,"background:rgba(255,255,255,.7);border:2px solid #111","1","Sleduj pro další díly"),(880,"background:"+HL,"2","Napiš <i>AI</i> do komentáře, pošlu ti návod")])+foot(W,H,"Uložit na později")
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
t1 = f'<div style="position:absolute;inset:0;background:{DARK}"></div>'+grid(W,H,60,"#2A2F4D",dots=True)+f'<div style="position:absolute;left:90px;top:200px;font-size:28px;font-weight:600;color:#2DBF4A;letter-spacing:.12em">ZDARMA KE STAŽENÍ</div><div class="serif" style="position:absolute;left:70px;top:270px;font-size:440px;line-height:1;color:#E9ECEF">27</div><div style="position:absolute;left:90px;top:760px;width:140px;height:8px;background:linear-gradient(90deg,#2DBF4A,#0BCB91)"></div><div class="serif" style="position:absolute;left:90px;right:90px;top:810px;font-size:84px;line-height:1.08;color:#E9ECEF">promptů, které freelancerovi <i style="color:#2DBF4A">vrátí pátek</i></div>'+foot(W,H,"Napiš AI do komentáře",dark=True)
designs["sablona-tma-cislo"]=(W,H,[t1],["Velké číslo"])
# 4 Rukopis
r1 = grid(W,H,54,"#D9D7CF")+'<div class="hand" style="position:absolute;left:110px;right:110px;top:380px;font-size:118px;line-height:1.15;transform:rotate(-2deg)">Neautomatizuj chaos. Nejdřív ho uklid, pak ho zautomatizuj.</div><div class="hand" style="position:absolute;right:130px;top:1000px;font-size:64px;font-weight:500">Adam</div>'+foot(W,H)
r1 = r1.replace("uklid","ukliď")
designs["sablona-rukopis"]=(W,H,[r1],["Jedna věta"])
# 5 Reels obalka
RW,RH=1080,1920
e1 = grid(RW,RH)+'<div style="position:absolute;left:70px;right:70px;top:440px;display:flex;flex-direction:column;align-items:center;text-align:center;gap:40px"><div style="font-size:32px;font-weight:600;color:'+PT+';letter-spacing:.12em">REELS · 30 SEKUND</div><div class="serif" style="font-size:164px;line-height:1">Jak mi <span style="white-space:nowrap">e-maily</span> <i>třídí AI</i></div><div class="serif" style="background:'+HL+';padding:6px 30px;font-size:120px;line-height:1.1">za 0 Kč</div><div class="small" style="font-size:40px">Celý postup ukazuju na obrazovce.</div><div class="corner" style="position:static;margin-top:20px"><img class="logo" src="'+logo+'">Uptoai</div></div>'
designs["sablona-reels-obalka"]=(RW,RH,[e1],["Obálka reelsu"])
# 6 PDF A4 lead magnet (794x1123 px)
AW,AH=794,1123
a1 = grid(AW,AH,40)+f'<div style="position:absolute;left:64px;top:70px;display:flex;align-items:center;gap:12px;font-size:18px;font-weight:600"><img src="{logo}" style="width:40px;height:40px">Uptoai</div><div style="position:absolute;left:64px;top:300px;font-size:16px;font-weight:600;color:{PT};letter-spacing:.14em">PRŮVODCE ZDARMA</div><div class="serif" style="position:absolute;left:64px;right:64px;top:340px;font-size:84px;line-height:1.02"><span class="hl">5</span> automatizací pro freelancery, které <i>ušetří 4 hodiny týdně</i></div><div style="position:absolute;left:64px;right:64px;top:760px;font-size:20px;line-height:1.5;color:#3a3a3a">Konkrétní postupy krok za krokem. Nástroje, které už máš, a odhad času na každé nastavení.</div><div style="position:absolute;left:64px;bottom:64px;font-size:15px;color:#555">uptoai.cz</div><div style="position:absolute;right:64px;bottom:64px;font-size:15px;color:#555">Adam Klásek</div>'
steps=[("Najdi, co děláš ručně každý týden","Projdi poslední týden v kalendáři a e-mailu. Zapiš každou činnost, která se opakuje."),("Vyber jednu s největším časem","Začni tou, která zabere nejvíc minut a má jasná pravidla."),("Spoj nástroje, které už máš","E-mail, tabulka a účetnictví se dají propojit přes Make bez programování.")]
body="".join(f'<div style="display:flex;gap:22px;margin-top:34px"><div style="flex:none;width:44px;height:44px;border-radius:50%;background:{INK if i<2 else PT};color:#fff;font-size:18px;font-weight:600;display:flex;align-items:center;justify-content:center">{i+1}</div><div><div style="font-size:22px;font-weight:600">{a}</div><div style="font-size:17px;line-height:1.5;color:#3a3a3a;margin-top:6px">{b}</div></div></div>' for i,(a,b) in enumerate(steps))
a2 = grid(AW,AH,40)+f'<div style="position:absolute;left:64px;top:70px;font-size:15px;font-weight:600;color:{PT};letter-spacing:.14em">AUTOMATIZACE 01</div><div class="serif" style="position:absolute;left:64px;right:64px;top:105px;font-size:54px;line-height:1.05">Faktury jdou <i>samy</i> do účetnictví</div><div style="position:absolute;left:64px;right:64px;top:250px">{body}</div><div style="position:absolute;left:64px;right:64px;top:720px;background:{HL};border-radius:14px;padding:26px 30px"><div style="font-size:15px;font-weight:600;letter-spacing:.1em">ÚSPORA</div><div class="serif" style="font-size:40px;margin-top:6px">z 90 minut týdně na <i>10 minut</i></div></div><div style="position:absolute;left:64px;bottom:64px;display:flex;align-items:center;gap:10px;font-size:15px;color:#555"><img src="{logo}" style="width:28px;height:28px">uptoai.cz</div><div style="position:absolute;right:64px;bottom:64px;font-size:15px;color:#555">2</div>'
designs["sablona-pdf-lead-magnet"]=(AW,AH,[a1,a2],["Titulní strana","Obsahová strana"])

# ===== KNIHOVNA v2 (ClickUp 1ampw4ucbzp) =====
MONO="font-family:'JetBrains Mono',monospace"
def lab(t,top=150,left=90,c=PT): return f'<div style="position:absolute;left:{left}px;top:{top}px;font-size:28px;font-weight:600;color:{c};letter-spacing:.12em">{t}</div>'
def head(t,top=200,size=96,left=90,right=90): return f'<div class="serif" style="position:absolute;left:{left}px;right:{right}px;top:{top}px;font-size:{size}px;line-height:1.05">{t}</div>'
# Papir: seznam
li=[("Faktury z e-mailu","rovnou do účetnictví"),("Rezervace z webu","do kalendáře i s připomínkou"),("Poptávky","do tabulky a odpověď do 5 minut"),("Upomínky","odejdou samy po splatnosti"),("Týdenní report","v pondělí v 8:00 v e-mailu")]
k1=grid(W,H)+lab("SEZNAM")+head("Co nechat dělat <i>automatizaci</i>")+''.join(f'<div style="position:absolute;left:90px;right:90px;top:{450+i*118}px;display:flex;gap:34px;align-items:baseline;border-top:2px dotted #999;padding-top:22px"><div class="serif" style="width:60px;font-size:56px;color:{PT if i==len(li)-1 else INK}">{i+1}</div><div><span style="font-size:40px;font-weight:600">{a}</span><span style="font-size:32px;color:#555"> {b}</span></div></div>' for i,(a,b) in enumerate(li))+foot(W,H,"2 / 7")
# Papir: pred / po
rows=[("Faktury","90 min","5 min"),("Poptávky","60 min","10 min"),("Report","45 min","0 min")]
col=lambda x,t,bg: f'<div style="position:absolute;left:{x}px;top:430px;width:430px;height:620px;border-radius:24px;{bg};padding:40px 40px"><div style="font-size:28px;font-weight:600;letter-spacing:.12em">{t}</div>'
k2=grid(W,H)+lab("PŘED / PO")+head("Stejný týden, <i>jiný pátek</i>")+col(90,"RUČNĚ","background:rgba(255,255,255,.65);border:2px solid #111")+''.join(f'<div style="margin-top:44px"><div style="font-size:30px;color:#555">{a}</div><div class="serif" style="font-size:72px;line-height:1">{b}</div></div>' for a,b,c in rows)+'</div>'+col(560,"AUTOMATICKY","background:"+HL)+''.join(f'<div style="margin-top:44px"><div style="font-size:30px;color:#555">{a}</div><div class="serif" style="font-size:72px;line-height:1;color:{PT}"><i>{c}</i></div></div>' for a,b,c in rows)+'</div>'+f'<div class="small" style="position:absolute;left:90px;right:90px;top:1100px">Celkem 3 hodiny 15 minut ručně proti 15 minutám.</div>'+foot(W,H,"3 / 7")
# Papir: princip
k3=grid(W,H,54,"#D9D7CF",dots=True)+lab("PRINCIP")+f'<div style="position:absolute;left:90px;top:300px;width:80px;height:8px;background:{PT}"></div>'+'<div class="serif" style="position:absolute;left:90px;right:90px;top:360px;font-size:100px;line-height:1.1"><i>„Co děláš třikrát, to napiš. Co napíšeš, to zautomatizuj.“</i></div><div class="small" style="position:absolute;left:90px;right:90px;top:1060px">Pravidlo, podle kterého vybírám, co automatizovat jako první.</div>'+foot(W,H,"4 / 7")
# Papir: prompt
prompt="Jsi asistent pro fakturaci. Z přiloženého e-mailu vytáhni dodavatele, číslo faktury, částku s DPH a datum splatnosti. Vrať jen tabulku."
k4=grid(W,H)+lab("PROMPT")+head("Zkopíruj a <i>použij hned</i>")+f'<div style="position:absolute;left:90px;right:90px;top:460px;background:#fff;border:2px solid #111;border-radius:24px;padding:48px 52px 130px"><div style="{MONO};font-size:20px;color:#777;margin-bottom:22px">prompt.txt</div><div style="{MONO};font-size:36px;line-height:1.5">{prompt}</div><div style="position:absolute;right:40px;bottom:36px;background:{INK};color:{PAPER};border-radius:40px;padding:16px 34px;font-size:28px;font-weight:600">Zkopíruj</div></div>'+f'<div class="small" style="position:absolute;left:90px;right:90px;top:1130px">Funguje v ChatGPT i Claude. Uložit, ať ho najdeš.</div>'+foot(W,H,"5 / 7")
# Papir: kroky
st=[("Najdi","co děláš ručně každý týden"),("Zapiš","pravidla jako recept"),("Propoj","nástroje, které už máš")]
k5=grid(W,H)+lab("KROKY")+head("Tři kroky k první <i>automatizaci</i>")+f'<svg width="1080" height="1350" style="position:absolute;left:0;top:0"><path d="M 150 520 L 150 1020" stroke="{INK}" stroke-width="3" stroke-dasharray="4 14" stroke-linecap="round"/></svg>'+''.join(f'<div style="position:absolute;left:105px;top:{480+i*250}px;display:flex;gap:44px;align-items:center"><div class="serif" style="flex:none;width:90px;height:90px;border-radius:50%;background:{PT if i==2 else INK};color:{PAPER};font-size:54px;display:flex;align-items:center;justify-content:center">{i+1}</div><div><div class="serif" style="font-size:72px;line-height:1">{a}</div><div style="font-size:32px;color:#555;margin-top:8px">{b}</div></div></div>' for i,(a,b) in enumerate(st))+foot(W,H,"6 / 7")
# Papir: vysledek
k6=grid(W,H)+lab("VÝSLEDEK")+head("Za rok to dělá",210,88)+f'<div style="position:absolute;left:80px;top:530px;width:560px;height:110px;background:{HL}"></div><div class="serif" style="position:absolute;left:90px;top:360px;font-size:300px;line-height:1">169</div><div class="serif" style="position:absolute;left:90px;top:700px;font-size:88px;line-height:1.1"><i>hodin navíc</i></div>'+f'<div style="position:absolute;left:90px;right:90px;top:900px;border-top:2px dotted #999;padding-top:30px"><div style="{MONO};font-size:34px;line-height:1.6">3 h 15 min × 52 týdnů = 169 h</div><div style="{MONO};font-size:34px;line-height:1.6">= 21 pracovních dní</div></div>'+foot(W,H,"7 / 7")
designs["sablona-papir-knihovna"]=(W,H,[k1,k2,k3,k4,k5,k6],["Seznam","Před / po","Princip","Prompt","Kroky","Výsledek"])
# Stul: stack + hype vs realita
sfoot=lambda n: foot(W,H,n,dark=True).replace('color:#9299AA','color:#F2F1ED')
ph=[("START","Airtable","Notion"),("BUILD","Make","n8n"),("SELL","Zoho Mail","Calendly"),("RUN","Claude","Buffer")]
s3=photo+f'<div style="{card};top:170px"><div class="serif" style="font-size:72px;line-height:1.05">Můj stack <i>ve 4 fázích</i></div>'+''.join(f'<div style="display:flex;align-items:center;gap:30px;padding:30px 0;border-top:1px solid #DDD;margin-top:{26 if i==0 else 0}px"><div style="width:150px;font-size:26px;font-weight:600;letter-spacing:.12em;color:{PT}">{f}</div>'+''.join(f'<div style="background:#fff;border:1px solid #CCC;border-radius:40px;padding:14px 28px;font-size:32px;font-weight:600">{t}</div>' for t in (a,b))+'</div>' for i,(f,a,b) in enumerate(ph))+'</div>'+sfoot("3 / 4")
hv=[("Hype","AI za tebe udělá celou firmu","#E4E2DC","#555"),("Realita","AI ti vrátí 4 hodiny týdně na nudné práci",HL,INK)]
s4=photo+f'<div style="{card};top:170px"><div class="serif" style="font-size:72px;line-height:1.05;margin-bottom:40px">Hype <i>vs realita</i></div>'+''.join(f'<div style="background:{bg};border-radius:20px;padding:40px 44px;margin-top:28px"><div style="font-size:26px;font-weight:600;letter-spacing:.12em;color:{c}">{a.upper()}</div><div class="serif" style="font-size:58px;line-height:1.12;margin-top:12px;color:{c}">{b}</div></div>' for a,b,bg,c in hv)+'</div>'+sfoot("4 / 4")
designs["sablona-stul-knihovna"]=(W,H,[s3,s4],["Stack nástrojů","Hype vs realita"])
# LinkedIn obalka 1200x1500
LW,LH=1200,1500
l1=grid(LW,LH)+lab("PRO FIRMY 10 AŽ 100 LIDÍ",180,100)+head('<span class="hl">5</span> procesů, které ve firmě automatizujeme <i style="white-space:nowrap">jako první</i>',240,136,100,100)+'<div class="small" style="position:absolute;left:100px;right:100px;top:1060px;font-size:36px">Z praxe Uptoai. Co přináší nejvíc času za nejmíň peněz.</div>'+foot(LW,LH,"Projeď dokument  →").replace("left:80px","left:100px").replace("right:80px","right:100px")
designs["sablona-linkedin-obalka"]=(LW,LH,[l1],["Obálka LinkedIn"])
# LinkedIn dokumentovy karusel 1080x1350
d1=grid(W,H)+lab("DOKUMENT · 6 STRAN")+head('Jak firma s 30 lidmi ušetří <i style="white-space:nowrap">40 hodin</i> měsíčně',220,110)+'<div class="small" style="position:absolute;left:90px;top:1060px;width:800px">Přehled pro jednatele a provozní ředitele.</div>'+foot(W,H,"1 / 6")
d2=grid(W,H)+lab("01")+head("Schvalování faktur <i>bez <span style='white-space:nowrap'>e-mailového</span> ping-pongu</i>",200,84)+diagram()+'<div class="small" style="position:absolute;left:90px;right:90px;top:960px;font-size:34px">Faktura přijde, systém ji přiřadí schvalovateli a po schválení ji založí v účetnictví. Úspora 12 hodin měsíčně.</div>'+foot(W,H,"2 / 6")
d3=grid(W,H)+head("Chcete to <i>u vás?</i>",330,120)+f'<div style="position:absolute;left:90px;right:90px;top:640px;background:{HL};border-radius:24px;padding:48px 52px"><div class="serif" style="font-size:60px;line-height:1.15">Napište mi do zpráv, projdeme vaše procesy za 30 minut.</div></div><div class="small" style="position:absolute;left:90px;top:1050px">Adam Klásek, Uptoai</div>'+foot(W,H,"6 / 6")
designs["sablona-linkedin-dokument"]=(W,H,[d1,d2,d3],["Obálka","Obsah","CTA"])
# Story 1080x1920
sw,sh=1080,1920
def story(lbl,ttl,sub,btn):
    return grid(sw,sh)+f'<div style="position:absolute;left:0;right:0;top:360px;text-align:center;font-size:32px;font-weight:600;color:{PT};letter-spacing:.12em">{lbl}</div><div class="serif" style="position:absolute;left:90px;right:90px;top:440px;text-align:center;font-size:130px;line-height:1.02">{ttl}</div><div class="small" style="position:absolute;left:120px;right:120px;top:960px;text-align:center;font-size:40px">{sub}</div><div style="position:absolute;left:190px;right:190px;top:1150px;border:3px dashed #999;border-radius:30px;height:220px;display:flex;align-items:center;justify-content:center;font-size:30px;color:#777">sem nálepka s odkazem</div><div style="position:absolute;left:0;right:0;top:1430px;text-align:center"><span class="serif" style="background:{HL};padding:8px 30px;font-size:64px">{btn}</span></div><div class="corner" style="left:0;right:0;top:1620px;justify-content:center"><img class="logo" src="{logo}">Uptoai</div>'
designs["sablona-story"]=(sw,sh,[story("NOVÝ POST","Faktury jdou <i>samy</i>","Nový karusel je venku. Postup na 7 slidech.","Klikni na post"),story("ZDARMA","27 promptů <i>pro freelancery</i>","PDF ke stažení, bez registrace.","Stáhni PDF")],["Nový post","PDF zdarma"])
# LinkedIn banner 1584x396
BW,BH=1584,396
b1=grid(BW,BH,44)+f'<div class="serif" style="position:absolute;left:560px;right:80px;top:80px;font-size:76px;line-height:1.05">Provozní automatizace <i>pro firmy 10 až 100 lidí</i></div><div style="position:absolute;left:560px;top:290px;font-size:28px;color:#555"><span class="hl" style="color:#111;font-weight:600">uptoai.cz</span>&nbsp;&nbsp;Make · n8n · Claude · Airtable</div><div style="position:absolute;right:70px;bottom:40px;display:flex;align-items:center;gap:12px;font-size:24px;font-weight:500;color:#555"><img src="{logo}" style="width:44px;height:44px">Uptoai</div>'
designs["sablona-linkedin-banner"]=(BW,BH,[b1],["Titulní obrázek LinkedIn"])
# IG highlight covers 1080x1920 (kruh uprostred)
icons={"Začni tady":f'<path d="M 0 -70 L 60 40 L -60 40 Z" fill="none" stroke="{INK}" stroke-width="10" stroke-linejoin="round" transform="rotate(90)"/>',
"Zdarma":f'<rect x="-70" y="-30" width="140" height="100" rx="8" fill="none" stroke="{INK}" stroke-width="10"/><rect x="-80" y="-60" width="160" height="34" rx="6" fill="none" stroke="{INK}" stroke-width="10"/><path d="M 0 -60 L 0 70" stroke="{INK}" stroke-width="10"/>',
"Automatizace":f'<circle cx="-70" cy="0" r="18" fill="{INK}"/><circle cx="70" cy="0" r="26" fill="{PT}"/><path d="M -45 0 L 38 0" stroke="{INK}" stroke-width="8" stroke-dasharray="3 16" stroke-linecap="round"/>'}
def hlc(name,ic):
    return grid(sw,sh)+f'<div style="position:absolute;left:240px;top:660px;width:600px;height:600px;border-radius:50%;background:{HL}"></div><svg width="1080" height="1920" style="position:absolute;left:0;top:0"><g transform="translate(540 960)">{ic}</g></svg><div class="serif" style="position:absolute;left:0;right:0;top:1300px;text-align:center;font-size:72px"><i>{name}</i></div>'
designs["sablona-ig-highlights"]=(sw,sh,[hlc(n,i) for n,i in icons.items()],list(icons))

ONLY=set(sys.argv[2:])
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=CHROME)
    for name,(w,h,pages,labels) in designs.items():
        if ONLY and name not in ONLY: continue
        html=f'<!doctype html><html lang="cs"><head><meta charset="utf-8"><title>{name}</title><style>{CSS}@page{{size:{w}px {h}px;margin:0}}</style></head><body>'+"".join(page(w,h,pg,label=l) for pg,l in zip(pages,labels))+'</body></html>'
        (OUT/f"{name}.html").write_text(html)
        pg=b.new_page(viewport={"width":w,"height":h}); pg.goto((OUT/f"{name}.html").resolve().as_uri()); pg.wait_for_load_state("networkidle"); pg.evaluate("document.fonts.ready")
        pg.pdf(path=str(OUT/f"{name}.pdf"),width=f"{w}px",height=f"{h}px",print_background=True,margin={"top":"0","right":"0","bottom":"0","left":"0"})
        for i in range(len(pages)):
            pg.screenshot(path=str(OUT/f"{name}-{i+1}.png"),clip={"x":0,"y":h*i,"width":w,"height":h},full_page=True)
        pg.close()
    b.close()
print("ok")
