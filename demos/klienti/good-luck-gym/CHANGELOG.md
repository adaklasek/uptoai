# Changelog: Good Luck Gym

## Oprava podle QA (qa_round 3), 2026-12-21 (Web Builder)
- Obrázky: všech 17 fotek a logo jsou v repu jako WebP a vrací HTTP 200 na živé adrese (stopka z kola 2 byla ze starého stavu).
- Desktop: prázdné bloky (rozvrh, ceník, trenéři, galerie, recenze, kontakt) se zobrazí i bez scrollu. Reveal observer má nižší práh a pojistku: po 5 s se zbylé bloky odkryjí.

## Oprava podle QA (qa_round 2), 2026-12-06 (Web Builder)
- Pavel Hvězda: fotka z jeho profilu na goodluckgym.com (img/pavel-hvezda.webp), karta už není prázdná.
- Mapová karta v kontaktu: overlay ztmavený na 60 % nahoře, text a tlačítko čitelné.
- Mobil: tečky slideshow v hero posunuté nad plovoucí WhatsApp tlačítko.
- Parallax: fotky v hero se posouvají pomaleji než text při scrollu (respektuje prefers-reduced-motion).
- Hero slideshow ze tří fotek přepíná po 5 s (ověřeno v kódu, interval 5000 ms).
- Recenze zůstávají nahrazené odkazy na profily (dossier: recenze nenalezeny).


## Kolo 1, 2026-12-06 (Web Builder, předání z Researcheru, přestavba mimo Lovable)
- Nový web v repu, starý demo na lovable.app se nepoužívá.
- Fotky: 17 fotek klienta z goodluckgym.com (převedeny do WebP), logo klienta v hlavičce a patičce. Unsplash se nepoužil, protože klíč v prostředí úlohy chybí.
- Hero: slideshow ze 3 fotek klienta, přepnutí po 5 s, pomalý zoom.
- Ceník, rozvrh a trenéři podle dossieru. Ceny jsou v Kč vč. DPH, přepínač Běžná cena / Student.
- Recenze: nenalezeny (dossier). Místo recenzí jsou odkazy na profily Facebook, Instagram a YouTube. Žádné hodnocení se nevymýšlí.
- Formulář zkušebního tréninku: po odeslání ukáže potvrzení "Děkujeme, ozveme se". Formulář zatím nepředává data nikam, napojení na e-mail nebo CRM je otevřené.
- Otevřené: Pavel Hvězda nemá fotku (fotka se nepodařila stáhnout). Počet fotek a efekty odpovídají standardu H.
