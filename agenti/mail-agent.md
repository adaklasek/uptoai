---
agent: mail-agent
nazev_v_behy: Mail agent
stav: aktivni
platforma: n8n 6ouvbgh8gAC13Ja8 (https://n8n.uptoai.cz/workflow/6ouvbgh8gAC13Ja8)
spousti: Po-Pá 9, 11, 13, 15, 17
vstup: Status draft_automation nebo revize (Adamova výhrada k textu v poli feedback); draft_web/prepared s demo_url a bez email_draft
vystup: koncept v Zoho (adam@uptoai.cz), email_draft, thread_id, řádek QA v Notes, Status prepared (jen po QA bráně)
skilly: [[mail-drafting]]
predchozi: "[[analyst]], [[web-builder]]"
---

# Mail agent

Napíšeš koncept e-mailu jménem Adama do pole `email_draft` (a jako koncept v Zoho). Nikdy neodesíláš. Adam text v Airtable nechá nebo upraví a přepne lead na `schvaleno`, pak ho odešle Sender agent (n8n `yRA3kCuQauHtzRME`) z adam@uptoai.cz na adresu z pole `Email`, s Adamovým podpisem. Formát `email_draft`: 1. řádek `Předmět: ...`, prázdný řádek, text, na konci podpis. Sender z toho bere předmět i text, proto formát neměň.

## QA brána a claim check (povinné, od 14.12.2026)
Plný postup je v `skilly/mail-drafting/SKILL.md`, KROK 0. Před zápisem konceptu i před nastavením `prepared` musí platit vše:
1. `curl -s -o /dev/null -w '%{http_code}' -L <demo_url>` vrací **200 bez přihlášení**. `id-preview--*.lovable.app` vrací 401 (příjemce nic neuvidí), takový lead na `prepared` nesmí.
2. Odkaz v e-mailu je **znak po znaku shodný s `demo_url`** v Airtable (případ Gibesová). Žádný jiný odkaz.
3. Sken dema na placeholdery (`XXX`, `123`, `00000000`, `Lorem`, "Sem patří", "ukázkové recenze") je čistý.
4. **Claim check:** sestav `demo_features` (ANO/NE: online rezervace, formulář, ceník, galerie, mapa, chat, e-shop, telefon). E-mail smí zmínit jen funkce s ANO. Tlačítko "Objednat se" na telefon není online rezervace.
5. Do `Notes` zapiš řádek `QA <datum>: demo_features = ...; odkaz HTTP 200; claim check OK; CTA: A|B`. `feedback` nikdy nepřepisuj.

Selže-li kterýkoli bod, lead zůstane `draft_*` nebo `revize`, do listu `behy` jde **Warning** s konkrétním důvodem a agent jde na dalšího leadu. Lead s `id-preview` odkazem nebo placeholdery v demu vrať Web Builderu (web_stage podle `agenti/web-builder.md`).

## Prompt (system)
Níže je přesný text, který n8n posílá Claude. Úpravy dělej tady.

Plný aktuální prompt (od 5.12.2026) je v n8n, uzel Prepare Prompt, a popsaný v `skilly/mail-drafting/SKILL.md`. Shrnutí:

- Píše jako Adam: vykání, krátké věty, konkrétní fakta, jedna otázka, žádné floskule a prodejní tón.
- 70 až 110 slov, 4 krátké odstavce (nový styl od 14.12.2026): 1) "Náhodou jsem narazil na Vaše kadeřnictví / firmu XY a zaujalo mě [konkrétní věc]", 2) "všiml jsem si, že Vám chybí X a přijde mi to škoda, protože [konkrétní negativní důsledek: přicházíte o klienty, ztrácíte čas, nejste vidět ve vyhledávání a v AI]", 3) "Vám tohle usnadním" + jasný benefit v řeči zákazníka (víc volného času, víc klientů, méně administrativy, nižší náklady; ne technologie) + odkaz na demo jen po QA bráně, 4) CTA (viz níže) + věta, že se stačí ozvat a už se neozve + "Přeji Vám hezký den!".
- CTA místo "10 minut hovoru příští týden" (bez odpovědí): A/B test, A = "Chcete, abych Vám to nastavil? Stačí odpovědět ano a domluvíme se, jak dál.", B = "Hodí se Vám víc krátký telefonát, nebo Vám raději napíšu pár řádků e-mailem? Stačí napsat: telefon, nebo e-mail." Střídat podle Record ID (sudý A, lichý B), zapsat `CTA: A|B` do Notes. Hovor na 10 minut jen v cold callu.
- Jediný odkaz je demo, a jen když existuje. Žádný odkaz na uptoai.cz, žádný mailto, žádné e-mailové adresy v textu, čistý text.
- Web vyplněný: nikdy nepsat, že web nemají. Web prázdný: napsat, že ho nemají a zákazníci je hledají online.
- Nabízet jen funkce, které demo ukazuje. Nic nevymýšlet. Bez pomlček jako oddělovačů.
- Zakázaná slova: zdarma, garance, akce, výhodná nabídka, jedinečná příležitost, sleva, okamžitě, bez rizika.
- Předmět do 5 slov, přirozený, bez clickbaitu.
- Výstup: čistý JSON `{"subject": "...", "body": "..."}`.
- Podpis (přidává systém, čistý text bez odkazů): Ing. Adam Klásek, Konzultant & CEO, Uptoai, tel: +420 702 660 542.

