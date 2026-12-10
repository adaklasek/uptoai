---
typ: proces
platí od: 5. 12. 2026
agenti: "[[social-media]]"
---

# Social pipeline v3 (nahrazuje kroky v agenti/social-media.md, kde je rozpor)

Cíl: Adam napíše nebo nadiktuje jednu větu, zbytek udělají agenti. Adam schvaluje jen jednou, v Canvě.

## Jeden funnel v Obsidianu (od 10. 12. 2026)
Vše je v jednom souboru `Uptoai/Nápady/Inspirace sociální sítě/inspirace.md`: **1. Účty na inspiraci, 2. Příspěvky k replikaci, 3. Mé vlastní nápady** jsou vstupy, **4. Rozpracované posty** je přehled toho, co z nich agent udělal. Soubory `Nápady na posty.md` a `Rozpracované posty.md` už neexistují. Agent z každého vstupu rozpracuje podklad v `obsah/social/podklady/` (hook, očíslované slidy doslova, hodnota, silné CTA, popisek IG a LinkedIn zvlášť) a zapíše ho do sekce 4. Teprve podklad se stavem `ke-grafice` se sází v Canvě. Přepínač `spustit` se nepoužívá, agent bere nezaškrtnuté body ze sekce 3 při každém běhu.

## Tři zdroje podkladů (každý končí stejně: podklad)
Podklad je popis celého příspěvku (hook, slidy doslova, CTA, popisky IG a LinkedIn, nástroje a loga). Teprve ten předává agent dál do Canvy. Zdroj se píše do hlavičky podkladu (`zdroj: inspirace | replikace | adam`).
- **A) Inspirace (`zdroj: inspirace`).** `Uptoai/Nápady/Inspirace sociální sítě/inspirace.md`, sekce Účty na inspiraci, plus `obsah/social/zdroje-novinek.md`. Je to statický seznam zdrojů nápadů, neobnovuje se. Agent při KAŽDÉM běhu projde všechny zdroje (nejen nové odkazy), zjistí, co je tam nového od posledního běhu (nové příspěvky, novinky, funkce nástrojů), a z toho vytvoří nápady a podklady (max. 2 na běh). Stav, co už viděl, si vede v `social/zdroje-stav.json` (zdroj, naposledy projito, použité položky). Když se nic nového nenajde, to samé řekne v Běhy, ale nejdřív to opravdu zkusí (otevřít účet nebo web, ne se spoléhat na to, že přibyl odkaz).
- **B) Příspěvky k replikaci (`zdroj: replikace`).** Sekce Příspěvky k replikaci v `inspirace.md`. Virální posty od jiných, často anglické. Agent post otevře, doplní popis, co ho dělá virálním, a udělá český podklad se stejnou strukturou a myšlenkou. Doslovný text nekopíruje, použije vlastní formulace. Pokud k odkazu Adam připsal vlastní myšlenku, přidá ji do podkladu. Zdroj uvede v podkladu. Zpracovaný odkaz přesune do sekce Použité.
- **C) Adamovy hlasovky a nápady (`zdroj: adam`).** Sekce 3 Mé vlastní nápady v `inspirace.md`. Přepis hlasovky nebo věta se rozepíše do celé struktury.

## Agent se učí
1. Na začátku běhu přečte `obsah/social/poucky-od-adama.md` a použije je.
2. Komentáře k designům (Canva), poznámky v Obsidianu a pokyny z chatu zobecní do poučky a zapíše je tam.
3. Porovná, co Adam v designu změnil po agentově verzi (hotový post v 03_APPROVED vs. verze z 02_WORKINGS): opakující se úprava = nová poučka.
4. V pondělí stáhne metriky z Bufferu (`get_aggregated_post_metrics`), zapíše do `social/posty.json` a podle strategie vyřadí slabé formáty a přidá víc vítězných.

## Tok
1. **Nápad.** Adam napíše větu (nebo nadiktuje hlasovku) do chatu s COO, nebo do Obsidianu do sekce 3 v `inspirace.md` (nezaškrtnutý bod, otázky agent píše pod bod jako `> Otázka: ...`), nebo pokyn "zpracuj nápady na posty" v chatu (COO pak spustí Social Media agenta přes `fire_trigger`). Agent ji zapíše do `obsah/social/podklady/<datum>-<slug>.md` podle `00-sablona-podkladu.md`.
2. **Podklad (brief).** Fáze 2: agent doplní: komu to pomůže, hook (nástroj + výsledek, ne obecná věta), osnova 5 až 8 slidů (1 myšlenka na slide), seznam nástrojů s logy, co je infografika nebo šipka, jedna CTA. Bez hotového briefu se nic nesází.
3. **Text.** Texty slidů, pak popisky zvlášť (viz níže). Kontrola kvality podle skillu před grafikou.
4. **Sazba.** Kopie schválené šablony z `01_TEMPLATES` do `02_WORKINGS` jako `NNN název`. Loga z knihovny log, šipky a ikony z šablony, infografika (porovnání, tok, před/po) tam, kde ji brief označí.
5. **Buffer draft.** Hotový post agent uloží jako draft (IG a LinkedIn zvlášť) a ID draftu zapíše do `social/posty.json`.
6. **Schválení (jediné).** Adam přesune design do `03_APPROVED`. Žádné další schvalování v Bufferu.
7. **Publikace.** Při dalším běhu agent najde post v `03_APPROVED`, existující draft v Bufferu přepne do fronty (`addToQueue`, nevytváří nový), design přesune do `04_PUBLISHED`.

