---
typ: proces
platí od: 5. 12. 2026
agenti: "[[social-media]]"
---

# Social pipeline v3 (nahrazuje kroky v agenti/social-media.md, kde je rozpor)

Cíl: Adam napíše nebo nadiktuje jednu větu, zbytek udělají agenti. Adam schvaluje jen jednou, v Canvě.

## Tok
1. **Nápad.** Adamova věta nebo hlasovka (chat, Obsidian Dashboard sekce Pro COO). Agent ji zapíše do `obsah/social/podklady/<datum>-<slug>.md` podle `00-sablona-podkladu.md`.
2. **Brief.** Agent doplní: komu to pomůže, hook (nástroj + výsledek, ne obecná věta), osnova 5 až 8 slidů (1 myšlenka na slide), seznam nástrojů s logy, co je infografika nebo šipka, jedna CTA. Bez hotového briefu se nic nesází.
3. **Text.** Texty slidů, pak popisky zvlášť (viz níže). Kontrola kvality podle skillu před grafikou.
4. **Sazba.** Kopie schválené šablony z `01_TEMPLATES` do `02_WORKINGS` jako `NNN název`. Loga z knihovny log, šipky a ikony z šablony, infografika (porovnání, tok, před/po) tam, kde ji brief označí.
5. **Buffer draft.** Hotový post agent uloží jako draft (IG a LinkedIn zvlášť) a ID draftu zapíše do `social/posty.json`.
6. **Schválení (jediné).** Adam přesune design do `03_APPROVED`. Žádné další schvalování v Bufferu.
7. **Publikace.** Při dalším běhu agent najde post v `03_APPROVED`, existující draft v Bufferu přepne do fronty (`addToQueue`, nevytváří nový), design přesune do `04_PUBLISHED`.

## Canva složky
`00_TEMPLATE_DRAFTS` (FAHc3nuyu3s): první verze šablon a pokusy. Adam komentuje, agent dolaďuje. Jakmile Adam řekne "schváleno", agent šablonu přesune do `01_TEMPLATES`. Do `01_TEMPLATES` patří jen schválené šablony. Hotové posty tam nepatří.

## Popisky
- **Instagram:** 600 až 1200 znaků, hook v prvním řádku, krátké odstavce, CTA na konci (komentář s klíčovým slovem), 5 až 8 hashtagů na konci. Nekopíruje text slidů.
- **LinkedIn:** 900 až 1500 znaků, první 2 řádky jsou hook (zbytek se skrývá), osobní zkušenost nebo postřeh, 1 výzva k diskusi, max 3 hashtagy. Jiný úhel než IG, ne kopie.
- Popisek doplňuje karusel, nikdy ho nepřepisuje.

## Loga a grafika
Zdroj log: Simple Icons (npm `simple-icons`), uložená jako SVG na uptoai.cz/social/loga/, import do Canvy přes `upload-asset-from-url`. Adamova prezentace "loga" v Canvě (složka OTHERS) je ruční doplněk pro loga, která chybí.
