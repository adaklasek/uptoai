# Export dem z Lovable 14.12.2026

Důvod: veřejné `*.lovable.app` mají hostitelem injektovaný badge "Edit with Lovable" (pravidlo 18). Na našem plánu nejde vypnout, proto jsou dema exportovaná jako statické soubory a hostovaná na GitHub Pages.

Postup: stažené renderované HTML a CSS z publikovaného dema, odstraněno: injektovaný badge (style, aside, script), všechny skripty (analytika Lovable, hydratace), modulepreload, výchozí favicon Lovable (nahrazen neutrálním), pravidlo v CSS cílící na Lovable. Formuláře míří na stávající Formspree endpoint, takže fungují bez JS. Umístění podle existující konvence: `demos/klienti/<slug>/` (ne `demo/<slug>`).

Commit: `87a0e31` (main).

## Stav po slugu (HTTP 200 bez přihlášení, v HTML a CSS 0 výskytů "lovable", CSS vrací 200)

| Slug | URL | Lead (Airtable) | Status leadu |
|---|---|---|---|
| autoservis-cerny-brno | https://uptoai.cz/demos/klienti/autoservis-cerny-brno/ | rec4ISYBAUXjVdZRD | prepared |
| kadernictvi-romana-brno | https://uptoai.cz/demos/klienti/kadernictvi-romana-brno/ | rec4ztjjw4SRKSf8c | prepared |
| svet-stomatologie-opava | https://uptoai.cz/demos/klienti/svet-stomatologie-opava/ | rec7n5aIn5LIQdOgG | revize |
| bestdrive-opava | https://uptoai.cz/demos/klienti/bestdrive-opava/ | recElmyZU7FzueL3s | prepared |
| veterina-u-vystaviste | https://uptoai.cz/demos/klienti/veterina-u-vystaviste/ | recFO6EadWBkOL09T | prepared |
| kadernictvi-klapkova | https://uptoai.cz/demos/klienti/kadernictvi-klapkova/ | recGWbvU48LtLr4jo | revize |
| restaurace-bohemia-demo | https://uptoai.cz/demos/klienti/restaurace-bohemia-demo/ | recGhgeF9cN0TCGIV | revize |
| klinika-laila-praha | https://uptoai.cz/demos/klienti/klinika-laila-praha/ | recGqEJj7pTd9klES | prepared |
| dents-zubni-brno | https://uptoai.cz/demos/klienti/dents-zubni-brno/ | recHQjY2RzGtUHU0k | prepared |
| pmservisdiag-praha | https://uptoai.cz/demos/klienti/pmservisdiag-praha/ | recHQytN2holqHi7j | prepared |
| kadernictvi-lilie-brno | https://uptoai.cz/demos/klienti/kadernictvi-lilie-brno/ | recHSJyG5kj03nL2p | prepared |
| zubni-ordinace-vranova | https://uptoai.cz/demos/klienti/zubni-ordinace-vranova/ | recJ8deRwP31loa91 | prepared |
| vermilion-stoma-ostrava | https://uptoai.cz/demos/klienti/vermilion-stoma-ostrava/ | recJgl8BBRp5N8vwn | prepared |
| autoauto-praha-demo | https://uptoai.cz/demos/klienti/autoauto-praha-demo/ | recKKkhsgPocsIt0o | schvaleno |

V Airtable přepsáno: `demo_url`, odkaz v `email_draft` (jen odkaz), řádek `QA 2026-12-14: demo exportováno, HTTP 200, bez Lovable` v Notes. Status se nezměnil.

## Pro COO a Buildera

- Autoauto je ve stavu `schvaleno` (schválil Adam). Odkaz v konceptu je teď čistý, Sender ho může odeslat (Google MX hold a denní limit platí dál).
- Svět Stomatologie, Restaurace Bohemia (revize): e-mail pořád slibuje funkci, kterou demo nemá. Odkaz je opraven, text musí přepsat Mail agent.
- Kadeřnictví Klapkova je ve stavu `revize` (důvod v Notes nebyl, jen odkaz opraven).
- Neexportováno: Kadeřnictví Lucie Rytířová (placeholdery +420 XXX XXX XXX, Ulice 123, IČO 00000000, text Sem patří portrét, chybí Email) a Kadeřnické Studio (rec HXDA9eAqFRVaed, hero obrázek se nenačítá, zobrazí se alt text). Obě má přestavět Builder.
- Ostatní leady s `lovable.app` nebo `id-preview` v `demo_url` (cca 29, mimo těchto 14) mají stejný problém s badge a neveřejným odkazem. Buď je Builder přestaví jako statické `demos/klienti/<slug>/`, nebo se exportují stejným postupem.
- Poučení pro Buildera: demo publikovat jen jako statický soubor v `demos/klienti/<slug>/`, ne přes Lovable publikaci.
