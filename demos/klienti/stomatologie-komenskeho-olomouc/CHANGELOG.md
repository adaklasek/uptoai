# Changelog

## QA kolo 1 (2026-12-17, Web Builder)
- Obrázek u8.jpg (Peter Kasprzyk) nahrazen fotkou Kari Bjorn Photography (Unsplash, img/u13.jpg), u8 se už nepoužívá. Zápis v img/manifest.tsv.
- Celostránková fotka (full-bleed) už nepoužívá u9 duplicitně, přidán vlastní obrázek.
- Přidán FAQPage JSON-LD (5 otázek a odpovědí, všechno z dossieru). Viditelné FAQ doplněno o "Kde ordinace sídlí?" a "Kdy máte otevřeno?".
- Meta description: opravena chybná značka (chyběl atribut content, byl uzavřen jako </meta>), nově 149 znaků a obsahuje zubní ordinaci Olomouc, kořenové kanálky, estetickou stomatologii a Komenského 885/20.
- Mobil (390 px): všechny texty pod 13 px zvětšeny (eyebrow a popisky galerie na 13,6 px). Ověřeno měřením v prohlížeči, 0 textů pod 13 px.

## Kolo 3 (Web Builder, 21.12.2026, oprava QA kola 2)
- Obrázek u13.jpg: odstraněn loading="lazy" u obou výskytů (QA: nenačítal se v headless prohlížeči).
- Druhý výskyt u13 v plnošířkovém pásu nahrazen fotkou img/u14.jpg (Kari Bjorn Photography, Unsplash, zubní ordinace), přidán zápis do manifest.tsv a do patičky.

## Kolo 4 (Web Builder, 22.12.2026, oprava QA kola 3, skóre 7)
- Mobil: hero a wrap mají vnitřní okraj 20 px (bod 1).
- Pás "Péče, kterou chcete vidět": překryv fotky ztmaven na 80 % (bod 2).
- Sekce Atmosféra: smazána věta o ilustračních fotkách, nově "Zubní ošetření v moderním prostředí. Fotky ordinace doplníme po dodání od klienta." (bod 3).
- Hero/Proč k nám: fotka bez loga Angels for Humanity, nově Benyamin Bohlouli (bod 4).
- Galerie: stock fotky s modely nahrazeny (reception, dětský pacient, rodinná návštěva, interiér), manifest a popisky aktualizovány (bod 6).
- Sekce Tým: iniciály v kroužcích odstraněny, karty jsou jen text (bod 7).
- Odkaz "Všechny recenze na Firmy.cz" (bod 8) NEDOPLNĚNO: v dossieru ani v Airtable není URL profilu na Firmy.cz. Doplní se po dodání odkazu od klienta.
- Galerie: poslední řada (bod 5) a ověření načítání obrázků (bod 9) kontrolováno v prohlížeči, viz níže.
