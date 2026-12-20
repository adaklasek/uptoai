# Changelog

## QA kolo 1 (2026-12-17, Web Builder)
- Obrázek u8.jpg (Peter Kasprzyk) nahrazen fotkou Kari Bjorn Photography (Unsplash, img/u13.jpg), u8 se už nepoužívá. Zápis v img/manifest.tsv.
- Celostránková fotka (full-bleed) už nepoužívá u9 duplicitně, přidán vlastní obrázek.
- Přidán FAQPage JSON-LD (5 otázek a odpovědí, všechno z dossieru). Viditelné FAQ doplněno o "Kde ordinace sídlí?" a "Kdy máte otevřeno?".
- Meta description: opravena chybná značka (chyběl atribut content, byl uzavřen jako </meta>), nově 149 znaků a obsahuje zubní ordinaci Olomouc, kořenové kanálky, estetickou stomatologii a Komenského 885/20.
- Mobil (390 px): všechny texty pod 13 px zvětšeny (eyebrow a popisky galerie na 13,6 px). Ověřeno měřením v prohlížeči, 0 textů pod 13 px.

## QA kolo 2 (2026-12-17, Web Builder, rebuild)
- Obrázek img/u13.jpg se v prohlížeči nenačítal kvůli loading="lazy". Atribut odstraněn u obou výskytů; u13 zůstává jen v galerii (bez lazy).
- Celostránková fotka (full-bleed) mezi sekcemi Recenze a Ordinační doba nově používá img/u12.jpg (interiér ordinace, Ozkan Guner / Unsplash, už v manifestu). Alt text upraven.
- Ověřeno v headless Chromiu při scrollu: desktop 1280 px a mobil 390 px, 13 img, 0 nenačtených.
