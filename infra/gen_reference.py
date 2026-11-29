#!/usr/bin/env python3
"""Generuje stránky /reference/ z dat níže. Spusť z kořene repa: python3 infra/gen_reference.py"""
import json, pathlib, html

STUDIES = [
  {
    "slug": "marketingova-agentura-obchodni-proces",
    "title": "Marketingová agentura s 30 lidmi zkrátila založení klienta ze 43 na 6 minut",
    "short": "Marketingová agentura: založení klienta ze 43 na 6 minut",
    "client": "Přední česká marketingová agentura, přibližně 30 lidí",
    "lead": "Automatizace obchodního procesu od přípravy na call po založení klienta. Každý obchodník ušetří přibližně 15 hodin týdně.",
    "tools": "HubSpot, Make, Slack, Google Drive, Claude",
    "before_after": [("Založení klienta", "43 min", "6 min"), ("Ztracené dealy", "cca 10 %", "hlídané automaticky"), ("Čas obchodníka", "ruční příprava", "o cca 15 h týdně méně")],
    "start": "Každý nový klient znamenal ruční práci: založit složku na Disku, vytvořit kanál ve Slacku, přizvat lidi, nastavit podklady. Trvalo to v průměru 43 minut. Obchodníci si před každým callem sami dohledávali informace o firmě a o lidech, kteří na call přijdou. Nabídky psali ručně.",
    "problem": "Zhruba desetina dealů se ztratila, protože u nich nikdo včas neudělal další krok. Příprava na call a psaní nabídek zabíraly obchodníkům hodiny týdně, které jim chyběly na samotný prodej.",
    "solution_intro": "Postavili jsme sadu automatizací v Make s napojením na HubSpot, Slack, Google Drive a Claude:",
    "solution": [("Založení klienta", "po uzavření dealu se automaticky vytvoří složka na Disku a kanál ve Slacku pro klienta i pro obchodní tým."),
                 ("Hlídání neaktivních dealů", "deal bez pohybu dostane upozornění dřív, než vychladne."),
                 ("Analýza klienta", "podklady z veřejných rejstříků a webu firmy připravené před callem."),
                 ("Příprava na call", "otázky na schůzku, profil člověka, který se callu účastní, a věci, na které si dát pozor."),
                 ("Pravděpodobnost dealu", "odhad šance na uzavření podle dostupných dat."),
                 ("Nabídka", "koncept nabídky připravený automaticky, obchodník ho jen upraví.")],
    "after_note": "Feedback týmu byl, že za poslední 3 týdny stihli víc práce než za posledních půl roku.",
    "process": "Začali jsme auditem obchodního procesu, pak postupně stavěli jednotlivé automatizace a každou hned předali do provozu. Údržba a další automatizace běží průběžně.",
    "shots": [("make-sales-slack.webp", "Obchodní scénář: deal v HubSpotu podle fáze založí kanál ve Slacku, přizve lidi a aktualizuje firmu"),
              ("make-onboarding.webp", "Založení klienta: složky na Google Disku a zpráva do Slacku"),
              ("make-kalendar.webp", "Navazující scénář pro schůzky a podklady k callu"),
              ("make-mapa.webp", "Mapa všech propojených automatizací v Make")],
    "cta": "Chcete zjistit, kolik hodin týdně by se dalo ušetřit u vás?",
  },
  {
    "slug": "prop-trading-emailova-kampan",
    "title": "Prop tradingová firma s 60 lidmi zvýšila open rate e-mailů ze 4 % na 21 %",
    "short": "Prop trading: open rate ze 4 % na 21 %, tržby +15 %",
    "client": "Prop tradingová firma z USA, přibližně 60 lidí",
    "lead": "Automatizace celé e-mailové kampaně pro 15 000 nových kontaktů měsíčně. Open rate vzrostl na 21 % a tržby přibližně o 15 %.",
    "tools": "Brevo",
    "before_after": [("Open rate", "4 %", "21 %"), ("Tržby", "výchozí stav", "+15 %"), ("Čas risk týmu", "100 %", "35 % (−65 %)"), ("Odesílání kampaní", "ručně", "automaticky")],
    "start": "Firma získává přibližně 15 000 nových kontaktů měsíčně. E-mailové kampaně se posílaly ručně, stejné sdělení šlo všem bez ohledu na to, v jaké fázi zákazník je a o jaký produkt se zajímá.",
    "problem": "Při 15 000 nových kontaktech měsíčně nebylo možné ručně oslovit každého ve správný moment. Open rate se držel kolem 4 %, takže většina e-mailů zůstávala nepřečtená a kontakty se neměnily v platicí zákazníky.",
    "solution_intro": "Zautomatizovali jsme celou e-mailovou kampaň v Brevu:",
    "solution": [("Zákaznická cesta", "návrh životního cyklu zákazníka od registrace po opakovaný nákup."),
                 ("Spouštěče podle vlastností kontaktu", "každý e-mail odchází ve chvíli, kdy se u kontaktu něco změní, ne podle kalendáře."),
                 ("Uvítací dopis od zakladatele", "pro každý nový kontakt."),
                 ("Sekvence po neúspěšné výzvě", "trader, který neuspěl, dostane navazující sérii místo ticha."),
                 ("Segmentace podle produktu", "jiný obsah pro zájemce o Forex a jiný pro futures a krypto, napříč zákazníky 4 segmenty.")],
    "after_note": "Vedle toho jsme pomohli postavit agenta pro zákaznickou podporu a zautomatizovali část práce risk týmu.",
    "process": "Začali jsme návrhem zákaznické cesty, pak jsme definovali spouštěče a e-maily a postupně je spouštěli. Na systému se dál pracuje průběžně.",
    "shots": [],
    "cta": "Chcete zjistit, kolik by automatizace přinesla u vás?",
  },
]

