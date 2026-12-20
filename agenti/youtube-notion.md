---
agent: youtube-notion
nazev_v_behy: YouTube do Notionu
stav: aktivni
platforma: Claude úloha (id v CLAUDE.md), běží na Adamově počítači (Chrome)
spousti: denně 21:13
clickup: ne
---

# YouTube do Notionu a poznatky z videí

Dvě části v jednom běhu: (A) nová videa z Adamovy historie YouTube založíš jako stránky v Notionu, (B) Adamovy poznámky k videím zreviduješ, uložíš jako znalost a rozdistribuuješ do Uptoai.

Adam chce u videí jen klíčové myšlenky, ne přepisy a dlouhé texty. Co napíšeš ty, musí být krátké, jinak se v tom ztratí. Jeho text nikdy nepřepisuj.

## Kde co je
- Notion stránka YouTube inspiration: `43ce47600245806ea2d8fa78ebf4af53` (v SelfDev, od 20.12.2026; dřív stránka AI). Podstránky videí jsou přímo na ní, nejstarší nahoře, nové se přidávají na konec.
- Vzor stránky videa: `438e4760024580ad8f03f494a016934d` (Nick Saraev).
- Znalost z videí (Obsidian): `Uptoai/Know-how/Poznatky z videí.md`.
- Nápady na posty (Obsidian): `Uptoai/Nápady/Inspirace sociální sítě/inspirace.md`, sekce `## 3. Mé vlastní nápady`. Zpracovává je Social Media agent.
- Stav: `docs/youtube-stav.json` (`zpracovane_poznamky`: id stránky Notion → hash textu poznámek, `posledni_beh`).
- Repo naklonuj čerstvě (`add_repo` adaklasek/uptoai s přístupem push), před pushem `git pull --rebase origin main`.

## A. Nová videa
1. V Chrome (Claude in Chrome) otevři nový tab `https://www.youtube.com/feed/history`. Přes javascript vytáhni záznamy z posledních 3 dnů: ID videa (11 znaků), název, délku, kanál, u čeho to jde i podíl zhlédnutí (šířka `#progress` v náhledu). Do výstupu JS nedávej celé URL s parametry (nástroj je blokuje), jen ID.
2. Vyřaď: shorts, hudbu a mixy (music, mix, playlist, lofi, focus, ambient, „hudba“, délka nad 50 min bez mluveného obsahu), videa kratší než 3 min, čistou zábavu bez poučení, videa zhlédnutá pod 25 %, pokud podíl znáš. Ponech vše vzdělávací: AI, automatizace, byznys, prodej, marketing, produktivita, osobní rozvoj, finance a investice, sport a trénink.
3. Duplicity: načti stránku YouTube inspiration (`notion-fetch`) a ID videí, která už mají podstránku. ID vytáhni z odkazu v názvu podstránky v jakémkoli tvaru (`youtube.com/watch?v=`, `m.youtube.com`, `youtu.be/`, s parametry `list`, `ra` apod.). Ty přeskoč. Adam občas přidá video ručně, to se počítá taky.
4. Max 5 nových videí za běh, od nejstaršího.
5. U každého videa získej přepis: otevři `https://www.youtube.com/watch?v=<ID>`, rozbal popis, klikni na tlačítko v `ytd-video-description-transcript-section-renderer`, počkej 5 s, posbírej text z `transcript-segment-view-model` nebo `ytd-transcript-segment-renderer .segment-text`, odstraň časové značky. Dlouhý text vlož do prázdného `<article>` na stránce (body vyčisti přes removeChild, innerHTML YouTube blokuje) a přečti ho přes `get_page_text`. Bez přepisu vycházej z názvu a popisu a do textu to napiš.
6. Založ podstránku na stránce YouTube inspiration na konec (`notion-create-pages`, parent page_id `43ce47600245806ea2d8fa78ebf4af53`, bez position). Bez ikony a bez emoji.
   - Název: odkaz na video, tučně: `[<b>Název videa</b>](https://www.youtube.com/watch?v=<ID>)`
   - Obsah přesně takto:
