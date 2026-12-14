# Audit konceptů proti demo webům (14.12.2026)

Rozsah: leady se Status prepared, feedback, revize nebo schvaleno, s vyplněným `email_draft` a `demo_url`. Auditováno 27 leadů. Neshoda e-mail vs demo: 3 leady (všechny přepnuty na `revize`).

Metoda: text konceptu z Airtable porovnán se zdrojovým kódem demo webu (Lovable MCP, grep a čtení `src/routes/index.tsx`), u statických dem na uptoai.cz se stažením HTML. Funkce kontrolovány: online rezervace, objednávky, e-shop, chat, kalendář, formulář, tlačítka. U 12 Lovable dem proběhl navíc sken placeholderů (`XXX`), nalezen jen u Rytířové.

## Neshody (NESEDÍ)

| Lead | Status před | Co e-mail slibuje | Co demo má | Verdikt |
|---|---|---|---|---|
| Kadeřnictví Lucie Rytířová | revize | Online rezervace a automatické ozvání po návštěvě | Jen odkaz na telefon. Placeholdery: tel. +420 XXX XXX XXX, Ulice 123, IČO 00000000, "Sem patří portrét Lucie", viditelná poznámka o ukázkových recenzích. Lead nemá Email | NESEDÍ |
| Restaurace Bohemia | prepared | Hosté z Google Maps mohou přímo zarezervovat | Jen "Rezervovat telefonicky" a mailto, žádná online rezervace | NESEDÍ |
| Svět Stomatologie | feedback | Okamžitá automatická odpověď pacientům po odeslání formuláře (AI na WordPress) | Žádný formulář ani automatická odpověď. V předmětu překlep "zestomatologopava.cz" | NESEDÍ |

## Ostatní leady

| Lead | Status | Co e-mail slibuje | Co demo má | Verdikt |
|---|---|---|---|---|
| Rendl Jiří | feedback | Ukázka webu | Web | OK |
| Kadeřnictví Barbora Gibesová | prepared | Ukázka webu | Web. Pozor: odkaz v e-mailu (Lovable bf1577cd) se liší od `demo_url` (uptoai.cz/demos/klienti/kadernictvi-gibesova-opava) | OK, sjednotit odkaz |
| Autoservis Černý Květoslav | prepared | Ukázka webu | Web | OK |
| Kadernictvi Romana | prepared | Ukázka webu | Web | OK |
| Studio Crystal | feedback | Ukázka modernějšího webu, obecně automatizace | Web | OK |
| Autoservis Šabatka Praha 8 | feedback | Ukázka webu, obecně automatizace | Web | OK |
| BUDvet Rožnov | feedback | Služby, pohotovost, hodiny, mapa, tlačítko Objednat vyšetření | Všechno vyjma online objednání: tlačítko vede na sekci Kontakt (telefon) | OK, text nesmí implikovat online objednání |
| BestDrive Opava | prepared | Ukázka webu | Web | OK |
| Veterinární klinika U Výstaviště | prepared | Ukázka webu | Web | OK |
| Kadeřnictví Klapkova | prepared | Ukázka webu, přehledný ceník | Web | OK |
| Stomatologická klinika Laila | prepared | Ukázka webu | Web | OK |
| Dents zubní s.r.o. | prepared | Ukázka webu | Web | OK |
| PMservisDiag | prepared | Ukázka webu | Web | OK |
| Kadeřnictví Lilie | prepared | Ukázka webu | Web | OK |
| Kadeřnické Studio | prepared | Ukázka webu | Web | OK |
| Zubní Lékař Vránová Věra MUDr. | prepared | Ukázka webu | Web | OK |
| VERMILION Stoma s.r.o | prepared | Ukázka webu | Web | OK |
| Buon Gusto Pizzerie | feedback | Ukázka webu | Web | OK |
| Autoauto | schvaleno | Ukázka webu | Web | OK |
| Instalatéři Plzeň Opl Novák | feedback | Ukázka webu | Web, tel. odkazy | OK |
| Autoservis Pneuservis Poruba | prepared | Ukázka webu | Web | OK |
| Fitness Club No.32 | feedback | Ukázka webu | Web | OK |
| Pašek Jindřich Instalatérské práce | prepared | Služby a tlačítko pro rychlé zavolání | Služby i volací tlačítka | OK |
| Studio Capilli | prepared | Ukázka webu | Web | OK |

## Systémový nález mimo zadání (nutné řešit)

Odkazy `id-preview--*.lovable.app` vracejí anonymnímu návštěvníkovi HTTP 401 (ověřeno curl). Publikované domény `*.lovable.app` vracejí 200. V konceptech je 23 odkazů typu `id-preview`, příjemce se tedy pravděpodobně na demo nedostane. Je třeba demo před odesláním publikovat na veřejnou doménu a do `demo_url` i do e-mailu dát tu veřejnou. Ověřit v prohlížeči bez přihlášení.

Pravidlo pro Mail agenta a QA: před `prepared` ověřit (1) že odkaz v e-mailu je totožný s `demo_url`, (2) že odkaz vrací 200 bez přihlášení, (3) že každá funkce zmíněná v e-mailu je v kódu dema.

## Co bylo změněno v Airtable

- Rytířová, Bohemia, Svět Stomatologie: Status `revize`, do Notes řádek "QA 2026-12-14 ...". Pole `feedback` nezměněno.
- Žádný lead nebyl nastaven na `schvaleno` ani `lost`, nic nebylo odesláno.
