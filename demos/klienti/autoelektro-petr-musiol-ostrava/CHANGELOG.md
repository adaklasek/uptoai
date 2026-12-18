# Changelog: Autoelektro Petr Musiol (Ostrava)

## 2026-12-18, kolo 3 (Web Builder, přepracování podle QA kola 2, skóre 7)
- Bod 1: galerie má 10 fotek (dlaždice 9 a 10 nově z Unsplash: diagnostika s notebookem u vozu z kola 2 zůstává, přidány dvě nové: diagnostická dílna s elektronikou vozu a doplnění oleje do motoru). Atribuce v patičce i v img/attribution.txt.
- Bod 2: reveal animace má fallback. Obsah se zobrazí i bez scrollu (po 2,5 s, při tisku, bez IntersectionObserver, při reduced motion). Prázdný pás mezi galerií a patičkou na desktopu nevzniká: ověřeno v Playwright 1440 px a 390 px, 0 skrytých prvků, bez horizontálního scrollu.
- Bod 3: rezervace nepřidána (dossier ji nevyžaduje, v HTML není žádný rezervační text ani formulář).

## 2026-12-18, kolo 2 (Web Builder, přepracování podle QA kola 1)
- Bod 1: slovo "stabilní" odstraněno (věta o chybách v chodu motoru), není v dossieru.
- Bod 2: WhatsApp tlačítko na +420 603 410 088 (wa.me), v hero, v kontaktu a plovoucí tlačítko vpravo dole.
- Bod 3: sociální sítě nejsou, žádné ikony nepřidány.
- Bod 4: bez rezervace a formuláře, kontakt je telefon, adresa a hodiny.
- Bod 5: recenze nejsou, sekce vynechána.
- Bod 6: adresa jen Ostrava, ulice se neuvádí.
- Bod 7: otevírací doba Po-Pá 8:00 až 17:00 (yoys.cz), doplněna do kontaktu a JSON-LD.
- Bod 8: fotky z Unsplash (13 kusů, každá jen jednou, atribuce v patičce). Download_location se u těchto fotek volal už v kole 1; pro kolo 2 se nevolal znovu.

## 2026-12-16, kolo 1 (Web Builder)
- První stavba. Tier standard, obor autoservis a autoelektro. Zdroj: dossier z Airtable (lead draft_web, web_stage build).
- Údaje jen z dossieru: telefon +420 603 410 088, Ostrava, služby (diagnostika motoru a elektroniky, mazání chybových hlášení, oprava řídicích jednotek, ECU motocyklů, baterie, světla).
- Neuvedeno (dossier nepotvrzuje nebo si údaje protiřečí): ulice, otevírací doba (yoys.cz 8-17, motointegrator 7-17), hodnocení, recenze (dossier: NENALEZENY), sociální sítě, WhatsApp, ceny, rezervace.
- Fotky: 13 z Unsplash (fm=webp, w 1600), každá jen jednou, atribuce v patičce.
- Vizuál: barvy a fonty podle build promptu dossieru (uhlí, ocel, akcent žlutá, Barlow Condensed a Inter). Hero slideshow ze 3 fotek, marquee, parallax, reveal při scrollu, počítadla, FAQ, JSON-LD (AutoRepair, FAQPage), noindex.
- Pro Adama k potvrzení: ulice a otevírací doba (dossier žádá potvrzení), hodnocení (zdroje se rozchází).
