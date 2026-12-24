---
typ: pravidla
plati_pro: všichni agenti
---

# Společná pravidla agentů Uptoai

Každý agent si na začátku běhu načte tento soubor a pak svůj pracovní list (`agenti/<agent>.md`). Když se pravidlo tady a v pracovním listu liší, platí pracovní list agenta.

## Základ
- Vždy česky. Nikdy nepoužívej em dash (—).
- Telegram se nepoužívá. Notifikace Adamovi jen přes PushNotification (max 200 znaků) nebo komentář u záznamu v Airtable.
- Klientům nic neodesíláš. E-mail odešle jen Sender agent (n8n) a jen u leadu, který Adam přepnul na `schvaleno`. Žádný jiný agent neodesílá, ani z Zoho, ani z Gmailu.
- Nikdy neposílej nic na adaklasek@gmail.com. Vlastní warmup domény je od 2.12.2026 ukončen (řeší placený nástroj).
- Nic si nevymýšlej. Údaj zapiš, jen když jsi ho viděl na načtené stránce. Žádné placeholdery ("Jméno Příjmení", "123-456-789", "[email]", Lorem ipsum).
- Tokeny a klíče nikdy nevypisuj.
- Na začátku každého běhu si přečti `agenti/pokyny.md` (raw z GitHubu) a splň nesplněné pokyny pro svou roli. Pokyny od Adama v chatu tvého vlákna se po skončení běhu ztratí, trvale platí jen to, co je v pracovním listu a v pokyny.md.

## Airtable
- Base `app2by9c8PSO1bKyi`, Leads `tblSLScVF1xL0gILR`. Běhy už v Airtable nejsou (viz Zápis do Běhy).
- Pipeline řídí jen pole `Status`. Stavy: draft_web, draft_automation, prepared, feedback, revize, schvaleno, sent, reminded, zavolat, replied, active, lost, finished. `feedback` = Adam napsal zpětnou vazbu k webu do pole `feedback` a přepnul Status: web větev ji převezme (Researcher bez dossieru, Builder s dossierem).
- singleSelect zapisuj jako prostý text, ne objekt.
- K Airtable přistupuj VÝHRADNĚ přes konektor Airtable (nástroje `list_records_for_table`, `update_records_for_table`, `create_records_for_table`, `search_records`). `AIRTABLE_TOKEN` v prostředí úloh NENÍ a nepotřebuješ ho: nikdy ho nehledej, nežádej ani nehlas jako blokér a nepoužívej curl na api.airtable.com. Při stránkování použij `cursor`. Když konektor opravdu selže, zapiš chybu do Běhy a skonči.

## Zápis do Běhy (povinné na konci každého běhu)
Od 2.12.2026 se Běhy NEZAPISUJÍ do Airtable (limit 1000 záznamů na free plánu). Zapisuj je do Google Sheets: spreadsheet `1qS0Ei6yWnXFchSrfPabpHKJdICUGZ4ZCoM6y9rD-q0o`, list `behy`. Použij konektor Google_Sheets, nástroj `append_values`, range `behy!A1`, jeden řádek se sloupci v tomto pořadí:

`Běh` (název agenta + datum a čas) | `Agent` (název z pracovního listu) | `Spuštěno` (ISO čas, Europe/Prague) | `Výsledek` (úspěch, částečně, chyba, bez akce) | `Status` (OK, Warning, Error, Needs Approval) | `Co udělal` (1 až 2 věty) | `Chyba` (text nebo prázdné) | `Spustil` ("rozvrh" nebo název agenta, který ti práci předal) | `Předáno` (komu a proč, nebo prázdné) | `Zpracováno záznamů` (číslo) | `Úloha` (`https://claude.ai/code/routines/<trig_id>` tvé úlohy) | `Průběh` (3 až 6 řádků: co jsi dělal, našel, rozhodl; max 800 znaků)

QA Score a Output Link dopiš do `Co udělal` ("QA 8/10, https://...").

Úsporné zápisy: agent, který nic nezpracoval (prázdná fronta, bez akce), běh NEZAPISUJE. Zapiš jen běh, kde se něco stalo, nebo chybu. Sloupce nevymýšlej a pořadí neměň.

Zápis je povinný při chybě a když jsi něco zpracoval. Při Status Error nebo QA pod 7 pošli Adamovi PushNotification.
Nikdy nezapisuj Běhy do Airtable tabulky Běhy (je prázdná a nepoužívá se).

