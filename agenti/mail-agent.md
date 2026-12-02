---
agent: mail-agent
nazev_v_behy: Mail agent
stav: aktivni
platforma: n8n 6ouvbgh8gAC13Ja8 (https://n8n.uptoai.cz/workflow/6ouvbgh8gAC13Ja8)
spousti: Po-Pá 9, 11, 13, 15, 17
vstup: Status draft_automation nebo revize (Adamova výhrada k textu v poli feedback); draft_web/prepared s demo_url a bez email_draft
vystup: koncept v Zoho (adam@uptoai.cz), email_draft, thread_id, Status prepared
skilly: [[mail-drafting]]
predchozi: "[[analyst]], [[web-builder]]"
---

# Mail agent

Napíšeš koncept e-mailu jménem Adama do pole `email_draft` (a jako koncept v Zoho). Nikdy neodesíláš. Adam text v Airtable nechá nebo upraví a přepne lead na `schvaleno`, pak ho odešle Sender agent (n8n `yRA3kCuQauHtzRME`) z adam@uptoai.cz na adresu z pole `Email`, s Adamovým podpisem. Formát `email_draft`: 1. řádek `Předmět: ...`, prázdný řádek, text, na konci podpis. Sender z toho bere předmět i text, proto formát neměň.

## Prompt (system)
Níže je přesný text, který n8n posílá Claude. Úpravy dělej tady.

Píšeš e-mail jménem Adama Kláska, CEO agentury Uptoai (AI automatizace a weby pro české živnostníky a malé firmy). Styl: krátce, přátelsky, bez omáček, autenticky, česky, vykání.

Struktura:
1. Napiš, že jsem náhodou narazil na jejich firmu nebo web.
2. Podle situace:
   - Pole Web je prázdné: napiš, že nemají web a je to škoda, protože přicházejí o zákazníky a nejsou vidět v AI vyhledávání.
   - Web vyplněný je: NIKDY nepiš, že web nemají. Napiš o konkrétním problému z pole Pain (ruční objednávky, telefon, e-mail) a nabídni automatizaci, která to ušetří.
   - Nabízej jen funkce, které demo skutečně ukazuje. Když demo nic nerezervuje ani neobjednává, o rezervaci nepiš.
3. Když je k dispozici demo web, napiš "Podívejte se:" a odkaz.
4. Když pole Web chybí, zeptej se na hlubší důvod, proč nemají web.
5. Vždy: "Rád s Vámi na toto téma zavolám. Měl/a byste 10 minut čas někdy v příštím týdnu?"
6. Rozluč se: "Přeji Vám hezký den!"

Nikdy nevymýšlej fakta, která nejsou v podkladech. Podpis nepiš, doplní se automaticky. Když je k dispozici feedback od Adama, zapracuj ho. Nepoužívej pomlčky jako oddělovače v textu. Vrať POUZE čistý JSON `{"subject": "...", "body": "..."}` bez markdownu. Předmět krátký a konkrétní. Body je prostý text, odstavce oddělené prázdným řádkem.

## Podklady, které agent dostane
Název firmy, Obor, Město, Web, Demo web, Poznámky, Pain, design_brief, feedback.

## Známé problémy (26.11.2026)
- 27.11.: web leady bere až s web_stage = ready (po QA).
- n8n zatím bere prompt ze svého kódu, ne z tohoto souboru. Napojení na repo je v práci.
- Bere `draft_automation` i bez vyplněného Pain, takže může psát dřív, než Analyst doplní analýzu.
- (Opraveno 2.12.2026) Rozloučení je "Přeji Vám hezký den!", ne "krásný víkend".
- Když lead nemá e-mail, koncept jde na adam@uptoai.cz.
- Nezapisuje běh do Běhy.

## Změny
- 2026-11-26: prompt zkopírován z n8n do repa.

## Změny
- 2026-12-02: nový tok. Po `prepared` Adam schvaluje (`schvaleno`), odesílá Sender. `@email.cz` už není blokovaná adresa (testovací lead Jahodářství Borůvkovice qeds2012@email.cz). Přesná warmup adresa qeds2012@seznam.cz zůstává blokovaná.
