# CHANGELOG: Steinsland Jordbær (Vennesla, Norsko)

## Kolo 1 (2026-12-04), Web Builder
- Lead: zadání od Adama (4.12.2026), tier standard, web v norštině (bokmål). Fakta jen z dossieru (web farmy hommegaard.no).
- Vlastní kód HTML/CSS/JS v jednom souboru, bez Lovable a bez 3D modelu ovoce (podle poučky z 4.12.2026).
- Fonty: Fraunces (nadpisy) a Manrope (text). Barvy: #B82132, #1F3B2D, #FBF6EE, #2A2222.
- Sekce H: scroll reveal (třída reveal, reveal-left, reveal-zoom, stagger, slova po jednom), parallax pásmo, počítadlo 40+ a 3 utsalgssteder, marquee, hover efekty na tlačítkách, kartách, galerii, odkazech, ikonách sítí, počítadla.
- Hero: slideshow ze 3 fotek klienta z Unsplash, Ken Burns, fallback pro prefers-reduced-motion.
- Fotky: 10 WebP z Unsplash (CDN images.unsplash.com, ID z veřejných stránek fotek). UNSPLASH_ACCESS_KEY není nastaven (API vrací 401), proto nelze volat download_location. Chybí fotky klienta (FB a IG nebyly načteny, robots.txt).
- Adresa: sídlo Homme 10, 4715 Øvrebø (z webu farmy). Adresa Drivenesvegen 101 z zadání NENÍ na webu, dokud Adam nepotvrdí, že je to prodejní místo.
- Ceny, recenze a otevírací doba jednotlivých míst: nejsou na webu (dossier je neověřuje). Sekce recenzí vynechána (dossier: zdroje neověřené).
- Rezervace: není. Formulář ani online objednávka nejsou v dossieru, na webu je telefon a e-mail.
- WhatsApp: plovoucí tlačítko na +47 413 60 545 (ověřit, že jde o WhatsApp číslo).
- Sociální sítě: Facebook a Instagram odkazy z dossieru, ikony v kontaktu a v patičce.
- Stav sezóny: mimo sezónu (sezóna 2026 skončila 23.8.2026 podle poznámek v Airtable).
- JSON-LD LocalBusiness, noindex, llms.txt.

## Kolo 2 (2026-12-04), Web Builder (oprava podle QA kola 1)
- QA bod 1, recenze: sekce recenzí na webu není (dossier nemá ověřené recenze). Nic se nevymýšlí, čísla 72 recenzí a 98 % z Airtable na web nedávám. Rozhodne Adam, zda najít zdroj (Google, Facebook).
- QA bod 2, formulář: přidán tlačítko "Skriv til oss" (mailto) a řádek s telefonem pro větší množství. Rezervace ani formulář se nedělají (dossier).
- QA bod 3, mobil: nejmenší text zvětšen na 13 px (kontakt, patička).
- QA bod 4, GEO: přidán JSON-LD FAQPage se 4 otázkami, odpovědi jen z dossieru (sezóna, selvplukk, utsalgssteder, objednávky).
- Zachováno: vzhled, barvy, parallax na hero.

## Kolo 3 (2026-12-04), Web Builder (oprava podle QA kola 2)
- QA bod 2, kontakt: tlačítko "Skriv til oss" nahrazeno skutečným kontaktním formulářem (jméno, telefon nebo e-mail, zpráva). Bez výběru termínu, bez košíku, bez slibu objednávky. Odeslání otevře e-mail na john@hommegaard.no s vyplněným textem. Tlačítka Ring a e-mail zůstávají nad formulářem.
- QA bod 1, recenze: ZŮSTÁVÁ OTEVŘENÉ. Dossier nemá ověřené recenze (FB a IG nebyly načteny). Citace z Airtable Notes se na web nedávají. Stopku H5 nelze splnit poctivě bez zdroje. Rozhodne Adam: najít zdroj (Google profil, Facebook) nebo výjimku z H5.
- Adresa: stále Homme 10, 4715 Øvrebø (web farmy), Drivenesvegen 101 čeká na potvrzení Adama.
- Zachováno: mobilní písmo 13 px, FAQPage, parallax, barvy a fonty, žádné 3D ovoce, bez ceny, bez zmínky Lovable.
