# Changelog: Studio Capilli (Brno-Žebětín)

## Kolo 1, 2026-12-02
- První stavba z dossieru (web-researcher, 2026-11-24).
- Fotky: žádné ověřené fotky klienta, Unsplash API klíč v běhu chybí. Web je zatím typografický, bez fotek. Doplnit po dodání fotek salonu.
- Logo: nenalezeno, použit textový wordmark.
- Ceny, otevírací doba, e-mail, IČO, sociální sítě: v dossieru nejsou, na webu nejsou.

## Kolo 2, 2026-12-02 (oprava podle QA kola 1, skóre 4/10)
- Hero: CSS slideshow se 3 ilustračními fotkami salonu (hero-1 až hero-3). QA bod 1.
- Služby: každá karta má vlastní fotku (barvení, svatební účes, prodlužování, poradenství), kosmetika má vlastní fotku. QA bod 2.
- Sekce O salonu, Tým, Kontakt mají také fotku, aby každá sekce měla aspoň jednu.
- Strukturovaná data: přidán JSON-LD FAQPage se třemi otázkami (kde najdu salon, jak se objednat, kolik služby stojí). Stejné otázky jsou viditelně v sekci Časté dotazy. QA bod 3.
- Mobil: nejmenší text je 13,6 px (dříve 12,5 až 12,8 px u eyebrow, mini a map-card k). QA bod 4.
- Sociální sítě: nic nenalezeno, nic na webu. QA bod 5.
- Údaje jen z dossieru: telefon +420 722 082 332, adresa Bartolomějská 845/31, 641 00 Brno-Žebětín. E-mail není. Ceny jen "Ceník na dotaz telefonicky". QA bod 6.
- Poznámka k fotkám: jsou to obecné ilustrační fotky z Unsplash (portrét salonu a účesů), ne fotky tohoto salonu. Uvedeno v patičce. Až klient pošle vlastní fotky, nahradit.
- Složka img/ obsahuje 8 WebP souborů (max 1200 px).