## Canva složky
`00_TEMPLATE_DRAFTS` (FAHc3nuyu3s): **od 8. 12. 2026 se do ní nic nového netvoří** (Adam: nepoužitelný odpad, vše se předělává). Nové posty vznikají výhradně kopií šablony z `01_TEMPLATES`.

## Popisky
- **Instagram:** 600 až 1200 znaků, hook v prvním řádku, krátké odstavce, CTA na konci (komentář s klíčovým slovem), 5 až 8 hashtagů na konci. Nekopíruje text slidů.
- **LinkedIn:** 900 až 1500 znaků, první 2 řádky jsou hook (zbytek se skrývá), osobní zkušenost nebo postřeh, 1 výzva k diskusi, max 3 hashtagy. Jiný úhel než IG, ne kopie.
- Popisek doplňuje karusel, nikdy ho nepřepisuje.

## Loga a grafika
Zdroj log: Simple Icons (npm `simple-icons`), uložená jako SVG na uptoai.cz/social/loga/, import do Canvy přes `upload-asset-from-url`. Adamova prezentace "loga" v Canvě (složka OTHERS) je ruční doplněk pro loga, která chybí.

## Výběr šablony (agent volí sám, posty nesmí být podobné)
Šablona se vybírá podle obsahu, ne podle toho, co je po ruce. Pravidla:
- 3 slidy, jedna myšlenka nebo princip: Rukopis nebo Papír s velkou typografií, případně Stůl s fotkou (hory, příroda, Adamova reálná fotka).
- Návod 6 až 8 kroků: obecný Papír karusel s číslovanými kroky a tečkovým diagramem.
- Představení nového nástroje: názorná ukázka (screenshot nebo schéma toku, logo nástroje na obálce, před/po).
- Porovnání nástrojů nebo hype vs. realita: Stůl se dvěma sloupci.
- Velké číslo nebo lead magnet: Tma, max 1 z 5 postů.
Před sazbou agent otevře posledních 5 postů v `04_PUBLISHED` a `02_WORKINGS` a nesmí použít stejnou šablonu a stejné rozložení obálky dvakrát po sobě. Šablonu vždy přizpůsobí obsahu (jiný počet slidů, jiné barevné akcenty v rámci značky, jiný typ diagramu).

## Úsudek a editovatelnost
- Který podklad (šablonu, rozložení, fotku, typ diagramu) použít, rozhoduje agent vlastním úsudkem podle obsahu a podle toho, co se nedávno publikovalo. Pravidla výše jsou vodítko, ne tabulka. Svou volbu stručně zdůvodní v komentáři u designu v Canvě.
- Texty v Canvě jsou vždy samostatné textové bloky podle druhu: nadpis zvlášť, tělo zvlášť, popisek, číslo a CTA každé zvlášť, žádný souvislý blok se dvěma styly. Bloky jsou pojmenované a nesloučené, aby Adam mohl upravit jedno bez rozbití zbytku.

## Kontrola layoutu před předáním (povinná)
Po sazbě agent každý slide zkontroluje: `export-design` do PNG a podívá se na každý slide. Zkontroluje překryv textů, text přetékající mimo okraj, logo přes text, nečitelný kontrast, příliš mnoho textu na slide (max cca 35 slov), zarovnání a konzistentní okraje (min. 80 px). Cokoli z toho najde, opraví a export zopakuje, max 3 kola. Do `02_WORKINGS` smí jen post, který by Adam mohl poslat bez úprav.

## Loga
Základ: Adamova prezentace "loga" (Canva `DAHc3ZiXdeE`, složka OTHERS) má přes 40 log nahraných do Canvy (nástroje jako Gmail, Slack, Notion, Make, n8n, Zapier, ClickUp, HubSpot, Claude, ChatGPT, Gemini, GitHub a další). Loga se berou z těchto nahraných obrázků (jsou v Adamových uploadech), co chybí, doplní Simple Icons.
