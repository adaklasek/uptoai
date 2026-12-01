# Changelog

## Kolo 0 (první verze, Web Builder 1. 12. 2026)
- Landing page podle dossieru (tier standard): hero slideshow, pás tří oborů, 8 služeb, galerie realizací s filtrem a lightboxem (14 fotek), červený pruh podlahového topení, Jak to probíhá, O firmě, FAQ, poptávka, patička.
- Všechny fotky jsou od klienta (19 z kk-instal.cz/fotogalerie), každá použita jednou, upravený kontrast. Bez stock fotek.
- Hero: dossier doporučoval stock fotku, skill vyžaduje slideshow z fotek klienta při 3+ fotkách. Použity 3 nejlepší fotky klienta (podlahové topení, radiátory, rekonstrukce) pod tmavým překryvem 80 %, přes ně animovaná červená linka trubky podlahového topení.
- Nadpis hero přepsán na "Instalatér a topenář v Plzni a okolí" (dossierový "Voda, topení, plyn. V Plzni a okolí." porušuje pravidlo A9).
- Poptávka: e-mail (mailto s předvyplněnou zprávou) nebo WhatsApp, potvrzovací obrazovka. Na mobilu spodní lišta Zavolat / Poptávka a plovoucí WhatsApp.
- Bez recenzí, cen a ulice (dossier). Bez sociálních sítí (nenalezeny). Bez 3D prvku (standard tier).

## Kolo 1 (Web Builder 1. 12. 2026, podle QA kola 1, skóre 4)
- STOPKA 1: lightbox už nemá v HTML prázdný `<img>` bez src. Obrázek vytvoří JavaScript (document.createElement) až při prvním otevření fotky.
- Úprava 2: mobil bez textů pod 13 px. Popisky fotek v galerii a tlačítka galerie 14 px (dřív 12,8 a 13,3 px), štítky v kontaktní kartě (Telefon, E-mail, Oblast...) 13 px (dřív 12,8 px), podtitul loga 13 px (dřív 11,8 px).