HEAD = """<!DOCTYPE html>
<html lang="cs">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title} | uptoai.cz</title>
  <meta name="description" content="{desc}">
  <link rel="canonical" href="https://uptoai.cz{path}">
  <meta name="robots" content="index, follow">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{desc}">
  <meta property="og:url" content="https://uptoai.cz{path}">
  <meta property="og:type" content="{ogtype}">
  <meta property="og:image" content="https://uptoai.cz/og-image.png">
  <meta property="og:locale" content="cs_CZ">
  <meta name="theme-color" content="#0E1116">
  <link rel="icon" type="image/svg+xml" href="/favicon.svg">
  <link rel="apple-touch-icon" href="/favicon-180.png">
  <script async src="https://www.googletagmanager.com/gtag/js?id=G-QZL82EMB1N"></script>
  <script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-QZL82EMB1N');</script>
  <script type="application/ld+json">{jsonld}</script>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,400..700&family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@500;600&family=Public+Sans:wght@600;700&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="/home.css?v=20261117a">
  <style>
    body.refp .nav {{ background: var(--dark); }}
    .ref {{ max-width: 820px; margin: 0 auto; padding: 72px 24px 80px; }}
    .ref-eyebrow {{ font-family: var(--mono); font-size: 12px; font-weight: 600; letter-spacing: .1em; text-transform: uppercase; color: var(--ink-3); margin: 0 0 16px; }}
    .ref h1 {{ font-family: var(--serif); font-weight: 600; font-size: clamp(30px, 5vw, 46px); line-height: 1.15; margin: 0 0 20px; letter-spacing: -.01em; }}
    .ref h2 {{ font-family: var(--serif); font-weight: 600; font-size: 26px; margin: 56px 0 14px; }}
    .ref .lead {{ font-size: 19px; color: var(--ink-2); margin: 0 0 12px; }}
    .ref .meta {{ font-size: 14px; color: var(--ink-3); margin: 0; }}
    .ref p, .ref li {{ color: var(--ink-2); }}
    .ref ol {{ padding-left: 22px; }} .ref ol li {{ margin-bottom: 8px; }}
    .bfa {{ margin: 40px 0 8px; display: grid; gap: 12px; }}
    .bfa-head, .bfa-row {{ display: grid; grid-template-columns: 1.1fr 1fr 28px 1fr; gap: 12px; align-items: center; }}
    .bfa-head span {{ font-family: var(--mono); font-size: 11px; font-weight: 600; letter-spacing: .1em; color: var(--ink-3); text-align: center; }}
    .bfa-label {{ font-size: 15px; color: var(--ink-2); }}
    .bfa-box {{ border: 1px solid var(--line); background: var(--surface); border-radius: var(--radius-sm); padding: 14px 12px; text-align: center; font-weight: 700; font-size: 17px; color: var(--ink); }}
    .bfa-box.po {{ background: var(--accent-soft); border: 2px solid var(--accent); }}
    .bfa-arrow {{ color: var(--ink-3); text-align: center; }}
    .shots {{ display: grid; gap: 20px; margin-top: 8px; }}
    .shots figure {{ margin: 0; }}
    .shots img {{ width: 100%; height: auto; border-radius: var(--radius-sm); border: 1px solid var(--line); display: block; }}
    .shots figcaption {{ font-size: 14px; color: var(--ink-3); margin-top: 8px; }}
    .cta-box {{ margin-top: 64px; background: var(--dark); color: var(--dark-text); border-radius: var(--radius); padding: 36px 32px; }}
    .cta-box h2 {{ color: #fff; margin: 0 0 10px; font-size: 26px; }}
    .cta-box p {{ color: var(--dark-muted); margin: 0 0 22px; }}
    .ref-list {{ display: grid; gap: 16px; margin-top: 40px; }}
    .ref-card {{ display: block; border: 1px solid var(--line); background: var(--surface); border-radius: var(--radius); padding: 28px; text-decoration: none; color: inherit; transition: border-color .2s; }}
    .ref-card:hover {{ border-color: var(--accent); }}
    .ref-card .ref-eyebrow {{ margin-bottom: 10px; }}
    .ref-card h2 {{ margin: 0 0 8px; font-size: 22px; color: var(--ink); }}
    .ref-card p {{ margin: 0; }}
    .ref-card .more {{ display: inline-block; margin-top: 14px; font-weight: 600; color: var(--ink); }}
    @media (max-width: 640px) {{
      .bfa-head {{ display: none; }}
      .bfa-row {{ grid-template-columns: 1fr 24px 1fr; }}
      .bfa-label {{ grid-column: 1 / -1; font-weight: 600; margin-top: 8px; }}
    }}
  </style>
</head>
<body class="refp">
  <header class="nav" id="nav">
    <div class="wrap">
      <a href="/" class="logo" aria-label="uptoai domů"><img src="/logo.svg" alt="" class="nav-logo-img" width="26" height="26"><span class="logo-text">upto<span>ai</span></span></a>
      <ul class="nav-links" id="navLinks">
        <li><a href="/#co-stavime">Co stavíme</a></li>
        <li><a href="/#cenik">Ceník</a></li>
        <li><a href="/reference/">Reference</a></li>
        <li><a href="/reseni/">Řešení</a></li>
        <li><a href="/blog/">Blog</a></li>
        <li><a href="https://calendly.com/adaklasek/meet" class="btn btn-volt nav-cta">Audit zdarma</a></li>
      </ul>
      <button class="burger" id="burger" aria-label="Menu" aria-expanded="false" aria-controls="navLinks">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg>
      </button>
    </div>
  </header>
"""

