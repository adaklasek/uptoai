# CHANGELOG: Auto-K.S. (Praha 8, Libeň)

## Kolo 2 (2026-12-02), Web Builder, přepracování podle QA kola 1 (skóre 4/10)
- Kontaktní formulář (jméno, telefon, značka a model, popis závady). Nadpis "Napište, co auto dělá. Ozveme se a domluvíme termín." Text říká, že nejde o online rezervaci. Formulář je v demu jen vizuální (potvrzení bez odeslání).
- WhatsApp: plovoucí tlačítko na +420 773 776 138 (wa.me), puls, bublina po 6 s, zavřitelná.
- Facebook (https://www.facebook.com/autokscz/) v patičce a v JSON-LD sameAs.
- JSON-LD FAQPage: 3 otázky (Kde jste, Jak se objednat, Kolik stojí oprava), AutoRepair, Service.
- Reveal karet služeb při scrollu, s fallbackem pro prefers-reduced-motion a bez JS.
- Mapa jako odkaz "Otevřít v Mapách" (bez iframe).

## Nesplněno (výhrada pro QA)
- Fotky: 0 ověřených fotek klienta. Unsplash API klíč (UNSPLASH_ACCESS_KEY) v prostředí chybí a přímé stahování fotek z Unsplash z úlohy není dostupné. Hero proto zůstává typografické, bez slideshow. Pravidlo 6 fotek není splněno.
- Recenze, IČO a otevírací doba: v dossieru nejsou, nezobrazují se.
