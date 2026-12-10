#!/usr/bin/env python3
"""Generuje uptoai.cz/reference/ (výpis + stránky studií) z obsah/reference/*.json.
Spuštění z kořene repa: python3 skilly/case-study/build_reference.py
Nová studie = nový soubor obsah/reference/<slug>.json (vzor: marketingova-agentura-obchodni-proces.json) + spuštění skriptu + doplnění do sitemap.xml."""
import json, glob, re, html, os, datetime
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(R)
E = lambda s: html.escape(s, quote=False)
CAL = "https://calendly.com/adaklasek/meet"
BASE = open("reference/index.html", encoding="utf-8").read()
if "<!--REFBASE-->" not in BASE:
    # první běh: ulož základ (hlavička + patička) do šablony
    head = BASE[:BASE.index('<main')]
    foot = BASE[BASE.index('</main>')+7:]
    open("skilly/case-study/ref-base.html", "w", encoding="utf-8").write(head + "<!--REFBASE-->" + foot)
base = open("skilly/case-study/ref-base.html", encoding="utf-8").read()
if "ref.css" not in base:
    base = base.replace("</head>", '<link rel="stylesheet" href="/reference/ref.css?v=20261210">\n</head>')
    open("skilly/case-study/ref-base.html", "w", encoding="utf-8").write(base)

def page(main, title, desc, url, ld):
    h = base
    h = re.sub(r"<title>.*?</title>", f"<title>{E(title)} | uptoai.cz</title>", h, flags=re.S)
    h = re.sub(r'(<meta name="description" content=")[^"]*', r"\g<1>" + html.escape(desc), h)
    h = re.sub(r'(<link rel="canonical" href=")[^"]*', r"\g<1>" + url, h)
    h = re.sub(r'(<meta property="og:title" content=")[^"]*', r"\g<1>" + html.escape(title), h)
    h = re.sub(r'(<meta property="og:description" content=")[^"]*', r"\g<1>" + html.escape(desc), h)
    h = re.sub(r'(<meta property="og:url" content=")[^"]*', r"\g<1>" + url, h)
    h = re.sub(r'<script type="application/ld\+json">.*?</script>', '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>', h, count=1, flags=re.S)
    return h.replace("<!--REFBASE-->", main)

studies = sorted((json.load(open(f, encoding="utf-8")) for f in glob.glob("obsah/reference/*.json")), key=lambda s: s["order"])
SHOTS = [("make-sales-slack","Obchodní scénář: deal v HubSpotu podle fáze založí kanál ve Slacku, přizve lidi a aktualizuje firmu"),("make-onboarding","Založení klienta: složky na Google Disku a zpráva do Slacku"),("make-kalendar","Navazující scénář pro schůzky a podklady k callu"),("make-mapa","Mapa všech propojených automatizací v Make")]

