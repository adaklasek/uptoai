# Changelog: Kadeřnictví Modrý slon (Praha 2)

## Kolo 1 (21.12.2026)
- Stavba od nuly v repu (přestavba z Lovable demo https://modry-slon-praha.lovable.app), tier premium.
- Šablona: schválená šablona oboru kadeřnictví zatím není v registru, stavěno podle skillu demo-web-standards (sekce E premium).
- Fotky: 10 z Unsplash (dotazy z dossieru), WebP, atribuce v patičce.
- Efekty: hero slideshow s pomalým přiblížením, reveal při scrollu, hover u galerie, parallax pásmo, sticky header, tlačítko poptávky na mobilu.
- Bez údajů, které nejsou ověřené: bez telefonu (dva zápisy, Adam ověří), bez otevírací doby, bez cen, bez recenzí, bez sociálních sítí.
- Formulář poptávky je zatím jen vizuální (potvrzení bez odeslání). Napojit po ověření kontaktu.

## 2026-12-21, přestavba mimo Lovable (Web Builder, kolo 2)
- Nový web v repu postavený od nuly podle dossieru (Premium), starý lovable.app web nahrazen.
- Údaje jen z dossieru: adresa Křemencova 178/10, Praha 2; telefon +420 776 197 740 (zdroj cz.revieweuro.com).
- K ověření Adamem: druhé číslo v Airtable (+420 605 461 014) nebylo v adresářích nalezeno. Zda je telefon správný, ověřit před předáním klientovi.
- Sekce recenzí vynechána (RECENZE: NENALEZENY). Sociální sítě bez ověřeného profilu, ikony nejsou. Otevírací doba a ceny nejsou ověřené, nejsou na webu.
- Fotky: 10 z Unsplash (autoři v img/credits-unsplash.txt), žádná se nepoužívá dvakrát. Fotky klienta nebyly nalezeny.
- Efekty: hero slideshow (5 s), reveal při scrollu, rozdělený nadpis, marquee, parallax, lightbox galerie, sticky CTA na mobilu.
- Formulář poptávky: po odeslání potvrzení "Děkujeme, ozveme se".
- noindex, JSON-LD HairSalon, jeden H1 s oborem a městem.

## Kolo 3 (21.12.2026, Web Builder, oprava stopek z QA kola 2)
- Odstraněn AI patos v hero ("v klidu") a nepodložený přívlastek "moderní".
- Telefon +420 776 197 740 (zdroj cz.revieweuro.com) v hero, kontaktu a patičce, WhatsApp odkaz a plovoucí lišta na mobilu. Číslo +420 605 461 014 z Airtable nepoužito.
- Facebook ikona s odkazem v kontaktu a patičce (dossier, ověřeno jen jako adresářový zápis, stránku nešlo načíst).
- Rozbitá fotka (prázdný src) vyřazena z galerie, všech 10 souborů v img/ se načítá (HTTP 200).
- FAQ viditelně v HTML + JSON-LD FAQPage. Mapa bez iframe (tlačítko Otevřít v Mapách).
- Recenze se nevymýšlejí (RECENZE: NENALEZENY). Otevírací doba a ceny nejsou ověřeny, sekce vynechány.
- Otevřené: Adam ověří telefon; WhatsApp a formulář jsou zatím bez napojení na server (potvrzení v UI).
- Automatická brána qa_check.py se v tomto běhu nespustila (chybí python playwright). Kontrola proběhla ručně headless Chromium: bez přetečení na mobilu, bez rozbitých obrázků, bez JS chyb.

## Kolo 4 (22.12.2026, Web Builder, přestavba od nuly podle dossieru 21.12.)
- Postaveno znovu v repu, starý index.html nahrazen. Podle dossieru: Status feedback (21.12.), staré demo se nepoužívá.
- Telefon na web nedán: dossier žádá ověření od Adama (dvě různá čísla v zdrojích). Kontakt je přes formulář a mapu.
- Formulář je v demu jen s potvrzením "Děkujeme, ozveme se" v prohlížeči. Data se neodesílají na server, dokud Adam nerozhodne o napojení.
- Recenze a otevírací doba nejsou ověřené, sekce vynechány (RECENZE: NENALEZENY). Ceny vynechány. Instagram nezobrazen (nenalezen).
- Facebook ikona v hlavičce a patičce s URL z dossieru (ověřeno jen v adresářích, stránka se nenačetla).
- Fotky: 13 z Unsplash přes API, každá použitá jen jednou, autoři v img/credits-unsplash.txt. Fotky klienta nebyly nalezeny.
- Efekty: hero fotoslideshow s pomalým přiblížením, rozdělený nadpis, marquee, parallax pás, reveal při scrollu, hover u karet, tlačítek, galerie a menu, sticky CTA na mobilu, prefers-reduced-motion.
- Titulek, meta description, JSON-LD HairSalon s adresou, noindex.