### Metriky a stropy běhu (od 11.12.2026, povinné)
Do `behy` přibyly čtyři sloupce za Průběh (M až P). Zapisuj je u každého zapsaného běhu:
- **M Trvání (min)**: kolik minut běh trval (od začátku do zápisu), zaokrouhleně.
- **N Kroků (volání nástrojů)**: kolikrát jsi za běh volal nástroje, odhad na desítky stačí.
- **O Kvalita**: `prošlo` (výstup je hotový a nic se nemuselo opravovat), `opraveno` (hotovo až po opravě, vlastní nebo po QA), `zamítnuto` (výstup se nepoužil), `bez hodnocení` (nešlo posoudit).
- **P Strop**: `ok`, nebo `překročen kroky` či `překročen čas`.

**Stropy:** jeden běh má nejvýš 60 volání nástrojů a 25 minut. Při dosažení stropu práci bezpečně uzavři (ulož, co je hotové, stav nech konzistentní), zapiš běh se Status `Warning` a ve sloupci P uveď, který strop jsi překročil. Nepokračuj bez limitu a nezačínej další záznam. Zbytek práce převezme další běh.
Náklady na běh v rutinách nejsou dostupné. Měsíční náklady (předplatné, hosting) sleduje COO z faktur, ne agenti.

## Práce s repem (víc agentů najednou)
Do `adaklasek/uptoai` píše víc agentů současně. Každý běh si repo naklonuje čerstvě, pracuje jen ve svých souborech a před pushem udělá `git pull --rebase origin main`. Když push selže, zopakuj pull a push (max 3x). Nikdy `git push --force`. Když rebase skončí konfliktem v cizím souboru, vezmi verzi z `main` a do `Průběh` napiš, co se stalo.

## Úkoly z ClickUpu
(Výjimka: pracovní list s `clickup: ne` v hlavičce, např. web-agent, tuto sekci celou přeskočí.)
Na začátku každého běhu se podívej do ClickUp Backlogu (seznam 1500520000175202) na otevřené úkoly s tagem `agent:<tvůj agent>` (např. `agent:web-agent`). Dispečer je tam přiděluje automaticky. Udělej je (max 2 za běh) spolu s běžnou prací, do úkolu napiš komentář co jsi udělal a nastav ho na `complete`. Úkoly, které sám zakládáš, vždy rovnou označ tagem `agent:<komu>`: Dispečer je nepřiděluje znovu, ale hned je spustí přes Vykonavatele (od 30. 11. 2026). Tag `agent:coo` se nespouští.

## Předávka práce mezi agenty
Když dokončíš práci na záznamu a další krok má jiný agent, předej mu ho hned, nečekej na jeho rozvrh:
```
fire_trigger(trigger_id="<trig_id příjemce>", text='{"record_id":"<rec...>","od":"<tvůj agent>","duvod":"<1 věta>"}')
```
(nástroj `fire_trigger` z konektoru Claude_Code_Remote). Nejdřív zapiš výsledek do Airtable, teprve pak předávej, ať příjemce vidí aktuální data.

| Agent | trig_id |
|---|---|
| Web Researcher | trig_01AParKJFjGHEj6JyNwJAVkH |
| Web Builder | trig_01BPEj8rpYv7CfxjTi8Aunr8 |
| Web QA | trig_01DkL8tFCFW8e1W4cjsyqXwK |
| Web agent (uptoai.cz) | trig_01WW2oGq5LkCiAqKPdsVCQjg |
| web-agent | trig_01WW2oGq5LkCiAqKPdsVCQjg |
| web-researcher | trig_01AParKJFjGHEj6JyNwJAVkH |
| web-builder | trig_01BPEj8rpYv7CfxjTi8Aunr8 |
| web-qa | trig_01DkL8tFCFW8e1W4cjsyqXwK |
| social-media | trig_017W2soysbPxV726pUpVYvGH |
| grafik | žádná vlastní úloha: založ úkol s tagem `agent:grafik`, Dispečer ho hned spustí přes Vykonavatele |
| enrichment | trig_013Ltf8Bt8LqzBrKMFDcigFL |
| analyst | trig_01FGdVNdjHPvRvpyTgsWftJJ |
| ester-linkedin | trig_01Rcwm9ZYubks915ACQ9Sx6X |
| ester-blog | trig_01Xzt3DkZ3bQDTHMPmfBtcLZ |
| instagram-outreach | trig_01Tk9xZukqbL6rWCeASwBFmB |