def study_main(s):
    o = ['<main class="ref">', '<p class="ref-eyebrow">Případová studie · ' + E(s["client"]) + '</p>', f'<h1>{E(s["title"])}</h1>']
    o.append('<div class="intro">' + "".join(f"<p>{E(p)}</p>" for p in s["intro"]) + '</div>')
    if s.get("callout"): o.append(f'<p class="callout">{E(s["callout"])}</p>')
    o.append('<div class="stats">' + "".join(f'<div class="stat"><b>{E(a)}</b><span>{E(b)}</span></div>' for a, b in s["stats"]) + '</div>')
    o.append('<ul class="tools">' + "".join(f"<li>{E(t.strip())}</li>" for t in s["tools"].split(",")) + '</ul>')
    for sec in s["sections"]:
        if sec.get("shots") and s["slug"] == "marketingova-agentura-obchodni-proces":
            o.append('<h2>Jak to vypadá v Make</h2><div class="shots">' + "".join(f'<figure><img src="/reference/img/{n}.webp" alt="{E(c)}" loading="lazy"><figcaption>{E(c)}</figcaption></figure>' for n, c in SHOTS) + '</div>')
            continue
        if sec.get("shots"): continue
        o.append(f'<h2>{E(sec["h"])}</h2>')
        for p in sec.get("p", []): o.append(f"<p>{E(p)}</p>")
        if sec.get("steps"): o.append('<ol class="steps">' + "".join(f"<li>{E(x)}</li>" for x in sec["steps"]) + '</ol>')
        if sec.get("items"): o.append('<ul class="sol">' + "".join(f"<li><strong>{E(a)}:</strong> {E(b)}</li>" for a, b in sec["items"]) + '</ul>')
        if sec.get("after"): o.append(f'<p style="margin-top:18px">{E(sec["after"])}</p>')
        if sec.get("table"):
            o.append('<div class="bfa" role="table" aria-label="Před a po"><div class="bfa-head"><span></span><span>PŘED</span><span></span><span>PO</span></div>' + "".join(f'<div class="bfa-row" role="row"><div class="bfa-label">{E(a)}</div><div class="bfa-box">{E(b)}</div><div class="bfa-arrow" aria-hidden="true">→</div><div class="bfa-box po">{E(c)}</div></div>' for a, b, c in sec["table"]) + '</div>')
    if s.get("quote"): o.append(f'<blockquote class="quote"><p>„{E(s["quote"])}“</p><cite>{E(s["quote_by"])}</cite></blockquote>')
    if s.get("result"): o.append(f'<p class="result">{E(s["result"])}</p>')
    o.append(f'<div class="cta-box"><h2>{E(s["cta_h"])}</h2><p>{E(s["cta_p"])}</p><a class="btn btn-volt" href="{CAL}">{E(s["cta_btn"])} <span class="arr">→</span></a></div>')
    o.append('<p style="margin-top:40px"><a href="/reference/">← Všechny reference</a></p></main>')
    return "\n".join(o)

for s in studies:
    url = f"https://uptoai.cz/reference/{s['slug']}/"
    ld = {"@context":"https://schema.org","@type":"Article","headline":s["title"],"description":s["description"],"author":{"@type":"Person","name":"Adam Klásek"},"publisher":{"@type":"Organization","name":"uptoai.cz","url":"https://uptoai.cz"},"datePublished":s["date"],"dateModified":datetime.date.today().isoformat(),"inLanguage":"cs","mainEntityOfPage":url,"about":"Případová studie automatizace"}
    open(f"reference/{s['slug']}/index.html", "w", encoding="utf-8").write(page(study_main(s), s["title"], s["description"], url, ld))

cards = []
for s in studies:
    href = f"/reference/{s['slug']}/"
    mini = "".join(f"<div><b>{E(a)}</b><span>{E(b)}</span></div>" for a, b in s["stats"])
    cards.append(f'<article class="ref-card"><p class="ref-eyebrow">{E(s["client"])}</p><h2><a href="{href}">{E(s["title"])}</a></h2><p>{E(s["description"])}</p><div class="mini">{mini}</div><a class="btn btn-primary" href="{href}">Přečíst celou studii <span class="arr">→</span></a></article>')
main = '<main class="ref"><p class="ref-eyebrow">Reference</p><h1>Co jsme automatizovali a kolik to přineslo</h1><p class="lead">Studie jsou anonymní. Podrobnosti rádi ukážeme na auditu.</p><div class="ref-list">' + "".join(cards) + '</div>' + f'<div class="cta-box"><h2>Chcete takový výsledek i u sebe?</h2><p>Za 30 minut projdeme vaše procesy a řekneme, co automatizovat jako první.</p><a class="btn btn-volt" href="{CAL}">Rezervovat bezplatnou konzultaci <span class="arr">→</span></a></div></main>'
ld = {"@context":"https://schema.org","@type":"CollectionPage","name":"Reference uptoai.cz","url":"https://uptoai.cz/reference/","hasPart":[{"@type":"Article","headline":s["title"],"url":f"https://uptoai.cz/reference/{s['slug']}/"} for s in studies]}
open("reference/index.html", "w", encoding="utf-8").write(page(main, "Reference a případové studie", "Případové studie automatizací od uptoai.cz: konkrétní firmy, konkrétní čísla před a po.", "https://uptoai.cz/reference/", ld))
print("hotovo:", len(studies), "studií")