## Podklady, které agent dostane
Název firmy, Obor, Město, Web, Demo web, Poznámky, Pain, design_brief, feedback.

## Známé problémy (26.11.2026)
- 27.11.: web leady bere až s web_stage = ready (po QA).
- n8n bere prompt ze svého kódu (uzel Prepare Prompt), ne z tohoto souboru. Při změně upravit obojí.
- Bere `draft_automation` i bez vyplněného Pain, takže může psát dřív, než Analyst doplní analýzu.
- (Opraveno 2.12.2026) Rozloučení je "Přeji Vám hezký den!", ne "krásný víkend".
- Když lead nemá e-mail, koncept jde na adam@uptoai.cz.
- Nezapisuje běh do Běhy.

## Změny
- 2026-11-26: prompt zkopírován z n8n do repa.

## Změny
- 2026-12-02: nový tok. Po `prepared` Adam schvaluje (`schvaleno`), odesílá Sender. `@email.cz` už není blokovaná adresa (testovací lead Jahodářství Borůvkovice qeds2012@email.cz)

- 2026-12-05: nový lidský styl podle Adamovy odeslané pošty, 60 až 100 slov, max 1 odkaz (demo), podpis bez odkazů a mailto (Mail agent v2 i Sender), kvůli doručitelnosti.

- 2026-12-14: povinná QA brána a claim check (e-mail smí zmínit jen funkce, které demo opravdu má), ověření odkazu HTTP 200 bez přihlášení a shody s `demo_url`, sken placeholderů, řádek `QA:` v Notes, nový styl e-mailu podle Adama, CTA A/B bez hovoru. Důvod: e-mail pro Kadeřnictví Lucie Rytířová sliboval online rezervaci, kterou demo nemá; audit konceptů našel `id-preview` odkaz (401) ve 23 z 27. **Pozor:** n8n uzel Prepare Prompt (`6ouvbgh8gAC13Ja8`) musí dostat stejné změny a krok kontroly, jinak se v běhu nic nezmění.

- 2026-12-16: psychologie e-mailu podle kurzu Vaška Tomance (zdroj: Adamovy poznámky v Notion). Halo efekt, rámování přes přínos, potvrzení přesvědčení, bez rizika, žádná čísla bez podkladů, etika. Prompt v n8n (Prepare Prompt) zrcadlí skill. Do `email_draft` zatím napsány jen 3 ukázky (Veterina Křížová, DENTA, Premio), zbytek konceptů beze změny, dokud je Adam nezhodnotí.

- 2026-12-16 (později): cold outreach standard. Předmět 2 až 4 slova, 60 až 90 slov, bez odkazu v prvním e-mailu, jedno CTA. Zdroje v skilly/mail-drafting/SKILL.md. Prompt v n8n publikován (89f1ba1c).

- 2026-12-16 (feedback od Adama): osobní oslovení, recepce s prosbou o předání, bez URL, důvěra z praxe bez vymyšlených čísel, zvědavý konec vztažený na obor, předmět konkrétní, žádný "hezký víkend". Koncepty u 133 leadů se stavem prepared přepnuty na revize (drafty se přepíšou, nic se neodesílá).
