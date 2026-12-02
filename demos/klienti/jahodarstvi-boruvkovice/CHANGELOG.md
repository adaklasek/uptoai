# CHANGELOG: Jahodářství Borůvkovice

## Kolo 1 (2026-12-02), Web Builder
- Testovací lead (Adam, 2.12.2026), tier premium. Fakta jen z pole Notes a dossieru, údaje jsou fiktivní.
- Vlastní kód HTML/CSS/JS, fonty Fraunces (nadpisy) a Manrope (text), barvy #FBF7F1, #2A2622, #B8323A, #4F6B3A.
- Premium: parallax pásmo, 3D jahoda (Three.js z jsDelivr, při selhání WebGL se prvek odstraní), sticky hlavička, WhatsApp tlačítko (+420 777 000 111).
- Povinné funkce z dossieru: tlačítko Zavolat, adresa s odkazem na mapy, sezónní nabídka, kontakt s e-mailem. Žádná online rezervace ani e-shop (nebyly zadány).
- Ceny, recenze, sociální sítě, IČO: nejsou v dossieru, na web nedány.
- JSON-LD LocalBusiness a FAQPage, noindex, llms.txt.
- Fotky: 8 WebP z Unsplash (images.unsplash.com, stažené přes veřejnou stránku vyhledávání, UNSPLASH_ACCESS_KEY není nastaven). Chybí fotka provozovny a fotky klienta (dossier žádné nemá). Sekce mapy používá fotku pole, ne fotku místa.

## Kolo 2 (2026-12-02), Web Builder (rebuild z QA kola 1)
- Hero: slideshow ze 3 fotek (hero-pole, pole-dalka, o-farme), 4 s na snímek, Ken Burns, fallback pro prefers-reduced-motion. Fotky jsou z již použitých souborů, UNSPLASH_ACCESS_KEY není nastaven, nové fotky stažit nelze.
- Kontakt: přidán formulář "Napište nám, kdy se k nám hodíte" (jméno, telefon, služba, preferovaný termín, zpráva). Odesílání přes mailto na qeds2012@email.cz, bez online objednávky a rezervace.
- Mobil: nejmenší text 14 px (štítky, eyebrow a poznámky zvětšeny z 12,8 až 13,1 px). Kontrola v Playwright: horizontální přetečení 0 px na 390 px i 1440 px.
- Beze změny: fakta, ceny (nejsou v dossieru), recenze (nejsou), sociální sítě (nejsou), noindex, bez Lovable a emoji.

## Kolo 3 (2026-12-02), Web Builder (rebuild z QA kola 2)
- Desktop: nadpis a podnadpis sekce "Jahody rostou na poli" zarovnané do stejného kontejneru jako ostatní sekce (x = 160 px na 1440 px). Pozadí sekce je teď zelený gradient bez fotky, takže se nepřekrývá s text.
- Fotky: každá fotka je na stránce jen jednou, kromě hero slideshow (3 snímky). Plovoucí karta v O farmě a fotka v mapě odstraněny, dolní galerie odstraněna. O farmě používá fotku samosběru.
- Mobil: sezónní karty ve dvou sloupcích, fotky 132 px vysoké. Výška stránky na 390 px zkrácena z více než 15 000 px na 6 726 px. Horizontální přetečení 0 px.
- Hero: tlačítko Zavolat je bílý text na červeném podkladu (kontrast přes 6:1), ponecháno.
- Beze změny: Fraunces a Manrope, teplá červená CTA, sezónní nabídka, formulář, fakta, bez Lovable a emoji, noindex.
- Omezení: vyhledávání Unsplash přes veřejnou stránku je přesměrováno (307), nové fotky nelze stáhnout. Pro nové fotky je potřeba UNSPLASH_ACCESS_KEY.

## Kolo rebuild, 2026-12-02 (Web Builder, oprava podle qa_feedback)
- Desktop: obsah pod FAQ a kontakt se teď vykreslí. Reveal používá nižší práh a fallback po 1,5 s. Ověřeno v Playwrightu na 1440 px: žádný .reveal není skrytý, všechny 4 FAQ položky jsou vidět.
- Mapa: karta má fotku farmy (img/o-farme.webp) místo prázdného bloku. Mapa jako iframe se nepoužila.
- Pás "Jahody rostou na poli": pozadí z fotky pole (img/pole-dalka.webp) s tmavým přechodem.
- Pill-boxy: přepsány na údaje z dossieru (denně 8:00 až 18:00, bez chemických postřiků, samosběr a prodej na Jahodové 12).
- Neudělano: nic z QA kola nebylo přeskočeno kromě toho, že Pexels nebyl použit (fotky jsou z již dodaných img/).

## Kolo rebuild 2, 2026-12-02 (Web Builder, doplněk k QA kolu 2)
- Hero: pod CTA řádek z dossieru "V sezóně denně 8:00 až 18:00, Jahodová 12, Borůvkovice" (bod 4 QA).
- Pás "Jahody rostou na poli": výzva "Přijeďte si natrhat" a tlačítko Zavolat +420 777 000 111 (bod 3 QA).
- Reveal skripty přesunuty z modulu three.js do samostatného skriptu. Když se CDN nenačte, obsah se i tak zobrazí (oprava rizika z bodu 1 QA). Ověřeno v Playwrightu na 390 px a 1440 px: 0 skrytých prvků, horizontální přetečení 0 px, žádná zmínka o Lovable.
- Beze změny: fakta, ceny (nejsou v dossieru), recenze (nejsou), noindex, WhatsApp tlačítko vede na číslo z dossieru.

## Kolo rebuild 3, 2026-12-02 (Web Builder, oprava podle qa_feedback kola 3, poslední kolo)
- Hero: 3D jahoda na desktopu ztlumena (opacity 0,6). Ostatní beze změny.
- Opakování: "bez chemických postřiků", "denně 8:00 až 18:00" a "sazenice" už nejsou na více než dvou místech. Odstraněny tři sloupce pod pásem (duplicitní údaje), text O farmě je jen o rodinné farmě a poli, odstraněn třetí sloupec patičky s otevírací dobou.
- Pás "Jahody rostou na poli": výzva "Přijeďte si natrhat" spojena s větou výše, tlačítko Zavolat zůstává.
- Karty sezónní nabídky: .card-body roste (flex-grow), spodní okraje karet v řádku jsou zarovnané (390 px ověřeno v Playwrightu).
- Mapa: spodní část překryvu ztmavena na 80 %.
- Otevírací doba: zvýrazněný řádek "Sezóna květen až srpen" nahoře, "Denně 8:00 až 18:00" místo "Pondělí až neděle".
- FAQ: odpovědi zkráceny na jednu větu bez nového obsahu (stejně v JSON-LD).
- Formulář: povinná jsou jen jméno a telefon (beze změny, už bylo tak).
- Fotografie: kredit Unsplash ponechán, protože kolo 1 v tomto CHANGELOGu uvádí zdroj Unsplash.
- Beze změny: fakta, ceny (nejsou v dossieru), recenze (nejsou), noindex, bez Lovable a emoji, bez online rezervace.
- Kontrola: 390 px a 1440 px bez horizontálního přetečení, žádný skrytý .reveal prvek.
- QA kolo 3 bylo poslední, další QA předávka se nenastavuje (web_stage = ready).