FOOT = """
  <footer class="foot">
    <div class="wrap">
      <span>© 2026 uptoai.cz · AI agenti a automatizace pro firmy · ČR a SR</span>
      <nav>
        <a href="/reference/">Reference</a>
        <a href="/blog/">Blog</a>
        <a href="/ochrana-osobnich-udaju/">Ochrana osobních údajů</a>
        <a href="https://www.linkedin.com/company/uptoaicz/" target="_blank" rel="noopener">LinkedIn</a>
        <a href="mailto:info@uptoai.cz">info@uptoai.cz</a>
      </nav>
    </div>
  </footer>
  <script src="/home.js" defer></script>
</body>
</html>
"""

def e(x):
    return html.escape(x).replace(" %", "\u00a0%").replace(" h ", "\u00a0h ")

def ba(rows):
    out = ['<div class="bfa" role="table" aria-label="Před a po"><div class="bfa-head"><span></span><span>PŘED</span><span></span><span>PO</span></div>']
    for label, b, a in rows:
        out.append(f'<div class="bfa-row" role="row"><div class="bfa-label">{e(label)}</div><div class="bfa-box">{e(b)}</div><div class="bfa-arrow" aria-hidden="true">→</div><div class="bfa-box po">{e(a)}</div></div>')
    out.append('</div>')
    return "".join(out)

