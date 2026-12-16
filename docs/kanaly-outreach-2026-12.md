# Oslovování na více kanálech (plán, 15. 12. 2026)

Zadání Adama: rozházet odesílání na firemní e-mail, firemní Instagram, LinkedIn, Adamův osobní e-mail jako konzultanta a Explee, a řídit to jako jeden funnel.
Cíl z `docs/plan-10k.md`: 50 oslovení týdně do konce roku, 100 týdně od ledna. Stav k 15. 12.: 0 za týden 14. 12.

## Kanály a denní kapacita

| Kanál | Kdo odesílá | Kapacita dnes | Zdroj zpráv | Stav |
|---|---|---|---|---|
| Firemní e-mail (adam@uptoai.cz, Sender) | Sender agent po schválení v Airtable (Status `schvaleno`) | 1 denně (warmup, limit v uzlu Daily cap) | `prepared` koncepty, 222 ks | Brzdí warmup. Bez zvýšení limitu nejde cíl splnit. |
| Osobní e-mail Adama jako konzultanta | Adam ručně z osobního účtu | 10 celkem, po dávkách po 3 až 5 | Adamův seznam 20 až 30 kontaktů (čeká) | Čeká na seznam. Nic se neodesílá bez jeho potvrzení. |
| Explee (cold e-mail sekvence) | Explee z připojené schránky | Podle nastavení Explee, zatím neověřeno | `docs/explee-cold-outreach-instrukce.md` | Zkušební verze. Neověřeno, ze které schránky Explee odesílá. |
| LinkedIn (firma a Ester) | Adam ručně, Ester návrhy | 5 žádostí Po a Čt (Ester), Adam dle plánu | `outreach/linkedin-outreach-plan.md`, `docs/b2b-cile-50.csv` (31 firem, část bez kontaktu) | Návrhy existují, chybí denní rytmus. |
| Instagram DM | Adam ručně z profilu Uptoai nebo Ester | cca 10 profilů týdně | Agent `instagram-outreach`, dnešní běh: 2 hotová DM z 10 (@instalater_voboril, @instalater_365.cz). Zbylých 8 čeká na APIFY_TOKEN (Adam nastaví). | Částečně. Dokud není APIFY_TOKEN, běh nedodá 10 profilů. |

## Jak se to řídí (jedno místo)
- Každý kontakt nese pole kanál (`firma`, `ig`, `linkedin`, `osobni_email`, `explee`). Bez něj nejde poznat, co funguje.
- Týdenní souhrn v `plan_kpi`: oslovení celkem podle kanálů, odpovědi, hovory, nabídky.
- Pravidlo: stejný člověk se neosloví dvakrát přes různé kanály ve stejný týden.

## Co je potřeba od Adama
1. Seznam 20 až 30 osobních kontaktů pro osobní e-mail (jeden zápis do Obsidianu).
2. Potvrdit, ze které schránky Explee odesílá a jaký limit má nastavený.
3. Potvrdit, zda chce zvýšit limit odesílání firemního e-mailu (placený warmup nástroj) nebo ho nechat na 1 denně.
4. Odeslání osobních e-mailů a DM děláš ty. Agent připraví text, ty ho odešleš.

## Co je hotovo a co ne
- Hotovo: plán kanálů a kapacit (tento dokument).
- Nehotovo: 8 z 10 IG zpráv (čeká na APIFY_TOKEN), přiřazení kanálu v Airtable (chybí pole).