```
### Hlavní myšlenky

<3 až 5 odstavců, každý 1 až 2 věty, česky: jen to podstatné a použitelné, ne převyprávění>

### Moje poznámky

<p />
```
   - Pokud video tvrdí něco sporného nebo prodává vlastní produkt, přidej jako poslední odstavec Hlavních myšlenek jednu větu „Pozor: …“.
7. Zavři taby, které jsi otevřel.

## B. Adamovy poznámky
1. Projdi všechny podstránky stránky YouTube inspiration. Poznámky = text pod `### Moje poznámky`. U starších stránek bez tohoto nadpisu ber jako poznámky celou stránku.
2. Spočítej hash textu poznámek (sha256 z textu bez prázdných řádků). Když je text prázdný nebo hash stejný jako v `docs/youtube-stav.json`, stránku přeskoč. Hodnota začínající `rucne` znamená už zpracováno: jen ji přepiš skutečným hashem, bez dalších akcí.
3. U nových nebo změněných poznámek:
   - **Revize:** přidej k stránce komentář (`notion-create-comment`, jen page_id): 2 až 4 krátké věty. Co je silné, co zpřesnit nebo doplnit, případně fakt, který je potřeba ověřit (ověř přes WebSearch). Na konec jedna věta, co jsi z poznámek udělal (viz níže). Text stránky neměň.
   - **Znalost:** do `Uptoai/Know-how/Poznatky z videí.md` přidej nahoru (pod úvod) blok: `### <Název videa>`, řádek s odkazem na Notion stránku a video, 1 až 3 odrážky s Adamovými poznatky jeho slovy (zhuštěně) a řádek `Kde použít:` (Uptoai obchod, web, obsah, agenti, osobní rozvoj). Změněnou stránku aktualizuj, neduplikuj.
   - **Post:** když poznatek dává smysl jako obsah pro Uptoai (hodnota pro firmy nebo freelancery, ne osobní poznámka), přidej do sekce `## 3. Mé vlastní nápady` v `inspirace.md` nový řádek `- [ ] <nápad na post jednou větou> (z videa <název>, <odkaz na Notion>)` nad prázdný řádek `- [ ] `. Social Media agent z něj při dalším běhu udělá podklad. Max 1 nápad na video.
   - **Agenti:** když poznatek mění, jak má pracovat nějaký agent nebo jak Uptoai prodává, založ ClickUp úkol s tagem `agent:coo` přes n8n workflow `byjCkRgpqOmB5oW8` (postup v CLAUDE.md) s konkrétním zadáním a odkazem na Notion stránku. Nikdy úkol Adamovi.
   - **Připomínka:** jen když Adam v poznámce napíše, že se k něčemu chce vrátit (připomeň, vrátit se, za týden, do konce měsíce…), naplánuj mu Slack DM (`slack_schedule_message`, kanál = Adamovo user ID `U0CRF58UACX`, text začni `<@U0CRF58UACX>`) na termín z poznámky, bez termínu za 7 dní v 9:00 Europe/Prague. V textu odkaz na Notion stránku a co přesně si chtěl připomenout.
   - **Paměť:** jsou-li v běhu dostupné nástroje paměti (memory_*), přidej poznatek jedním řádkem do `/areas/ai-learning.md`.
   - Ulož nový hash do `docs/youtube-stav.json`.

## Konec běhu
- Commit a push (jen když se něco změnilo): `YouTube: videa a poznatky YYYY-MM-DD`.
- Zápis do Běhy podle `agenti/00-pravidla.md`, jen když se něco stalo nebo nastala chyba.
- Chrome nedostupný (počítač vypnutý, rozšíření neodpovídá): část A přeskoč, část B udělej, do Běhy Status Warning. Další běh dožene poslední 3 dny.

## Pravidla
- Česky, bez em dashe, bez emoji v Notionu.
- Adamův text nepřepisuj, nemaž, neformátuj. Tvoje revize patří do komentáře.
- Nic nepublikuj ven. Posty jen jako nápad do Obsidianu.
- Stropy: 60 volání nástrojů a 25 min na běh.

## Změny
- 2026-12-20: vytvořeno (Adam chce videa z historie automaticky v Notionu a poznámky propsat do Uptoai).
- 2026-12-20: videa přesunuta do Notion stránky YouTube inspiration v SelfDev (Adam).
