# Uptoai: řídicí centrum

Tohle je jediný vstupní bod vaultu. Odsud se proklikáš na všechno ostatní.

## Quick guide (5 minut)

**Jak to funguje:** každý agent je jeden soubor ve složce `agenti/`. Při každém běhu si ho stáhne z GitHubu a dělá přesně to, co v něm stojí. Návody, které agenti sdílí (styl e-mailu, standardy webů), jsou ve `skilly/`. Ty měníš text, agenti mění chování.

**Jak opravit agenta:**
1. Uvidíš špatný výstup (e-mail, web, data v Airtable).
2. Otevři jeho soubor v [[00-tym-agentu|Týmu agentů]] nebo jeho návod v [[00-skilly|Skillech]].
3. Oprav pravidlo, ne výstup. Konkrétně a ideálně s příkladem: „V e-mailu vždy 10 minut hovoru, nikdy 15.“
4. Dole do sekce **Změny** napiš datum, co a proč.
5. Do 5 minut se to samo odešle na GitHub a agent to použije při dalším běhu.

Nechce se ti psát? Napiš mi do chatu „uprav agenta X, aby…“ a udělám to sám.

**Synchronizace:** tvoje úpravy odcházejí každých 5 minut, změny od agentů se stahují 1x za hodinu a při spuštění Obsidianu.

**Nikdy:** hesla, tokeny a API klíče do souborů. Hlavičku agenta (mezi `---`) měň opatrně, `stav: vypnuto` ho zastaví.

## Mapa vaultu

| Kde              | Co tam je                                                                | Kdo to mění          |
| ---------------- | ------------------------------------------------------------------------ | -------------------- |
| `App2AI/`        | tvoje složka: Dashboard, Web Feedback, Nápady, Systém (viz [[00 App2AI]])  | ty a COO             |
| `CLAUDE.md`      | ústava agentury: pravidla, ID systémů, registr                           | COO, ty jen pravidla |
| `agenti/`        | pracovní listy agentů, index [[00-tym-agentu]], společná [[00-pravidla]] | ty a COO             |
| `agenti/archiv/` | vypnutí agenti, jejichž úloha už neběží                                  | nikdo                |
| `skilly/`        | návody, index [[00-skilly]]                                              | ty a COO             |
| `App2AI/Nápady/Inspirace sociální sítě/inspirace.md` | inspirace na sociální sítě: účty, posty k replikaci, použité (jeden soubor) | ty přesouváš, agent doplňuje popisy |
| `docs/`          | strategie, ceník, briefy                                                 | COO                  |
| `docs/archiv/`   | předávky sezení a staré podklady                                         | nikdo                |
| `social/`        | data Social Media agenta (posty, inspirace, lead magnety)                | agent                |

Web uptoai.cz (blog, demos, reference, en, …) je ve stejném repu, ale v Obsidianu je schovaný. Nepotřebuješ ho tu vidět a nesmí se přesouvat, jinak by spadl web.

**Pojmenování:** soubor agenta = `agenti/<co-dela>.md` malými písmeny s pomlčkami. Skill = `skilly/<nazev>/SKILL.md` (tvar `SKILL.md` vyžaduje Claude, proto se v seznamu všechny jmenují stejně; hledej je přes [[00-skilly]]). Indexy začínají `00-`, aby byly nahoře. Názvy neměň ručně, agenti je hledají podle cesty. Přejmenování řeš přes mě.

## Organizační plán

**Role**
- **Adam (CEO):** odesílá e-maily ze Zoho, volá leadům ve stavu `zavolat`, dívá se jen na hotové weby (`web_stage = ready`), schvaluje platby, smlouvy a strategii nad 100 000 Kč. Do ClickUpu chodit nemusí.
- **COO (Claude):** řídí agenty, opravuje je, staví nové, hlídá pipeline, hlásí jen to, co bez tebe stojí.
- **Agenti:** každý má jeden úkol, vstup, výstup a limit. Hlásí do tabulky Běhy v Airtable.

**Oddělení**

| Oddělení | Cíl | Agenti | Výstup pro tebe |
|---|---|---|---|
| Akvizice | nové leady s daty a Status | Hunter, [[lead-analyst]], [[analyst]], [[enrichment]] | nic, běží samo |
| Web | demo web, který nemusíš opravovat | [[web-researcher]], [[web-builder]], [[web-qa]] | web se skóre 8+ |
| Oslovení | koncept e-mailu v Zoho | [[mail-agent]] | lead v `prepared`, ty odešleš |
| Marketing | dosah a důvěra | [[social-media]], [[instagram-outreach]], [[ester-linkedin]], [[ester-blog]] | drafty k publikaci |
| Web uptoai.cz | web, blog a ukázky práce | [[web-agent]] | články ke schválení v `obsah/blog/` |
| Prodej | podklady pro obchod | [[case-study]] | hotové reference na webu |
| Řízení | úkoly a kontrola | [[coo-clickup]], [[clickup-kontrola]] | nic |

**Jak vidíš práci agentů:** Airtable, tabulka **Běhy**. Každý běh tam zapíše, kdo ho spustil, co krok za krokem dělal (`Průběh`), komu práci předal (`Předáno`) a odkaz na úlohu s celým přepisem (`Úloha`).

**Jak si agenti předávají práci:** hotový krok rovnou spustí dalšího agenta (Researcher → Builder → QA → zpět Builder, max 3 kola). Rozvrh zůstává jako záloha. Seznam předávek je v [[00-pravidla]].

**Tvůj rytmus**
- Denně (10 minut): odeslat koncepty ve stavu `prepared`, zavolat leadům `zavolat`, mrknout na hotové weby, schválit články v `obsah/blog/`.
- Týdně (30 minut): jedna připomínka k agentovi, který tě štval nejvíc. Zapíšeš ji do jeho souboru nebo mi ji řekneš.

## Plán zavedení

| Krok | Stav | Kdo |
|---|---|---|
| Vault uklizený: web schovaný, indexy, archiv | hotovo 30. 11. | COO |
| Vypnout úlohu Brand & Design (sloučená do Web Researchera), pak soubor do archivu | čeká na tebe, viz chat | Adam |
| Spojit Analyst a Enrichment do Lead Analysta, staré vypnout | čeká | COO |
| Sloučit dva ClickUp agenty do jednoho a dát mu přístup do ClickUpu | čeká | COO |
| Web větev: rutiny Researcher a QA, pilot na beauty klientovi | čeká | COO |
| Hunter: naplnit cíle, aby zase hledal; nový B2B Hunter pro firmy 10 až 100 lidí | čeká | COO |
| Ester e-mail: napojit schránku, jinak vypnout | čeká | COO |
