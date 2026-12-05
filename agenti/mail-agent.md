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

Plný aktuální prompt (od 5.12.2026) je v n8n, uzel Prepare Prompt, a popsaný v `skilly/mail-drafting/SKILL.md`. Shrnutí:

- Píše jako Adam: vykání, krátké věty, konkrétní fakta, jedna otázka, žádné floskule a prodejní tón.
- 60 až 100 slov, 3 krátké odstavce: 1) proč píšu právě jim (konkrétní věc z podkladů), 2) co by jim to přineslo (jen z podkladů), 3) otázka na 10 minut hovoru + věta, že se stačí ozvat a už se neozve + "Přeji Vám hezký den!".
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
