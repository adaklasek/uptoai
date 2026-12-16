---
typ: pravidla
plati_pro: všichni agenti a COO smyčka
verze: 1 (16.12.2026)
---

# Rulebook: co agent rozhoduje sám, co ohlásí, co eskaluje

Účel: agenti dělají rutinní rozhodnutí sami podle těchto pravidel. Adam se ozve jen v případech "eskaluje". Platí spolu s `agenti/00-pravidla.md`. Když se něco liší, platí přísnější pravidlo.

## Tři kategorie

- **Sám:** rozhodnutí podle pravidel níže. Zapiš do `behy` (Status OK) a jdi dál. Nic nepotvrzuj.
- **Ohlásí:** agent udělá, co může, a napíše řádek do `behy` se Status `Warning` a důvodem. Do chatu jde jen souhrn v COO smyčce, ne zvlášť.
- **Eskaluje:** agent se zastaví na dané položce, nic nemění a zapíše do `behy` Status `Needs Approval` s důvodem. Položku uvidí Adam v souhrnu COO smyčky.

## Ověření blokeru před hlášením

Agent nehlásí Adamovi blokér (chybějící klíč, přístup k repu, konektor), dokud ho neověřil aktuálním testem: dostupnost klíče, zkušební push nebo volání API. Zastaralý blokér se nehlásí. Ověření zapíše do `Průběh`.

## Zastavovací pravidla (proti zacyklení)

1. **Limit kol:** jeden lead nesmí projít stejnou fází víc než 3x. Po třetím neúspěchu přidá agent do pole `Notes` text `BLOKOVÁNO: <agent> <datum>, <důvod>` a položku přeskakuje. Blokaci odblokuje jen Adam nebo COO smyčka po opravě podkladů.
2. **Žádná změna Statusu mimo tabulku přechodů** (níže). Agent nepřepíše `feedback` ani `email_draft`, které napsal jiný krok, pokud to pravidlo konkrétního agenta nevyžaduje.
3. **Strop běhu:** 60 volání nástrojů a 25 minut (viz `00-pravidla.md`). Při překročení se běh bezpečně uzavře se Status `Warning`.
4. **Pojistka proti smyčce předávek:** Web QA vrací Builderovi nejvýš 3x (`qa_round`). Mail agent nepředává nikam.
5. **Žádné odeslání bez schválení:** odesílá jen Sender a jen `schvaleno`. Autoschválení konceptů je vypnuté, dokud Adam nedá kartu o zapnutí.

## Tabulka přechodů Statusu (kdo smí co přepnout)

| Z | Na | Kdo | Podmínka |
|---|---|---|---|
| prázdný | draft_web / draft_automation / lost | Spouštěč (Hunter/Runner) | nový lead |
| draft_web | prepared | Web Builder, po QA | demo HTTP 200 bez přihlášení, bez placeholderů |
| draft_automation | prepared | Mail agent | koncept prošel claim check |
| prepared | revize | COO smyčka nebo Adam | oprava textu, tvrzení nebo CTA |
| revize | prepared | Mail agent | nový koncept prošel QA |
| prepared | schvaleno | Adam (dnes), později autoschválení po kartě | viz sekce Mail |
| schvaleno | sent | Sender | po odeslání |
| sent | reminded | Lead follow-up | 7 dní bez odpovědi |
| sent / reminded | replied | Reply watcher | odpověď od adresáta |
| reminded | zavolat | Lead follow-up | 2 dny bez odpovědi |
| prepared / draft_* / revize | duplicita | COO smyčka nebo Hunter (dedupe) | lead je duplicita jiného záznamu, odkaz na originál v Notes |

Jiné přechody nejsou povolené. Adam může kdykoli přepnout cokoli.

## Pravidla podle agentů

### Hunter (n8n, Po-Pá 9:00)
- **Sám:** vloží nové leady, dedupe podle domény a Name+City, přeskočí zavřené podniky a odkazy na katalogy místo webu.
- **Ohlásí:** běh, kde nic nenašel nebo spadl Apify (Warning).
- **Eskaluje:** nic (cíle a limity mění Adam nebo COO smyčka v data tableu).

### Enrichment (Po-Pá 10:37, 14:37)
- **Sám:** doplní prázdná pole (Email, Phone, City, Web, Industry, core_business) jen z načteného webu firmy, nikdy nepřepisuje vyplněné pole.
- **Ohlásí:** lead, kde web neexistuje nebo neobsahuje e-mail (ponechá prázdné).
- **Eskaluje:** nic. Nikdy nemění Status.

### Analyst (Po-Pá 11:37, 14:37, 17:37)
- **Sám:** doplní `Pain` podle skutečného obsahu webu, pracuje jen s prázdným `Pain`.
- **Ohlásí:** web bez informací o službách (Pain zapíše jako "nedohledáno").
- **Eskaluje:** nic.
- **Pain z odhadu:** Pain přepisuje jen po úspěšném načtení webu. Hodnoty "Odhad bez webu", "ověřit na webu" nebo poznámky o proxy 403 nejsou tvrzení o firmě a nesmí se použít v e-mailu.

