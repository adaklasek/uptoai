# Changelog

## Kolo 0 (první verze, Web Builder 1. 12. 2026)
- Landing page podle dossieru, tier premium: hero slideshow (3 fotky klienta, Ken Burns, parallax při scrollu), služby a ceny ve 3 kategoriích, studio s 3D vrstvami fotek (CSS perspective, posun a natočení podle scrollu), kurz, o salonu a tým, hodnocení 5/5, FAQ, kontakt s fotkou a tlačítkem Otevřít v Mapách, patička.
- Fotky jen od klienta: interiér (Reservio banner, srovnaný o 10 stupňů) a detail obočí Powderbrows, z nich 7 výřezů (8 souborů WebP), každý výřez použitý jednou. Logo z Reservio je ve skutečnosti výřez interiéru, proto typografický wordmark. AI hero obrázek z Runware nepoužit (vypadá uměle), Unsplash bez klíče nedostupný.
- Barvy: tmavě zelená ze sametových lehátek v salonu a pudrová růžová z dossieru jako jediný akcent, krémové pozadí. Fonty Cormorant Garamond + Manrope.
- Název kurzu zkrácen na "Základní kurz prodlužování řas" (originál obsahuje slovo "dokonalých", které QA bere jako AI patos).
- Bez 3D objektu Three.js: dossier výslovně říká "žádné 3D efekty", premium efekt splněn variantou E2 (3D vrstvy a parallax).
- Rezervace: odkazy na Reservio (stávající systém klienta) v hlavičce, hero, službách, kurzu, kontaktu a mobilní liště. WhatsApp plovoucí tlačítko (mobilní číslo).
- Bez e-mailu, sociálních sítí, IČO a citací recenzí (nejsou v dossieru). Bez počtu let praxe (konflikt 13 vs 14 let).

## Kolo 1 (Web Builder 1. 12. 2026, podle QA kola 1, skóre 7)
1. Typografie: nadpisový font Cormorant Garamond nahrazen Fraunces (variabilní, latin-ext). Háčky a čárky ověřeny na screenshotu 1440 i 390 px (H1, ceny "Kč", "Obočí", "Pleť", "Než přijdete"). Velikosti nadpisů mírně zmenšeny, Fraunces je širší.
2. Fotky: hero na desktopu začíná nejostřejší fotkou interiéru (studio-salon-1419), na mobilu se interiér nezobrazuje (pixeloval) a slideshow běží jen z ostrých detailů Powderbrows a řas. Studio: menší koláž, hlavní fotka 78 % šířky v rámu max 600 px, rozmazané fotky lampa a zrcadlo zmenšeny na malé doplňky s rámem. Unsplash doplnit nešlo: chybí UNSPLASH_ACCESS_KEY a stahování přes web Unsplash je z úlohy blokované.
3. Kontakt na mobilu: fotka skryta, místo ní tlačítko "Otevřít v Mapách" mezi kontaktními tlačítky.
4. Hero pruh: "Po–So online rezervace" nahrazeno "26 služeb v rezervačním systému".
5. Služby desktop: levý sloupec se natahuje na výšku sekce, fotka Powderbrows je sticky až po konec ceníku, prázdná plocha zmizela.
6. Recenze: samostatná sekce zrušena, hodnocení 5/5 ze 2 recenzí je jeden řádek pod tlačítkem rezervace v ceníku (a dál v hero pruhu). JSON-LD aggregateRating beze změny.
