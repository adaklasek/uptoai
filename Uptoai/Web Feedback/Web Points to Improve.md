---
typ: pozadavky
spustit: ne
---

# Web Points to Improve (uptoai.cz)

**Jak to funguje:** do sekce Todo piš cokoli, kdykoli (`- [ ] co a kde`, screenshot vlož přes Ctrl+V, odkaz na inspiraci s popisem, detaily odsazeně pod bod). Až budeš chtít, přepni `spustit: ne` na `spustit: ano`. Web agent při nejbližším běhu (Po-Pá 9:41 a 15:41) udělá všechno najednou jedním commitem a přepne zpět na `ne`. Nebo mi napiš do chatu "zpracuj web feedback".

# 1. Todo
- [ ] 

# 2. Otázky od agenta
(když něčemu nerozumí, přesune bod sem a připíše `> Otázka: ...`. Odpověz pod to a bod vrať do Todo.)
- [ ] Doplnění k bodu „Weby“
  > Otázka: Odkaz zatím vede na hotové weby na /portfolio/. Myslel jsi tam i ukázkové designy podle oborů? Šablony v demos/ mají nevyplněná místa a demo weby leadů nemají souhlas klienta, proto jsem je nezveřejnil.
- [ ] Doplnění k bodu „garance vrácení peněz“
  > Otázka: Text je na webu podle zadání. Podmínky garance (za jakých okolností a do kdy) na webu nejsou. Pošli je a doplním je do FAQ. V anglické verzi jsem nadpis neměnil.

# 3. Done
- [x] Je potřeba tady mít lištu takovou, která bude průsvitná a bude mít tu horní polovinu trošičku zesvětlenou při prvním zobrazení. Pak samozřejmě, když člověk bude scrollovat, tak se za ní budou rozmazávat ty barvy, které jsou aktuálně na pozadí. Ten matný efekt se mi líbí, ale v podstatě chci, aby to při prvním náhledu, když mám stránku úplně nahoře, vypadalo takhle. Řešení je dát na headline stránku takový světlý béžový pruh za tu lištu, aby to vytvářelo takový efekt, ale jenom do půlky vertikální výšky té lišty. ![[Pasted image 20261204140723.png]] (hotovo 05.12., béžový přechod za horní polovinou lišty, po scrollu matné rozmazání)
- [x] Některé stránky nemají stejný vzhled té lišty a to je potřeba opravit, aby ta lišta byla stejná napříč všemi odkazy a podstránkami Uptoai.  (hotovo 05.12., jedna společná lišta (nav.css, nav.js) na všech stránkách kromě demo webů)
- [x] Tlačítko na změnu jazyka v angličtině dej jako vlajku a dej to úplně doprava, ještě za tlačítko „audit zdarma“.  (hotovo 05.12., jazyk jako vlajka úplně vpravo za tlačítkem)
- [x] Do lišty přidej odkaz „Weby“, kde budou designy jednotlivých webů (hotovo 05.12., odkaz Weby vede na /portfolio/, kde jsou hotové weby)
- [x] Schéma práce agentů nahraď tímto schématem níže. Schéma musí být interaktivní. Ty čáry musí být v barvách Uptoai,  To znamená, že pojedou od toho daného nástroje směrem doprostřed k Uptoai logu a pak z něho budou vycházet. A to logo Uptoai: vždy, když do něho nějaká čára přijede, tak se tam vytvoří efekt kolem něj a logo trošku nadskočí. a logo uprostřed musí být Uptoai. logo použij to co máme na webu. ![[Pasted image 20261204141133.png]] (hotovo 05.12., hero widget nahrazen interaktivním schématem s 10 nástroji a logem Uptoai uprostřed, i v EN verzi)
- [x] Tlačítka „Audit zdarma“ a „Domluvit audit zdarma“ vypadají krásně, ale je problém: když tam ty barvy přecházejí, tak ta barva ke konci nepřejde plynule do zelené, ale jak kdyby se to sekne a podskočí to o odstín. Takže to tlačítko není takové plynulé, ale vždycky to přejede tím efektem a pak to podskočí. Skočí, tak bych to potřeboval navázat, ať to jezdí plynule.  (hotovo 05.12., gradient tlačítek se opakuje beze skoku)
- [x] Konkrétní agenti na konkrétní práci. -> "Vytvoříme vám agenta na míru, který bude skutečně dělat to, co chcete. S garancí vrácení peněz" (hotovo 05.12., nový nadpis sekce Co stavíme)
- [x] Neprodáváme „AI transformaci“. Vezmeme jednu otravnou věc, kterou děláte každý týden, a předáme  agentovi. Pak další. -> Vezmeme jednu otravnou věc, kterou děláte každý den, a naučíme ji dělat Vašeho osobního AI agenta. dej tam na we (hotovo 05.12., nový text pod nadpisem)
