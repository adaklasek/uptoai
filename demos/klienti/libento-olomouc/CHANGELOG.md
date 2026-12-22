# Changelog: Libento Olomouc

## Kolo 1, 16.12.2026, Web Builder
- Premium tier, přestavba (podle dossieru, web_tier premium). Nový web v repu, ne v Lovable.
- Zdroj obsahu: libento.cz (výkony, ceník, tým, recenze z reference kliniky, fotky ordinace z WordPress uploads). Fotky stažené do img/, všechny z webu kliniky.
- Hero slideshow (3 fotky, přepínání po 5 s, Ken Burns), scroll reveal, hover na kartách, parallax, počítadla, marquee, galerie 8 fotek.
- Rezervační formulář s výběrem výkonu, termínu a potvrzením "Děkujeme, ozveme se". Odesílá přes mailto na recepce@libento.cz (bez backendu). Pozor: formulář potřebuje ověřit proti reálné poště.
- WhatsApp tlačítko na +420 605 537 821 s bublinou po 6 s.
- Patička: adresa, IČO, Facebook a Instagram, tlačítko Otevřít v Mapách (bez iframe mapy).
- JSON-LD Dentist, noindex.
- Otevírací doba se na webu nenašla, sekce záměrně chybí. Doplnit po ověření od kliniky.
- Týmové avatary jsou iniciály (portréty z webu nebyly stažené).
- Barevná paleta je návrh Builderu (nebyla dohledána z loga), fonty Fraunces a Source Sans 3.

## Kolo 2 (rebuild po QA skóre 4), 18.12.2026, Web Builder
- Odstraněn emoji ★ v hero odznaku, nahrazen textem "5,0 / 5" (stopka A1).
- Sekce recenzí: tři doslovné citace z reference kliniky a odkaz na Facebook (stopka H5). Ověřeno, že jsou v HTML.
- Přidáno FAQPage JSON-LD ke čtyřem otázkám z FAQ (cena vyšetření, platba, děti, objednání).
- Otevírací doba doplněna podle libento.cz/kontakt: Po–Čt 7:30–20:00, Pá 7:30–16:00, so–ne zavřeno. Je v sekci Objednání i v patičce.
- Dossier v Airtable zatím říká "otevírací doba nenalezena", web už ji má ze zdroje. Dossier doplnit při další úpravě.

## Kolo 3 (oprava po QA skóre 4, 22.12.2026, Web Builder)
- Recenze: tři citace jsou nově `<blockquote class="quote">` místo `<div>`. QA (qa_check.py, H5) počítal karty jen u blockquote nebo tříd review/recenze/testimonial, takže viděl 1 kartu (sekce `reviews` a `.more`). Texty citací beze změny, Facebook odkaz beze změny.
- Kolo 3 nevedlo k dalším změnám: nadpis hero a CTA zůstaly.
