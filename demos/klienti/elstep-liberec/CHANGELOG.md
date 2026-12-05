# Changelog

## Kolo 0 (Web Builder, 5. 12. 2026)
- Nový web v repu demos/klienti/elstep-liberec/ místo Lovable (zadání Adama 5.12.2026). Stará demo_url na lovable.app se nahrazuje.
- Tier standard. Jednostránková prodejní stránka: hero s pomalým pohybem pozadí, pás oborů, 5 služeb s kartami, parallax pás s telefonem, O firmě, galerie 8 fotek s lightboxem, kontakt a poptávka, patička.
- Data jen z dossieru: telefon, e-mail, adresa, majitel, IČO, obory. Bez cen, otevírací doby a recenzí (v podkladech nejsou, sekce recenzí se vynechala).
- Fotky: 14 ilustračních fotek z Unsplash (klient žádné fotky ani logo nemá), každá použita jednou, WebP 1400 px. Atribuce v patičce.
- Logo: typografický wordmark (logo klienta nenalezeno).
- Animace: reveal při scrollu, parallax, počítadla, marquee, pohyb hero. Hover u tlačítek, karet, galerie, odkazů, WhatsApp. Respektuje prefers-reduced-motion.
- WhatsApp plovoucí tlačítko (mobilní číslo 724 024 861).
- Poptávka přes mailto s předvyplněným textem (bez backendu), potvrzovací obrazovka.
- noindex, JSON-LD Electrician.
- Známé mezery: download_location z Unsplash API nebylo možné zavolat (v prostředí chybí UNSPLASH_ACCESS_KEY). Fotky byly vzaty z výsledků vyhledávání Unsplash.
