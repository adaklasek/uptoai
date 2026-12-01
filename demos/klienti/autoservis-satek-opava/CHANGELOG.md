# Changelog

## Kolo 0 (první verze, Web Builder 1. 12. 2026)
- Landing page podle dossieru (tier standard): hero slideshow, 8 služeb, Proč k nám, O firmě, Kde nás najdete, objednávkový formulář (e-mail nebo WhatsApp, potvrzovací obrazovka), FAQ, patička
- Klient nemá žádné fotky kromě loga, použity ilustrační fotky z Pexels (atribuce v patičce, v textu se netvrdí, že jde o dílnu pana Sátka)
- Logo překresleno jako typografický wordmark v barvách původního loga (AUTO / S-ERVIS-ATEK v rámečku)
- Živý indikátor otevírací doby (čas Europe/Prague, polední přestávka 12:00-12:45)
- Bez recenzí a cen (dossier je nemá), bez 3D prvku (standard tier, doporučené)

## Kolo 1 (přepracování podle QA, Web Builder 1. 12. 2026)
1. WhatsApp bublina se na mobilu nezobrazuje vůbec (jen zelené tlačítko), na desktopu dál po 6 s; nepřekrývá text ani CTA.
2. Mobil: hero má 104 px horní odsazení a logo v hlavičce je menší, eyebrow se už nelepí na logo.
3. Proč k nám: fotka skladu nahrazena fotkou mechanika pod autem v menší dílně (Pexels 32152037, teplý tón). Soubory dilna-*.webp odstraněny.
4. O firmě: levý sloupec doplněn velkým citátem "Když auto trochu neposlouchá" (formulace ze starého webu).
5. Karta Otevřeno a výchozí text indikátoru: Po-Pá 7:00-12:00, 12:45-16:00 (s polední přestávkou), meta description taky.
6. Kde nás najdete: vložená Google mapa (iframe, Palhanecká 16, loading=lazy, mobil 260 px) s tlačítkem do Google Map přes mapu jako zálohou.
7. Pruh pod hero: adresa nahrazena "STK, skla i pojistka na jednom místě"; v Proč k nám velké číslo "od 2012".
8. Fotky barevně sjednoceny: jednotný teplý filtr a červenohnědý overlay na všech fotkách, karta Pneuservis má silnější oteplení.
Zachováno: hero nadpis, živý indikátor otevírací doby, formulář s volbou služeb a odesláním e-mailem nebo přes WhatsApp.
Pozn.: skill A7 mapu jako iframe nedoporučuje, QA ji v kole 1 výslovně požaduje, proto iframe + záložní tlačítko.
