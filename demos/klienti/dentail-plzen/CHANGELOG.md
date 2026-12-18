# CHANGELOG dentail-plzen

## 2026-12-18, kolo 1 (Web Builder, stavba od nuly)
- Nový jednostránkový web podle DOSSIER.md (kurzy.cz, obchodní rejstřík). Žádné ceny, recenze ani otevírací doba, protože nebyly dohledány.
- Šablona oboru zubař v registru zatím schválená není. Stavěno podle skillu demo-web-standards, bez vzoru.
- Hero slideshow z 3 fotografií, 11 fotek celkem (Unsplash, atribuce v patičce), parallax pás, galerie 8 fotek, reveal při scrollu, hover pravidla na tlačítkách, kartách, fotkách a ikonách.
- Sekce recenzí vynechána: dossier uvádí RECENZE: NENALEZENY.
- Online rezervace ani kontaktní formulář nejsou: dossier uvádí objednání telefonem a e-mailem, formulář bez odesílání by byl falešný.
- Doplnit od klienta: fotky provozovny a týmu, ceník, otevírací dobu, sociální sítě, pokud existují.

## 2026-12-18, kolo 1 přepracování (Web Builder, QA 4/10)
- WhatsApp tlačítko (wa.me/420739335738) v hlavičce a jako plovoucí tlačítko vpravo dole (skryté v hlavičce pod 720 px).
- FAQPage JSON-LD se 4 otázkami, jen odpovědi z dossieru a z viditelné sekce FAQ.
- Sekce recenzí nebyla, dossier uvádí RECENZE: NENALEZENY. Místo ní je sekce "Proč k nám" z dossieru, menu přejmenováno na "Proč k nám".
- Sociální ikony: žádné nejsou. Ikona e-mailu v hlavičce přejmenovaná třída social na ico-btn, aby neměla sociální význam.
- Otevřeno: publikace na uptoai.cz vyžaduje merge do main (GitHub Pages). Dokud není na main, adresa demo_url nevrací 200.
