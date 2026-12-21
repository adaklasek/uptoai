# Changelog: Kadeřnictví Modrý slon (Praha 2)

## Kolo 1 (21.12.2026)
- Stavba od nuly v repu (přestavba z Lovable demo https://modry-slon-praha.lovable.app), tier premium.
- Šablona: schválená šablona oboru kadeřnictví zatím není v registru, stavěno podle skillu demo-web-standards (sekce E premium).
- Fotky: 10 z Unsplash (dotazy z dossieru), WebP, atribuce v patičce.
- Efekty: hero slideshow s pomalým přiblížením, reveal při scrollu, hover u galerie, parallax pásmo, sticky header, tlačítko poptávky na mobilu.
- Bez údajů, které nejsou ověřené: bez telefonu (dva zápisy, Adam ověří), bez otevírací doby, bez cen, bez recenzí, bez sociálních sítí.
- Formulář poptávky je zatím jen vizuální (potvrzení bez odeslání). Napojit po ověření kontaktu.

## Kolo 2 (21.12.2026, oprava podle QA kola 1, skóre 4)
- Scroll efekty: přejmenované reveal třídy (`reveal`, `reveal-left`, `reveal-scale`), 28 prvků při scrollu (minimum 8).
- Animace: 3+ druhy (marquee pás se službami, parallax, Ken Burns hero, reveal). Respektují `prefers-reduced-motion`.
- Sociální sítě: ikona Facebooku v kontaktu a v patičce (profil z dossieru, URL odpovídá HTTP 200; obsah stránky není ověřen). WhatsApp ikona v kontaktu a v patičce.
- WhatsApp: plovoucí zelené tlačítko vpravo dole. Odkaz zatím bez čísla (wa.me/), číslo čeká na ověření Adamem.
- Tlačítko Volat: na mobilu zůstává, `tel:` odkaz zatím bez čísla. Telefon se nevkládá, dossier uvádí dvě různá čísla.
- FAQPage: 4 otázky v HTML i v JSON-LD, jen fakta z dossieru (adresa, služby, formulář, cena se sdělí při domluvě).
- Písmo: drobné popisky a patička zvětšeny na 13,1 px (minimum 13 px na mobilu, 0 textů pod 13 px).
- Ověřeno headless Chromiem: 390 px a 1440 px bez vodorovného přetečení, bez JS chyb, bez emoji, bez zmínky o nástroji.
