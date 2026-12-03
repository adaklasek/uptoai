---
aliases: [web-sablony, sablony-webu]
typ: registr
---

# Schválené šablony webů podle oboru

Vize: pro každý obor jedna schválená šablona (struktura, efekty, rytmus sekcí), na jejím základě se staví web na míru každému klientovi. Šablona není hotový web ke zkopírování: texty, barvy, fotky, služby, ceny a recenze jsou vždy klientovy.

## Jak se šablona schvaluje
- Adam napíše do pole `feedback` u leadu `ŠABLONA: <obor>` (třeba `ŠABLONA: kadeřnictví`) a přepne Status na `feedback`. Builder web zaregistruje níže se stavem `schvaleno`, nic na webu nemění a Status vrátí na `prepared`.
- Web, který QA ohodnotí 9 a víc, se zapíše jako `kandidát`, aby ho Adam mohl povýšit.
- Adam může do tabulky psát přímo v Obsidianu (stav `schvaleno`, `kandidát`, `zrušeno`).

## Registr
| Obor | Zdrojový web (slug v demos/klienti/) | Stav | Co se na něm Adamovi líbí |
|---|---|---|---|
| kadeřnictví | | | |
| kosmetika a beauty | | | |
| autoservis | | | |
| tenis a sport | tenisova-hala-jindrichuv-hradec | kandidát (pilot, skóre 8) | |
| zubař | | | |
| právník | | | |
| řemeslníci (instalatér, elektrikář) | | | |
| restaurace a kavárny | | | |
| fitness | | | |
| ostatní | | | |

## Jak Builder šablonu používá
1. Zjisti obor leadu. Najdi v registru řádek se stavem `schvaleno`. Žádný nemá: stav `kandidát` použij jako inspiraci, jinak stavěj od nuly podle skillu.
2. Z webu šablony převezmi strukturu sekcí, rytmus, typy animací a hover efektů. Vše ostatní napiš znovu z dossieru klienta.
3. Nesmí zůstat žádný údaj, text ani fotka jiného klienta (kontrola: telefon, adresa, jména, `grep` na název zdrojové firmy).
4. Do CHANGELOG.md webu napiš, ze které šablony vycházel.
