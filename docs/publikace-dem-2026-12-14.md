# Publikace dem 14.12.2026

Stav: 14 dem publikováno na veřejné `*.lovable.app` (HTTP 200 bez přihlášení), ale do Airtable (`demo_url`, `email_draft`) NEZAPSÁNO.

## Důvod zastavení
Publikovaný web má Lovable badge "Edit with Lovable" (v HTML je element `lovable-badge`, ověřeno curlem). To porušuje pravidlo 18 (badge Lovable nikdy). V nastavení publikace na našem plánu není přepínač pro jeho vypnutí (nabízí jen Social a search appearance, View docs, Unpublish; Lovable nabízí upgrade na Business).

## Publikováno (bez zápisu do Airtable)
autoservis-cerny-brno, kadernictvi-romana-brno, svet-stomatologie-opava, bestdrive-opava, veterina-u-vystaviste, kadernictvi-klapkova, restaurace-bohemia-demo, klinika-laila-praha, dents-zubni-brno, pmservisdiag-praha, kadernictvi-lilie-brno, zubni-ordinace-vranova, vermilion-stoma-ostrava, autoauto-praha-demo (všechny `https://<slug>.lovable.app`).
Kontrola zdroje: žádné placeholdery XXX/Lorem, badge jen v README (nezobrazuje se).

## Nepublikováno
- Kadeřnictví Lucie Rytířová: placeholdery (+420 XXX XXX XXX, Ulice 123, IČO 00000000).
- Kadeřnické Studio (rec HXDA9eAqFRVaed): hero obrázek se nenačítá (zobrazí se alt text).

## Zůstává nesplněno
Revize leadů Svět Stomatologie a Restaurace Bohemia (e-mail slibuje funkci, kterou demo nemá).

## Možnosti řešení badge
1. Business plán Lovable (platba, rozhoduje Adam).
2. Export zdroje a hosting na GitHub Pages pod uptoai.cz/demo/<slug> (jako Gibesová), bez badge.
