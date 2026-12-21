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

## QA kolo 3, oprava (Web Builder, 21.12.2026)
- Mobil: hero měl nulový vnitřní okraj (padding přebíjel .wrap), nyní 22 px z každé strany. Ověřeno v Chromiu na 390 px, bez vodorovného scrollu.
- Pás "Péče, kterou chcete vidět": překryv fotky ztmaven z 62 % na 80 %, statistiky čitelné.
- Sekce Atmosféra: smazána věta o ilustračních fotkách a doplnění od klienta.
- Hero fotka s cizím logem (Angels for Humanity) nahrazena fotkou Zubař mluví s pacientem (img/u15.jpg, TDG Philippines, Unsplash). Původní u6.jpg odstraněna.
- Galerie: 8 fotek ve 4 sloupcích bez rozpínání, poslední řada je plná. Stock fotky s úsměvem a modelem zubů nahrazeny záběry img/u16.jpg (SoyBreno) a img/u17.jpg (Navy Medicine, vyšetření dítěte).
- Sekce Tým: iniciály v kroužcích odstraněny, jedna karta s oběma jmény a rolemi.
- Recenze: přidán odkaz "Všechny recenze na Firmy.cz" (profil ověřen podle adresy Komenského 885/20 a telefonu).
- Patička: kredity fotografií aktualizovány, Lesly Juarez a Angels for Humanity odstraněni.
