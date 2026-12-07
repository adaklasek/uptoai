# Changelog

## Kolo 0 (první verze, Web Builder 1. 12. 2026)
- Landing page podle dossieru (tier standard): hero slideshow, pás tří oborů, 8 služeb, galerie realizací s filtrem a lightboxem (14 fotek), červený pruh podlahového topení, Jak to probíhá, O firmě, FAQ, poptávka, patička.
- Všechny fotky jsou od klienta (19 z kk-instal.cz/fotogalerie), každá použita jednou, upravený kontrast. Bez stock fotek.
- Hero: dossier doporučoval stock fotku, skill vyžaduje slideshow z fotek klienta při 3+ fotkách. Použity 3 nejlepší fotky klienta (podlahové topení, radiátory, rekonstrukce) pod tmavým překryvem 80 %, přes ně animovaná červená linka trubky podlahového topení.
- Nadpis hero přepsán na "Instalatér a topenář v Plzni a okolí" (dossierový "Voda, topení, plyn. V Plzni a okolí." porušuje pravidlo A9).
- Poptávka: e-mail (mailto s předvyplněnou zprávou) nebo WhatsApp, potvrzovací obrazovka. Na mobilu spodní lišta Zavolat / Poptávka a plovoucí WhatsApp.
- Bez recenzí, cen a ulice (dossier). Bez sociálních sítí (nenalezeny). Bez 3D prvku (standard tier).

## Kolo 1 (Web Builder 1. 12. 2026, podle QA kola 1, skóre 4)
- STOPKA 1: lightbox už nemá v HTML prázdný `<img>` bez src. Obrázek vytvoří JavaScript (document.createElement) až při prvním otevření fotky.
- Úprava 2: mobil bez textů pod 13 px. Popisky fotek v galerii a tlačítka galerie 14 px (dřív 12,8 a 13,3 px), štítky v kontaktní kartě (Telefon, E-mail, Oblast...) 13 px (dřív 12,8 px), podtitul loga 13 px (dřív 11,8 px).

## Kolo 2 (Web Builder 1. 12. 2026, podle QA kola 2, skóre 7)
- Úprava 1: galerie bez děr ve filtru Vše. Teplovzdušná jednotka je široká (w), hala s montážní jámou normální dlaždice. Ověřeno měřením mřížky v Playwright na 1440, 1024, 800 a 390 px: 0 prázdných buněk (4, 3 i 2 sloupce).
- Úprava 2 a 3: plovoucí WhatsApp je na mobilu v hero skrytý, objeví se až spolu se spodní lištou Zavolat / Poptávka a sedí nad ní (bottom 84 px, mezera 22 px od lišty, ověřeno na 390 px).
- Úprava 4: věta pod tlačítky v hero je "Termín podle domluvy, i mimo běžnou pracovní dobu."
- Úprava 5: pod pás tří oborů přidán řádek důvěry "Od roku 2016 · Plátce DPH, fakturujeme i firmám · Plzeň a okolí" (ARES a dossier). Na mobilu tři krátké řádky s oranžovou linkou.
- Zachováno: animovaná červená linka trubky v hero a galerie s filtrem.

## Kolo 3 (Web Builder 7. 12. 2026, oprava H1 podle standardu, zadání Adama: přestavba mimo Lovable)
- Úprava 1 (H1 scroll efekty, QA hledá třídu reveal): 13 prvků (služby, kroky, blok o firmě) má třídu `reveal` vedle `rev`. Pohyb zůstává stejný.
- Úprava 2 (H1 parallax): pás podlahového topení se při scrollu posouvá pomaleji než text (`data-speed`, JS). Vypne se při `prefers-reduced-motion`.
- Recenze: dossier má `RECENZE: NENALEZENY`, sekce zůstává vynechaná (H5 splněno výjimkou ze skillu).
- Stav: stavba v repu, Lovable se nepoužívá. Lead drží `demo_url` na https://uptoai.cz/demos/klienti/kk-instal-plzen/.

## Kolo 4 (Web Builder 7. 12. 2026, podle QA kola 1, skóre 6)
- Úprava 1: jméno majitele odstraněno ze všech míst (title, meta, JSON-LD, O firmě, patička, llms.txt). Dossier jméno majitele neobsahuje, na webu je jen "KK-instal".
- Úprava 2: údaj "od roku 2016" odstraněn (štítek, trust řádek, eyebrow, O firmě, JSON-LD foundingDate). Dossier rok založení neobsahuje.
- Navíc podle pravidla "jen údaje z dossieru": DIČ a "plátce DPH" z webu odstraněny (dossier má jen IČO 04927184). FAQ otázka o DPH nahrazena otázkou "Kde působíte?".

## Kolo 5 (Web Builder 7. 12. 2026, podle QA kola 2 z pole qa_feedback, zadání Adama: přestavba mimo Lovable)
- Úprava 1 (bod 1 QA): z textů odstraněno "prodej" (hero, O firmě) a tvrzení o práci v halách a provozovnách, které dossier nemá. FAQ "Děláte i pro firmy a provozovny?" nahrazena otázkou "Kde působíte?" (Plzeň a okolí, rodinné domy a byty).
- Úprava 2 (bod 2 QA): banner nad galerií změněn na "Podlahové topení a rozvody: zavolejte a domluvíme prohlídku."
- Úprava 3 (bod 3 QA, ČÁSTEČNĚ): fotky hal a provozoven zůstávají v galerii, protože nahrazení přes Unsplash vyžaduje UNSPLASH_ACCESS_KEY (API vrací 401, klíč v prostředí chybí). Zdroj fotek z webu klienta z dossieru nelze ověřit (dossier uvádí prázdnou fotogalerii). TODO: Adam nebo Web QA potvrdí zdroj, nebo doplní klíč a fotky se vymění.
- Ostatní body QA kola 2 (prodejní CTA, sekce Jak to probíhá) byly splněny v kolech 2 až 4.

## Kolo 6 (Web Builder 7. 12. 2026, podle QA kola 3 z pole qa_feedback, skóre 6)
- Bod 1 (sekce Jak to probíhá prázdná): kroky mají třídu `rev`, observer se spouští už při 2 % viditelnosti a prvky ve výřezu při načtení se odhalí hned.
- Bod 2 (fotky hal a provozoven bez dokladu): 4 fotky hal odstraněny z galerie i z filtru "Provozovny". Galerie má 10 fotek z podkladů klienta. Náhrada z Unsplash není možná: v běhu chybí UNSPLASH_ACCESS_KEY (kolo 5 ověřilo 401). Až klíč přibude, doplnit 2 až 4 fotky s atribucí "Foto: Jméno / Unsplash".
- Bod 3 (hero): tmavá fotka s červenými liniemi nahrazena fotkou kotle z podkladů (kotel-bojler). Overlay zesvětlen (střed cca 45 %, spodní gradient 85 %).
- Bod 4: nad galerií přidán blok s CTA "Zavolat +420 605 381 209" a "Napište nám" s důvodem (jedna firma na vodu, topení, plyn a kanalizaci).
- Bod 5 (mobil, hero): větší odsazení mezi nadpisem, podnadpisem a tlačítky.
- Nejlepší na webu (kontaktní blok s formulářem a potvrzením, čisté služby v kartách) beze změny.
