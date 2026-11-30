---
slug: ig-profil-highlights-pripnute
zadal: Social Media agent (ClickUp 1ampw4ucc05, navazuje na 1ampw4ucc04)
typ: obálky highlights + karusely
pro: uptoai (IG "Adam | Uptoai")
format: highlights 1080 x 1920 (kruh uprostřed), karusely 1080 x 1350
stav: ke-schvaleni
canva: https://www.canva.com/folder/FAHcaXHfoQc
---

# Obálky highlights a připnuté posty 1 a 3

## Účel
Profil IG podle `social/koncepty/2026-11-30-profil-ig-linkedin.md`: 3 obálky highlights (Začni tady, Zdarma, Automatizace), připnutý post 1 „Kdo jsem a co tu najdeš“ (6 slidů, Papír), připnutý post 3 „Materiál zdarma“ (3 slidy, Tma).

## Styl
- Highlights: papír #F2F1ED s mřížkou, limetkový kruh #DDF7A1 (600 px, celý v kruhovém výřezu IG), tečková ikona černá + tmavě zelená tečka #1F6B3A, název kurzívou EB Garamond uvnitř kruhu. Ikony: start kroužek → cíl (Začni tady), dárek (Zdarma), tři tečky v toku (Automatizace).
- Post 1: šablona Papír (EB Garamond, zvýrazňovač, tečkový diagram dnů Út/Čt/Pá, CTA karty jako v šabloně).
- Post 3: šablona Tma #0D0F1F s tečkovou mřížkou, zelená #2DBF4A, přechodová linka, adresa JetBrains Mono.
- Žádná fotka ani AI obrázek není potřeba, vše vektor a text jako vrstva.

## Texty
Přesně ze souboru konceptu. Úpravy: obálka post 1 má podtitul „Za 30 vteřin víš, jestli je to pro tebe.“ (z popisku), slide 6 má nadpis „Co teď?“, post 3 slide 2 rozdělen na 3 řádky.

## Zdroj
`social/ig/profil/render_profil.py` (bere CSS a logo z `social/sablony/render_sablony.py`), PNG a PDF v `social/ig/profil/`.

## Výsledek
| Design | Canva (složka Posty ke schválení) |
|---|---|
| Obálky highlights (3 strany: Začni tady, Zdarma, Automatizace) | https://www.canva.com/d/8I18IehTagt6jFb |
| Připnutý 1: Kdo jsem a co tu najdeš (6 slidů, Papír) FINÁL | https://www.canva.com/d/7jC9LNEGuJaP_Vq |
| Připnutý 3: Materiál zdarma (3 slidy, Tma) FINÁL | https://www.canva.com/d/V3tfSOYIJovCVcQ |

Ve složce jsou i starší importy bez „FINÁL“ (v1, v2) s chybami importu, smazat je (konektor mazání neumí).

## Známé drobnosti po importu do Canvy
- Canva bere EB Garamond v nižší váze než náhled v repu (nadpisy jsou tenčí). Kdo chce tučnější, v Canvě dát nadpisům Semi Bold.
- Připnutý 1, slide 5: mezi „sám“ a tečkou je mezera, v Canvě smazat.
- Ponaučení pro import: text, který leží pod jiným textem se stejným levým okrajem, Canva slučuje nebo zahodí. Podtitulek dávat do stejného bloku přes `<br>`, štítky dávat s odstupem aspoň 150 px od nadpisu.