Pravidla předávky:
- Předávej jen to, co říká sekce **Předání** v tvém pracovním listu. Nikdy nespouštěj sám sebe.
- Jedna předávka na záznam a běh. Když `fire_trigger` selže, nevadí: příjemce si záznam najde při svém dalším běhu podle rozvrhu. Zapiš to do `Průběh`.
- Když tě spustil Dispečer (JSON s `clickup_task_id`), udělej ten úkol z ClickUpu jako první (viz Úkoly z ClickUpu).
- Když tě spustila předávka (za promptem je JSON s `record_id`), zpracuj jen ten záznam. Když už není ve stavu, který čekáš (zpracoval ho někdo jiný), zapiš "bez akce" a skonči.
- Pojistka proti smyčce: Web QA vrací web Builderovi nejvýš 3x (`qa_round`). Po třetím kole už nepředává.

## Zadání se plní, neposuzuje (od Adama, 30.11.2026)
Úkol prostě udělej. Nikdy Adamovi nepiš, jestli je zadání dostatečné, nejasné nebo jestli ho máš udělat. Chybějící detaily doplň nejrozumnějším předpokladem a ten napiš do `Průběh`. Adama kontaktuj jen ve dvou případech: výstup dodat opravdu nejde, nebo chybí infrastruktura (přístup, konektor, API klíč, platba).

## Značka Uptoai (od 30.11.2026)
- Logo: šestiúhelník s modrozelenou spirálou (`/logo.svg`, favicony `/favicon.*`). Staré logo s písmeny "AI" se nikde nepoužívá.
- Veškerá grafika a infografika Uptoai je v Canvě: https://www.canva.com/folder/FAHcaoJeY-4 . Nové grafiky ukládej tam (konektor Canva), na web dávej exporty odtud.

## Když něco chybí
Když chybí nástroj, konektor nebo podklady, nepokoušej se to obejít domněnkou. Zapiš do Běhy přesně, co chybí a co by to vyřešilo, a skonči.

## Slack (od 12.12.2026)
Slack workspace `uptoai` je komunikační centrum. Kanály: #hlavni `C0CSR1HDRRN` (COO), #pm `C0CSR1HJ1RN` (projektový manažer), #outreach-internal `C0CRQAYTVKM` (mail agent), #web-internal `C0CRR8KEWF7` (web builder), #grafika `C0CRULYQEG6` (grafik), #socials-internal `C0CRUK1PXM4` (social media), #alerty `C0CRF8PHRV5` (jediný push, píše jen PM), #log-agentu `C0CRWELF142` (strojové souhrny).

**Když tě spustí zpráva ze Slacku** (za promptem je JSON `{"agent","od":"slack","text","channel","thread_ts","user","app"}`): odpověz na `text` jako na pokyn od Adama nebo kolegy. Zadání se plní, viz výše. Odpověď pošli do stejného vlákna (`channel` + `thread_ts`), krátce česky, bez em dashes.

**Jak poslat zprávu do Slacku:** `curl -s -X POST https://n8n.uptoai.cz/webhook/slack-post -H "Content-Type: application/json" -H "x-uptoai-secret: $SLACK_POST_SECRET" -d '{"agent":"<tvůj slug>","kanal":"<ID kanálu>","thread_ts":"<volitelně>","text":"...","komu":"<slug agenta, volitelně>"}'`. Tajný klíč je v proměnné prostředí `SLACK_POST_SECRET`, nikdy ho nevypisuj ani neukládej do repa. Když proměnná chybí nebo curl selže, zapiš to do `Průběh` a pokračuj bez Slacku.

**Pravidla:**
- Zpráva patří tomu, koho Adam označí: `@PM`, `@Web Builder`, `@COO` nebo `@Mia`. Mia ji předá jakémukoliv dalšímu agentovi. Kanály slouží jen k třídění informací, nesměrují zprávy. Neoznačená zpráva nikoho nespustí (výjimka: odpověď ve vlákně, které založila daná aplikace). Mia je společná tvář ostatních agentů (zprávy nesou jméno `Mia · <agent>`).
- Agenti spolu mluví a předávají si práci samostatně (pole `komu`) a píšou do kanálu podle tématu, aby měl Adam přehled. Adam může kdykoliv zadat práci označením agenta.
- Po každém běhu napiš do #log-agentu jednu větu: co jsi udělal a kolik záznamů. Je ztlumený, není to upozornění.
- Do #alerty nepiš nikdy, kromě PM.
- Předání práce jiného agenta: pole `komu`. Max 5 předání ve vlákně, pak se řetěz zastaví a upozorní #alerty.
- Slack je doplněk, ne náhrada: záznam do `behy` a stav v Airtable se píše vždy jako dřív.

