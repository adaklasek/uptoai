#!/usr/bin/env python3
"""Automatická kontrola demo webu Uptoai (tvrdé brány před vizuálním hodnocením).

Použití:
  python3 skilly/web-qa/qa_check.py <url> [--dossier cesta/DOSSIER.md] [--out slozka]

Výstup: JSON na stdout + screenshoty (desktop 1440, mobil 390) do --out.
Každý nález s "stop": true znamená, že web nesmí jít dál (web_stage = rebuild).
Nová Adamova připomínka = nové pravidlo v CHECKS nebo v PATOS níže (regresní test).
"""
import json, re, sys, argparse, pathlib, urllib.request
from playwright.sync_api import sync_playwright

EMOJI = re.compile("[\U0001F300-\U0001FAFF\U00002600-\U000027BF\U0001F000-\U0001F2FF]")
PLACEHOLDER = re.compile(r"lorem ipsum|jméno příjmení|vaše firma|popis služby|\[email\]|\[hodiny\]|123[- ]?456[- ]?789|\bTODO\b", re.I)
GENERATOR = re.compile(r"lovable|gptengineer|edit with|built with|made with|wix\.com|webnode", re.I)
# AI patos (demo-web-standards A9). Při každé Adamově připomínce sem přidej vzor.
PATOS = [
    r"(^|[.!?]\s+)Žádné [^.!?]{1,40}\.", r"(^|[.!?]\s+)Bez [^.!?]{1,40}\.", r"za minutu", r"bez starostí",
    r"postaráme se o vše", r"v klidu", r"žádné příplatky", r"žádné kompromisy", r"jedinečn", r"nezapomenuteln",
    r"dokonal", r"špičkov", r"vášn", r"zážitek, kter", r"posuňte", r"objevte", r"zažijte",
]
# A10: přívlastky povolené jen se zdrojem v dossieru
UNSUPPORTED = ["nejlepší", "rychlý", "stabilní", "prémiov", "luxusní", "profesionální", "moderní"]

def scroll_all(page):
    # loading="lazy" obrázky se pod základním scrollem nenačtou, proto je přepneme na eager a počkáme na ně (22.12.2026: falešné "rozbité obrázky").
    page.evaluate("""async () => { document.querySelectorAll('img[loading=lazy]').forEach(i => i.loading = 'eager'); for (let y = 0; y < document.body.scrollHeight; y += 500) { window.scrollTo(0, y); await new Promise(r => setTimeout(r, 120)); } window.scrollTo(0, 0); }""")
    try:
        page.wait_for_function("() => [...document.images].every(i => i.complete)", timeout=20000)
    except Exception:
        pass

