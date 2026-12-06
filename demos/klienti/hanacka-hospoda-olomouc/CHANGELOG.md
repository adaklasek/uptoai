# Changelog: Hanácká hospoda Olomouc

## Kolo 3 (2026-12-06), přestavba podle QA kola 2 (skóre 6)
- Prázdné bloky: reveal prvky se odhalí i bez dalšího scrollu (IO práh 0.02, pojistka po 6 s a při dojetí na konec stránky).
- Hero: hodnocení v mobilu se zalamuje, nepřesahuje obrazovku.
- Karta 'Aktuální nabídka' se zobrazuje celá (object-fit contain, výška podle obrázku), ne oříznutá.
- Patička: ikona Facebooku u odkazu na profil.
- Galerie: 14 fotek v galerii plus hero, příběh a širokou fotku; 2 nové fotky z Unsplash se nepřidaly, UNSPLASH_ACCESS_KEY není v tomto běhu dostupný (doplnit v dalším kole).

## Kolo 2 (2026-12-06), přestavba podle QA kola 1
- Scroll efekty: skript přesunut do stránky (inline), IntersectionObserver je v HTML, reveal prvky napojené na scroll.
- Obrázek g13 (mapová karta): bez lazy loadingu, načte se spolehlivě.
- Mobil: eyebrow popisky zvětšeny na 13,6 px (dříve 12,8 px).
- JSON-LD FAQPage doplněn ze tří otázek z dossieru (bez otevírací doby).
- qa_check.py: všechny tvrdé brány splněny, 0 stopek.

## Kolo 1
- Původní statická verze, stopky: scroll efekty, rozbitý obrázek, malé písmo na mobilu, chybí FAQPage.