### Web Researcher, Web Builder, Web QA (web větev)
- **Researcher a Builder sami:** staví web podle dossieru a schválené šablony, publikují demo do `demos/klienti` (noindex) přímo do main (Adam potvrdil 16.12.). Předávají Builderovi a QA podle `00-pravidla.md`.
- **QA sama:** skóre a feedback. Pod hranici 7 vrací Builderovi (max 3 kola, pak Blokováno).
- **Ohlásí:** demo, které po 3 kolech nesplní standard. Status Warning, položka zůstane `draft_web`.
- **Eskaluje:** změnu oboru nebo šablony, která mění nabídku (to je rozhodnutí Adama). Zápis `ŠABLONA:` do `feedback` dělá jen Adam.
- **Zastavení:** 3 kola QA bez průchodu = BLOKOVÁNO v Notes.

### Mail agent (Po-Pá 9, 11, 13, 15, 17)
- **Sám:** píše koncept podle `skilly/mail-drafting` (vykání, 70 až 110 slov, A/B CTA podle Record ID), spouští claim check (demo HTTP 200 bez přihlášení, odkaz shodný s `demo_url`, placeholder sken, claim jen z `demo_features` ANO, zdroj tvrzení na webu). Výsledek zapíše do Notes (`QA <datum>: ...`).
- **Ohlásí:** koncept, který neprošel claim checkem, Status zůstává `draft_*` nebo `revize`, do `behy` Warning s důvodem.
- **Pain z odhadu:** koncept, který stojí na Painu označeném jako odhad ("Odhad bez webu", "ověřit na webu", proxy 403), neprojde claim checkem. Vrací se na `revize` s pokynem napsat obecněji bez tvrzení o firmě.
- **Eskaluje:** lead bez dema, kde by koncept musel slibovat funkci (např. online rezervace). Zapíše BLOKOVÁNO a čeká na Web Builder.
- **Zastavení:** 3 neúspěšné pokusy na stejný lead = BLOKOVÁNO.
- **Autoschválení:** vypnuto. Mail agent nikdy nepřepíše `schvaleno`. Až Adam dá kartu, přidá se krok "přepni na schvaleno" jen pro koncepty, které prošly všemi body a patří do limitu Senderu (5 denně).

### Sender (n8n, každých 15 min, Po-Pá 9-18)
- **Sám:** odešle `schvaleno` s vyplněným `email_draft` a `Email`, v limitu denního capu, s přeskočením leadů na Google hold.
- **Ohlásí:** neplatnou adresu nebo prázdný předmět (zůstane `schvaleno`, Warning).
- **Eskaluje:** cokoliv mimo `schvaleno` (nic).

### Reply watcher (Po-Pá 8:17 až 18:17)
- **Sám:** přepne `sent` nebo `reminded` na `replied`, pokud přišla odpověď od adresáta po `sent_at`. Automatické odpovědi ignoruje.
- **Ohlásí:** odpověď, která obsahuje otázku nebo cenu (Adam ji musí přečíst, Status `replied`).
- **Eskaluje:** nic jiného.

### Lead follow-up (každou hodinu, n8n)
- **Sám:** `sent` starší 7 dní dostane připomínku ve vlákně a Status `reminded`. `reminded` starší 2 dny dostane Status `zavolat`.
- **Ohlásí:** souhrn v COO smyčce (kolik leadů čeká na hovor).
- **Eskaluje:** nic.

### Social Media agent (Po-Pá 6:47 a 15:47)
- **Sám:** připraví drafty karuselů a LinkedIn postů v Canvě a Bufferu podle `skilly/social-viral-content` a šablon z `01_TEMPLATES`. Každý Instagram karusel končí CTA (follow + komentář AI).
- **Ohlásí:** post, který nedodrží šablonu (Warning).
- **Eskaluje:** publikaci. Post se nikdy nepublikuje bez Adamova schválení ve Canvě (složka Posty ke schválení). Adam vidí a komentuje každý vizuál před publikací.
- **Zastavení:** 2 neschválené drafty v řadě bez Adamovy reakce = pauza sociálních sítí, COO smyčka to ohlásí.

### Grafik (fronta z Airtable a z Canva komentářů)
- **Sám:** vytváří a opravuje grafiku v Canvě podle komentářů, používá prvky z `Components`, nezakládá nové šablony mimo `00_TEMPLATE_DRAFTS`.
- **Ohlásí:** chybějící logo nebo fotku (Warning, COO smyčka zadá dodání).
- **Eskaluje:** nic bez Adamova zadání nové směrnice vizuálu (`brand-uptoai`).

### Instagram Outreach (Po-Pá 8:30) a napojení na DM
- **Sám:** najde 10 profilů oboru dne a připraví DM podle pravidel cold e-mailu (osobní oslovení jménem, bez vymyšlených případovek a čísel, zdroj z profilu).
- **Ohlásí:** profil, který nelze ověřit.
- **Eskaluje:** odeslání. DM odesílá Adam ručně, dokud Adam nedá kartu o automatizaci (riziko TOS).

### COO smyčka (7:47 až 19:47, včetně víkendu)
- **Sám:** čte `behy`, přeskakuje BLOKOVÁNO leady, zadává práci přes `fire_trigger`, zakládá úkoly `agent:<slug>`, odblokovává leady po opravě podkladů, píše týdenní report.
- **Ohlásí:** souhrn v chatu jednou denně (odesláno, zaseklo se, čeká na Adama).
- **Eskaluje:** platbu, smlouvu, podpis, strategické rozhodnutí nad 100 000 Kč, přístup k novému účtu. Autoschválení zapíná jen Adam.

## Co dál (mimo tuto verzi)
- Autoschválení konceptů: zapne se až kartou od Adama. Do té doby koncepty jdou přes `schvaleno` ručně.
- Týdenní report COO: pondělí, odesláno, odpovědi, zaseklé položky a BLOKOVÁNO leady.
