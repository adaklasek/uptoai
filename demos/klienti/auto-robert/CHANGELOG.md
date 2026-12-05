# Changelog

## Kolo 0 (první verze, Web Builder 5. 12. 2026)
- Přestavba mimo Lovable: nový web v repu podle zadání Adama (5.12.2026) a feedbacku k leadu AUTO ROBERT (zdroj přestavby: brno-auto-care.lovable.app)
- Tier standard, dossier z 5.12.2026: služby bez cen, otevírací doba, adresa Klimešova 2/62, telefon, e-mail, IČO
- Hero: slideshow 3 fotek s Ken Burns pohybem, přepínání po 5 s, prolnutí, gradient pro čitelnost, respektuje prefers-reduced-motion
- Rezervace: formulář služba, datum, čas (podle provozní doby, víkend zakázán, pátek jen do 10:30), jméno, telefon, poznámka; potvrzovací obrazovka se shrnutím a tlačítkem Potvrdit přes WhatsApp
- Efekty podle sekce H: reveal při scrollu (stagger), parallax pásu s dílnou, marquee služeb, Ken Burns hero, hover na tlačítkách, kartách, galerii, menu, odkazech a ikonách
- Galerie 8 fotek, široká fotka mezi sekcemi, 12 fotek celkem (stock, Pexels, atribuce v patičce)
- Sekce recenzí a sociální sítě vynechány: dossier žádné nemá, nic se nevymýšlí
- WhatsApp plovoucí tlačítko (číslo z dossieru), bublina po 6 s jen na desktopu
- Mapa jako fotka s tlačítkem Otevřít v Mapách (bez iframe)
- JSON-LD AutoRepair bez aggregateRating, noindex

## Otevřené (ověřit před ostrým nasazením)
- Adresa: dossier uvádí Klimešova 2/62 (Airtable, design_brief), Zivefirmy.cz uvádí Staňkova 597/22. Na demu je Klimešova, ověřit telefonem.
- Recenze, sociální sítě a vlastní fotky klienta nebyly nalezeny. Doplnit, až budou k dispozici.
- Formulář nemá backend: rezervace se zatím potvrzuje přes WhatsApp nebo telefonicky. Napojení na e-mail nebo kalendář je další krok.

## Kolo 0, doplnění (5. 12. 2026)
- Přidán JSON-LD FAQPage z reálných otázek sekce FAQ.
- Ověření sociálních sítí a recenzí (WebSearch, info-brno.cz, nejremeslnici): nic nenalezeno, sekce zůstávají vynechané podle H5 a H6. Pokud se profil nebo recenze najdou, doplnit.

## Kolo 1 (Web Builder, 5. 12. 2026, přestavba podle QA kola 2)
- Opraveno horizontální přetečení na mobilu 390 px (sekce rezervace měla šířku větší než viewport)
- Kontakt: fotka dílny se nepoužije podruhé, nahrazena mapovou značkou s adresou Klimešova 2/62
- Footer: ikona WhatsApp (SVG) s hover efektem, text zůstává
- Ověřeno v prohlížeči: hero přepíná každých 5 s (3 fotky), rezervace projde od výběru termínu po potvrzovací obrazovku s WhatsApp odkazem
- Recenze: dohledání (Google Maps, Firmy.cz, Facebook) bez výsledku, v dossieru řádek RECENZE: NENALEZENY, sekce se nezobrazuje
- Atribuce: fotky jsou z Pexels, odpovídající řádek je v patičce. Unsplash klíč v tomto běhu nebyl k dispozici, žádná fotka z Unsplash se nepoužila

## Kolo 3 (Web Builder, 5. 12. 2026, přestavba podle QA kola 3, brána)
- Dossier doplněn o řádek `RECENZE: NENALEZENY (kde hledáno: Google, Firmy.cz, Facebook, info-brno.cz, nejremeslnici.cz, bez výsledku)`. Sekce recenzí se proto nezobrazuje (H5), nic se nevymýšlelo
- QA brána (qa_check.py s --dossier): 0 stopek, hero slideshow, rezervace, WhatsApp, sociální sítě bez profilu (H6 splněno WhatsApp ikonou a tlačítkem)