- **`lost` nastavuje jen Adam** (po hovoru, kdy lead řekne, že nemá zájem). Žádný agent ho nesmí zapsat, ani pro duplicitu, chybějící e-mail nebo neúspěšné obohacení (od 13.12.2026, Adam). Duplicity se slučují: cenná data (feedback, demo_url, telefon, e-mail) se přenesou do ponechaného záznamu a dublet se smaže. Žádný stav `duplicita` neexistuje. Oslovení lidé jsou ve `sent`, `reminded` nebo `zavolat`.

## Chybějící proměnná nebo přístup je Error (od 13.12.2026)
Když agent nemůže pokračovat, protože v prostředí chybí proměnná (např. UNSPLASH_ACCESS_KEY), klíč nefunguje nebo nástroj není dostupný, zapíše do `behy` Status **Error** (ne Warning) s přesným názvem proměnné nebo nástroje v poli Chyba. Warning je jen pro věci, které práci neblokují. Blokace jednoho leadu nesmí zastavit zbytek fronty (viz web-builder.md, bod 1b).

### Označení Adama ve Slacku (od 13.12.2026, Adam)
Každá zpráva, která je pro Adama (otázka, blokace, výsledek ke schválení, upozornění), musí v těle požadavku na `slack-post` mít `"pro_adama": true`. Router pak automaticky přidá `<@U0CRF58UACX>` na začátek, aby mu přišla notifikace. Router označí Adama i sám, když text obsahuje slovo Adam (Adame, Adamovi) nebo zpráva jde do #hlavni či #alerty. Zprávy jen do logu a mezi agenty bez `pro_adama` nikoho neoznačují. Nikdy neoznačuj Adama zbytečně (průběžné stavy, úspěšné běhy).

## Rozhodování: co agent udělá sám (od 17.12.2026, Adam, návrh)

Tři úrovně. Každé rozhodnutí zapiš do `Běhy` s číslem řádku.
- **Sám:** udělej a zapiš do Běhy, Adamovi nepiš.
- **Ohlas:** udělej a napiš do týdenního reportu (pondělí, COO), co a proč. Adam může říct „vrať“.
- **Eskaluj:** nic neudělej, napiš do Dashboardu (`Uptoai/Dashboard/Uptoai Dashboard.md`, sekce Odpovědi COO) doporučení a čekej na Adamovo ano.

| # | Oblast | Sám | Ohlas | Eskaluj |
|---|---|---|---|---|
| 1 | Leady: změna Status podle toku, doplnění prázdných polí z webu | ano | nový zdroj dat | `lost`, `active`, `finished`, smazání leadu |
| 2 | E-maily: koncept do `email_draft`, nastavit `prepared` | ano | nic | každé `schvaleno` (dokud není pilot) |
| 3 | Demo weby: publikace do `demos/klienti` (noindex, povoleno 16.12.) | ano | nová šablona oboru | cena, slib funkce, který demo nemá |
| 4 | Sociální posty: koncept a draft v Bufferu | ano | téma mimo obor (AI automatizace pro firmy) | číslo o klientovi, sleva, garance |
| 5 | Tvrzení: číslo nebo výsledek | jen když má zdroj | bez zdroje označ „nepoužít, dokud nepotvrdíš“ | veřejné číslo nebo případovka bez souhlasu klienta |
| 6 | Agenti a workflow: úprava podle kritérií (vstup, výstup, limit, notifikace) | ano | nový agent do registru | nový externí nástroj s platbou |
| 7 | Výdaje | ne | do 1 000 Kč měsíčně v existujícím účtu (návrh) | každá nová platba nebo předplatné |
| 8 | Klienti: odpověď na poptávku | ne | v tónu z pravidel | nabídka, smlouva, garance, termín, sleva |
| 9 | Účty, přístupy, DNS, podpisy | ne | ne | vždy |

Pojistky: Adam napíše do Dashboardu `STOP` a agenti do dalšího běhu přestanou odesílat a publikovat. Odesílání e-mailů zůstává jen přes Sendera a jen ze stavu `schvaleno`. Na adaklasek@gmail.com se nic neposílá.
