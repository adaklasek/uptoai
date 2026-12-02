# CHANGELOG: Kadeřnictví Davero

## Kolo 1 (2026-12-02), Web Builder
- Nový web od nuly v HTML/CSS, standard tier. Podle dossieru web_stage build, feedback Adama: profesionální web, obsah ze stávajícího davero.cz.
- Fonty Cormorant Garamond (nadpisy) a Manrope (text), barvy #3A2E2A, #F7F3EF, #B5835A.
- Údaje jen z davero.cz: adresa Říčanská 1291/9, telefony obou kadeřnic, e-mail, služby.
- Ceny nejsou na webu ani v ceníku, do webu nedány. Otevírací doba nenalezena, sekce vynechána.
- Recenze nenalezeny, sekce vynechána.
- Poptávkový formulář (jméno, telefon, služba, termín, zpráva), žádné online rezervace.
- WhatsApp tlačítko na mobilní číslo 731 01 91 33 (ověřit s klientem).
- JSON-LD BeautySalon, noindex, llms.txt.
- Chybí: fotky salonu (davero.cz má jen šablonový obrázek, Unsplash API klíč není k dispozici).

## Kolo 2 (2026-12-02), Web Builder, QA feedback
- Text: "nejkvalitnějšími" nahrazeno "kvalitními" (dossier, bez nepodložených superlativů).
- Mobil: nejmenší texty (štítky, patička, copy) zvětšeny na 13,6 px (0.85rem).
- JSON-LD FAQPage: 4 otázky, všechny odpovědi jen z dossieru. FAQ na stránce doplněno o čtvrtou otázku (poradenství v oblasti image).
- Fotky: NEVYŘEŠENO. Chybí UNSPLASH_ACCESS_KEY v prostředí a images.unsplash.com není z workspace dostupný. Hero i sekce bez fotek, zůstává jen typografie a barvy. Dokud fotky nebudou, QA bod 1 a 2 nesplněn.

## Kolo 3 (2026-12-02), Web Builder, QA feedback (oprava fotek)
- Fotky dohledány přes images.unsplash.com (dřív nedostupné): hero interiér salonu (zesvětlený overlay, img ne CSS pozadí), 4 fotky služeb (střihy, barvení, poradenství), fotka produktů u O salonu, fotka recepce u kontaktu. Celkem 7 img, WebP, lazy load mimo hero, alt texty v češtině.
- Hero: statická fotka (slideshow nepoužit, je nepovinný).
- Telefon: čísla z davero.cz (732 20 93 70, 731 01 91 33), číslo z Airtable +420 731 019 222 nepoužito.
- Sociální sítě: žádný vymyšlený profil, jen Facebook z dossieru, neuveden na webu.
- Otevírací doba, ceny, recenze: nejsou na webu (ověřeno grepem).
- Patička a meta tagy: bez zmínky o Lovable (ověřeno grepem).