def http_ok(url):
    # Obrázek, který se v prohlížeči nedonačetl, ale server vrací 200 a tělo, není rozbitý (22.12.2026).
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "uptoai-qa/1.0"})
        with urllib.request.urlopen(req, timeout=15) as r:
            return r.status == 200 and len(r.read(64)) > 0
    except Exception:
        return False

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("url"); ap.add_argument("--dossier"); ap.add_argument("--out", default="/tmp/qa")
    a = ap.parse_args()
    out = pathlib.Path(a.out); out.mkdir(parents=True, exist_ok=True)
    dossier = pathlib.Path(a.dossier).read_text() if a.dossier else ""
    f = []
    def add(rule, stop, msg): f.append({"pravidlo": rule, "stop": stop, "nalez": msg})

    with sync_playwright() as p:
        b = p.chromium.launch(args=["--use-gl=swiftshader", "--enable-webgl", "--ignore-gpu-blocklist"])
        errors = []
        page = b.new_page(viewport={"width": 1440, "height": 900})
        page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.goto(a.url, wait_until="networkidle", timeout=60000)
        scroll_all(page); page.wait_for_timeout(1500)
        page.screenshot(path=str(out / "desktop.png"), full_page=True)
        html = page.content()
        text = page.evaluate("document.body.innerText")
        info = page.evaluate("""() => ({
          imgs: [...document.images].map(i => ({src: i.currentSrc || i.src, ok: i.complete && i.naturalWidth > 0, w: i.naturalWidth})),
          bgImgs: [...document.querySelectorAll('*')].filter(e => getComputedStyle(e).backgroundImage.includes('url(')).length,
          links: [...document.links].map(l => l.href),
          iframes: [...document.querySelectorAll('iframe')].map(i => i.src),
          forms: document.forms.length,
          noindex: !!document.querySelector('meta[name=robots][content*=noindex]'),
          jsonld: [...document.querySelectorAll('script[type="application/ld+json"]')].map(s => s.textContent),
          title: document.title,
          desc: (document.querySelector('meta[name=description]') || {}).content || '',
          canvas: document.querySelectorAll('canvas').length,
          animated: [...document.querySelectorAll('*')].filter(e => getComputedStyle(e).animationName !== 'none').length,
          h1: [...document.querySelectorAll('h1')].map(h => h.innerText),
          hoverRules: (() => { let n = 0; for (const sh of document.styleSheets) { try { for (const r of sh.cssRules) { const walk = rr => { if (rr.selectorText && rr.selectorText.includes(':hover')) n++; if (rr.cssRules) for (const c of rr.cssRules) walk(c); }; walk(r); } } catch (e) {} } return n; })(),
          transitions: [...document.querySelectorAll('a,button,.card,[class*=card],img')].filter(e => getComputedStyle(e).transitionDuration !== '0s').length,
          revealEls: [...document.querySelectorAll('[class*=reveal],[class*=fade],[class*=animate],[class*=appear],[class*=aos],[data-aos],[data-reveal],[class*=stagger]')].length,
          socialIcons: [...document.querySelectorAll('a')].filter(a => /instagram\\.com|facebook\\.com|tiktok\\.com|youtube\\.com|linkedin\\.com|wa\\.me|whatsapp\\.com|g\\.page|maps\\.app\\.goo\\.gl|google\\.[a-z.]+\\/maps/.test(a.href) && a.querySelector('svg,img')).length,
          reviewCards: [...document.querySelectorAll('blockquote,[class*=review],[class*=recenz],[class*=testimonial]')].length,
          stars: document.querySelectorAll('[class*=star],[aria-label*=hvězd],[aria-label*=star]').length,
          waFloat: [...document.querySelectorAll('a[href*="wa.me"],a[href*="whatsapp"]')].some(a => { let e = a; while (e && e !== document.body) { if (getComputedStyle(e).position === 'fixed') return true; e = e.parentElement; } return false; }),
          heroImgs: (() => { window.scrollTo(0, 0); const big = e => { const r = e.getBoundingClientRect(); return r.top < window.innerHeight && r.width > window.innerWidth * 0.5; }; return [...document.images].filter(big).length + [...document.querySelectorAll('body *')].filter(e => getComputedStyle(e).backgroundImage.includes('url(') && big(e)).length; })()
        })""")
        m = b.new_page(viewport={"width": 390, "height": 844}, device_scale_factor=2, is_mobile=True, has_touch=True)
        m.goto(a.url, wait_until="networkidle", timeout=60000)
        scroll_all(m); m.wait_for_timeout(1000)
        m.screenshot(path=str(out / "mobil.png"), full_page=True)
        mob = m.evaluate("""() => ({
          overflow: document.documentElement.scrollWidth - window.innerWidth,
          small: [...document.querySelectorAll('p,li,a,span,td')].filter(e => e.innerText && e.innerText.trim().length > 3 && parseFloat(getComputedStyle(e).fontSize) < 13).length,
          wide: [...document.querySelectorAll('body *')].filter(e => e.getBoundingClientRect().right > window.innerWidth + 2).slice(0, 5).map(e => e.tagName + '.' + e.className)
        })""")
        b.close()

    if EMOJI.search(text): add("A1 emoji", True, "Na webu je emoji: " + "".join(sorted(set(EMOJI.findall(text))))[:20])
    if "—" in text: add("em dash", True, "Na webu je em dash (—).")
    for mt in set(PLACEHOLDER.findall(text)): add("A3 placeholder", True, f"Placeholder: {mt}")
    for mt in set(GENERATOR.findall(html)): add("stopa nástroje", True, f"Stopa generátoru v kódu: {mt}")
    for pat in PATOS:
        for mt in re.finditer(pat, text, re.I | re.M):
            s = text[max(0, mt.start() - 30): mt.end() + 30].replace("\n", " ")
            add("A9 AI patos", True, f"…{s}…"); break
    for w in UNSUPPORTED:
        if re.search(w, text, re.I) and not re.search(w, dossier, re.I):
            add("A10 nepodložený přívlastek", True, f"'{w}' na webu, ale ne v dossieru.")
    if not any("wa.me" in l or "whatsapp" in l for l in info["links"]): add("A11 WhatsApp", True, "Chybí WhatsApp tlačítko (odkaz wa.me).")
    elif not info["waFloat"]: add("A11 WhatsApp", True, "WhatsApp odkaz není plovoucí tlačítko (position: fixed).")
    if info["heroImgs"] < 3: add("B0 hero slideshow", True, f"Hero má {info['heroImgs']} fotek, slideshow potřebuje aspoň 3.")
    for net in ["instagram.com", "facebook.com", "tiktok.com"]:
        if net in dossier and not any(net in l for l in info["links"]):
            add("A12 sociální sítě", True, f"Dossier uvádí {net}, web na něj neodkazuje.")
    for ph in set(re.findall(r"\+?420[ \d]{9,13}|\b\d{3} \d{3} \d{3}\b", text)):
        if dossier and re.sub(r"\D", "", ph)[-9:] not in re.sub(r"\D", "", dossier): add("A4 údaje z dossieru", True, f"Telefon {ph} není v dossieru.")
    ok = [i for i in info["imgs"] if i["ok"] and i["w"] >= 400]
    if len(ok) + info["bgImgs"] < 10: add("A5/H4 fotky", True, f"Jen {len(ok) + info['bgImgs']} fotek, minimum je 10 (galerie 8+).")
    scripts = " ".join(re.findall(r"<script[^>]*>.*?</script>", html, re.S | re.I)) + html
    has_io = bool(re.search(r"IntersectionObserver|ScrollTrigger|data-aos|AOS\.init", scripts))
    if not has_io or info["revealEls"] < 8: add("H1 scroll efekty", True, f"Reveal při scrollu: {info['revealEls']} prvků (minimum 8) a IntersectionObserver/ScrollTrigger {'je' if has_io else 'chybí'}.")
    if not re.search(r"parallax|data-speed|ScrollTrigger|background-attachment:\s*fixed", scripts, re.I): add("H1 parallax", False, "Nenašel jsem parallax sekci.")
    if info["hoverRules"] < 8: add("H2 hover efekty", True, f"Jen {info['hoverRules']} hover pravidel v CSS, minimum je 8.")
    if info["transitions"] < 6: add("H2 transition", True, f"Jen {info['transitions']} prvků má transition, minimum je 6.")
    kinds = sum(bool(x) for x in [re.search(r"counter|count-up|data-count|countUp", scripts, re.I), re.search(r"marquee|ticker|scroll-track", scripts, re.I), re.search(r"position:\s*sticky|pin:\s*true", scripts, re.I), re.search(r"split|SplitText|word-reveal|line-reveal", scripts, re.I), info["animated"] > 2, info["canvas"] > 0, re.search(r"kenburns|ken-burns|@keyframes", scripts, re.I)])
    if kinds < 3: add("H3 druhy animací", True, f"Jen {kinds} druhy animací, minimum je 3 (počítadla, marquee, sticky, text reveal, keyframes, canvas).")
    # Výjimka ze skillu H5: když Researcher po aktivním hledání zapsal do dossieru "RECENZE: NENALEZENY", sekce se vynechá.
    # Tolerantní zápis: "RECENZE: NENALEZENY", "RECENZE NENALEZENY", "**RECENZE:** NENALEZENY" (18.12.2026, Petr Pícha: falešná stopka).
    # Tolerantní: i položka seznamu typu "1. Recenze z Google Maps (...): NENALEZENY" (Kompletautosluzby, 21.12.2026).
    no_reviews = bool(re.search(r"^\W*RECENZE:?\**:?\s*NENALEZEN", dossier, re.M | re.I)) or bool(re.search(r"recenz[^\n]{0,100}NENALEZEN", dossier, re.I))
    if no_reviews: add("H5 recenze", False, "Dossier potvrzuje, že recenze nejsou. Sekce se vynechává.")
    elif info["reviewCards"] < 3 and not re.search(r"recenz|hodnocení", text, re.I): add("H5 recenze", True, "Chybí sekce s recenzemi (minimum 3 doslova z dossieru).")
    elif info["reviewCards"] < 3: add("H5 recenze", True, f"Recenzní karet je {info['reviewCards']}, minimum je 3 (blockquote nebo třída review/recenze).")
    # H6: když dossier nemá žádnou sociální síť nebo u sociálních sítí píše NENALEZENY, sekce se nepenalizuje (18.12.2026).
    no_social = (not re.search(r"instagram|facebook|tiktok|youtube|linkedin", dossier, re.I)) or bool(re.search(r"(sociáln|social)[^\n]{0,80}NENALEZEN|NENALEZEN[^\n]{0,80}(sociáln|social)", dossier, re.I))
    if no_social: add("H6 ikony sítí", False, "Dossier nemá sociální sítě (nebo NENALEZENY), ikony se nevyžadují.")
    elif info["socialIcons"] == 0: add("H6 ikony sítí", True, "Na webu není žádná ikona sociální sítě (odkaz s SVG nebo img na instagram, facebook, tiktok, youtube, linkedin, WhatsApp, Google profil).")
    bad = [i["src"] for i in info["imgs"] if not i["ok"] and not http_ok(i["src"])]
    if bad: add("rozbité obrázky", True, f"{len(bad)} se nenačetlo: {bad[:3]}")
    if any("google.com/maps" in s for s in info["iframes"]): add("A7 patička", False, "Mapa jako iframe, použij fotku a tlačítko Otevřít v Mapách.")
    if not info["noindex"]: add("noindex", True, "Chybí meta robots noindex.")
    if info["forms"] == 0 and not re.search(r"rezerv|objedn", text, re.I): add("A rezervace", True, "Chybí rezervace nebo kontaktní formulář.")
    if not info["jsonld"]: add("F GEO", False, "Chybí JSON-LD.")
    if not any("FAQPage" in j for j in info["jsonld"]): add("F GEO", False, "Chybí FAQPage v JSON-LD.")
    if len(info["desc"]) < 50: add("F SEO", False, "Chybí nebo je krátký meta description.")
    if info["animated"] == 0 and info["canvas"] == 0: add("B0 živost", False, "Žádná animace ani 3D, statický web dostane v rubrice max 6.")
    if mob["overflow"] > 2: add("mobil", True, f"Vodorovné přetečení o {mob['overflow']} px: {mob['wide']}")
    if mob["small"] > 5: add("mobil", False, f"{mob['small']} textů menších než 13 px na mobilu.")
    errs = [e for e in errors if "favicon" not in e]
    if errs: add("konzole", True, f"Chyby JS: {errs[:3]}")

    stops = [x for x in f if x["stop"]]
    print(json.dumps({"url": a.url, "prosel": not stops, "stopky": len(stops), "nalezy": f,
                      "screenshoty": [str(out / "desktop.png"), str(out / "mobil.png")], "title": info["title"], "h1": info["h1"]},
                     ensure_ascii=False, indent=2))
    sys.exit(0 if not stops else 1)

if __name__ == "__main__":
    main()
