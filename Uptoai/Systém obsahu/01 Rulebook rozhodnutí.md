---
typ: pravidla
stav: návrh (čeká na Adamovo schválení)
---

# Rulebook rozhodnutí

Účel: agenti rozhodují rutinu sami podle pravidel. Adam dostane výjimky a jednou týdně přehled. Ke každému rozhodnutí se píše číslo pravidla, aby šlo dohledat, proč agent něco udělal.

## Tři úrovně

- **Agent sám.** Udělá a zapíše do logu (`behy`). Adama nic neruší, je to vidět v týdenním reportu.
- **Agent ohlásí.** Udělá a do týdenního reportu napíše co a proč. Adam může říct „vrať“.
- **Eskaluje.** Nic neudělá. Zapíše do Dashboardu do sekce `## Pro COO (inbox)` doporučení. Čeká na Adamovo ano.

## Matice

| # | Oblast | Agent sám | Agent ohlásí | Eskaluje Adamovi |
|---|---|---|---|---|
| 1 | Leady, tok statusů | Změna Status podle toku (`draft_*` → `prepared`, `revize` → `prepared`), doplnění prázdných polí z webu | Nový zdroj dat pro enrichment | `lost`, `active`, `finished`, smazání leadu |
| 2 | E-maily | Mail agent píše koncept do `email_draft` a nastaví `prepared` | Nic, dokud není pilot auto-schválení (viz níže) | Každé `schvaleno`, dokud není pilot schválen |
| 3 | Demo weby | Web Builder publikuje demo do `demos/klienti` (noindex), jak Adam povolil 16.12. | Nová šablona oboru | Cena, slib funkce, který demo nemá, text pro klienta |
| 4 | Sociální posty | Připraví koncept a draft v Bufferu, zapíše do `social/posty.json` | Téma mimo obor (jiné než AI automatizace pro firmy) | Jakýkoli post s číslem o klientovi, slevou nebo garancí |
| 5 | Ověřování tvrzení | Tvrzení, které má zdroj (odkaz, dokumentace) | Tvrzení bez zdroje označí `nepoužít, dokud nepotvrdíš` | Veřejné číslo nebo case study bez souhlasu klienta |
| 6 | Agenti a workflow | Úprava a stavba podle předem daných kritérií (vstup, výstup, limit, notifikace), zápis do registru | Nový agent do registru | Nový externí nástroj s platbou |
| 7 | Výdaje | Nic | Výdaj do 1 000 Kč měsíčně v existujícím účtu (návrh, Adam potvrdí číslo) | Každá nová platba, předplatné, nákup |
| 8 | Klienti | Nic | Odpověď na poptávku v tónu z pravidel | Cenová nabídka, smlouva, garance, termín, slevy |
| 9 | Přístupy a účty | Nic | Nic | Vždy (účty, hesla, podpisy, DNS) |

Poznámka k řádku 6: CLAUDE.md dává agentům stavbu bez schválení. Matice to jen zpřesňuje, aby bylo jasné, kde Adam dál rozhoduje.

## Pojistky

1. **Stop.** Adam napíše do Dashboardu `STOP`. Všichni agenti do dalšího běhu přestanou odesílat a publikovat. Kontrolu dělá Sender (`schvaleno`) a Web Builder (publikace).
2. **Vzorek.** U každé úrovně „agent sám“ u e-mailů a postů Adam jednou týdně zkontroluje náhodný 1 z 5 kusů. Pokud je chyba, oblast se vrací na eskalaci, dokud se příčina neopraví.
3. **Log.** Každé rozhodnutí „agent sám“ se zapíše do listu `behy` s číslem pravidla.
4. **Týdenní report.** Pondělí, COO. Tři nadpisy: sám udělané, ohlášené, eskalované. Žádný další seznam.

## Co se nemění

- Odeslání e-mailu zůstává jen přes Sender a jen ze stavu `schvaleno`.
- Platby, smlouvy, podpisy a přístupy vždy Adam.
- E-maily na adaklasek@gmail.com se nikdy neposílají.

## Pořadí zavádění (návrh)

1. **Nejdřív kapacita, pak autoschvalování.** Dnes odchází 5 e-mailů denně. Rozhodování tedy není úzké hrdlo, úzké je odesílání. Auto-schválení e-mailů nemá smysl, dokud se nerozšíří warmup a limit.
2. **Sociální posty.** Agent už připravuje drafty a Adam schvaluje přesunem v Canvě. Tohle je nejblíž pravidlu 4 a stačí ho zapnout (viz `03 Myšlenky a proč je agent nebere`).
3. **Pilot e-mailů.** Až po 2 týdnech bez chyby ve vzorku a po zvýšení limitu. Rozhodne Adam.

## Stav

- Čeká na Adamovo ano na kartu o spuštění Rulebooku. Zatím se nic z tohoto dokumentu nenasazuje do kódu agentů.
- Čísla v řádku 7 (1 000 Kč) jsou návrh, ne pravidlo. Adam je změní.