def study_page(s):
    path = f"/reference/{s['slug']}/"
    ld = {"@context": "https://schema.org", "@type": "Article", "headline": s["title"], "description": s["lead"],
          "author": {"@type": "Person", "name": "Adam Klásek"}, "publisher": {"@type": "Organization", "name": "uptoai.cz", "url": "https://uptoai.cz"},
          "datePublished": "2026-11-29", "inLanguage": "cs", "mainEntityOfPage": "https://uptoai.cz" + path, "about": "Případová studie automatizace"}
    body = [HEAD.format(title=e(s["title"]), desc=e(s["lead"]), path=path, ogtype="article", jsonld=json.dumps(ld, ensure_ascii=False)),
            '  <main class="ref">',
            f'<p class="ref-eyebrow">Případová studie</p><h1>{e(s["title"])}</h1>',
            f'<p class="lead">{e(s["lead"])}</p><p class="meta">Klient: {e(s["client"])} · Nástroje: {e(s["tools"])}</p>',
            ba(s["before_after"]),
            f'<h2>Výchozí stav</h2><p>{e(s["start"])}</p>',
            f'<h2>Problém a jeho cena</h2><p>{e(s["problem"])}</p>',
            f'<h2>Řešení</h2><p>{e(s["solution_intro"])}</p><ol>' + "".join(f'<li><strong>{e(t)}:</strong> {e(d)}</li>' for t, d in s["solution"]) + '</ol>',
            f'<h2>Výsledky</h2><p>{e(s["after_note"])}</p>']
    if s["shots"]:
        body.append('<h2>Jak to vypadá v Make</h2><div class="shots">' + "".join(
            f'<figure><img src="/reference/img/{f}" alt="{e(c)}" loading="lazy"><figcaption>{e(c)}</figcaption></figure>' for f, c in s["shots"]) + '</div>')
    body.append(f'<h2>Jak probíhala spolupráce</h2><p>{e(s["process"])}</p>')
    body.append(f'<div class="cta-box"><h2>{e(s["cta"])}</h2><p>Za 30 minut projdeme vaše procesy a řekneme, co automatizovat jako první a kolik to ušetří.</p><a class="btn btn-volt" href="https://calendly.com/adaklasek/meet">Rezervovat audit zdarma</a></div>')
    body.append('<p style="margin-top:40px"><a href="/reference/">Všechny reference</a></p>')
    body.append('  </main>' + FOOT)
    p = pathlib.Path("reference") / s["slug"]; p.mkdir(parents=True, exist_ok=True)
    (p / "index.html").write_text("\n".join(body))

def index_page():
    ld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": "Reference uptoai.cz", "url": "https://uptoai.cz/reference/",
          "hasPart": [{"@type": "Article", "headline": s["title"], "url": f"https://uptoai.cz/reference/{s['slug']}/"} for s in STUDIES]}
    desc = "Případové studie automatizací od uptoai.cz: konkrétní firmy, konkrétní čísla před a po."
    cards = "".join(f'<a class="ref-card" href="/reference/{s["slug"]}/"><p class="ref-eyebrow">{e(s["client"])}</p><h2>{e(s["title"])}</h2><p>{e(s["lead"])}</p><span class="more">Číst studii →</span></a>' for s in STUDIES)
    page = HEAD.format(title="Reference a případové studie", desc=desc, path="/reference/", ogtype="website", jsonld=json.dumps(ld, ensure_ascii=False)) + \
        f'  <main class="ref"><p class="ref-eyebrow">Reference</p><h1>Co jsme automatizovali a kolik to přineslo</h1><p class="lead">Studie jsou anonymní. Podrobnosti rádi ukážeme na auditu.</p><div class="ref-list">{cards}</div>' + \
        '<div class="cta-box"><h2>Chcete podobná čísla u vás?</h2><p>Za 30 minut projdeme vaše procesy a řekneme, co automatizovat jako první.</p><a class="btn btn-volt" href="https://calendly.com/adaklasek/meet">Rezervovat audit zdarma</a></div></main>' + FOOT
    pathlib.Path("reference/index.html").write_text(page)

for s in STUDIES: study_page(s)
index_page()
print("ok")
