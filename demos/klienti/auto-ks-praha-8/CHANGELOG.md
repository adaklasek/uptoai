# CHANGELOG: Auto-K.S. (Praha 8, Libeň)

## Kolo 1 (2026-12-02), Web Builder
- Postaveno jednostránkové demo podle dossieru (testovací lead, tier standard).
- Obsah jen z dossieru: obor, adresa, telefon, služby bez cen ("Ceník na dotaz telefonicky").
- Otevírací doba se nezobrazuje (v dossieru nenalezena). Recenze a IČO se neuvádějí.
- Fotky: žádné v dossieru ověřené a Unsplash klíč v prostředí chybí, proto web zatím bez fotek. Pravidlo 6 fotek nesplněno, čeká na doplnění (QA to uvede jako výhradu).
- Fonty Barlow Condensed a Inter, neutrální tmavá paleta s jednou akcentovou barvou.
- WhatsApp tlačítko na mobilní číslo z dossieru, sociální síť Facebook z dossieru.
- noindex, JSON-LD AutoRepair, llms.txt.

## Kolo 3 (2026-12-02), Web Builder (rebuild, předchozí kolo QA 2: skóre 4/10)
- Doplněn kontaktní formulář (jméno, telefon, značka a model, služba, popis závady, odeslat). Formulář nic neodesílá, po odeslání ukáže potvrzení. Napojení na e-mail nebo Formspree je TODO před předáním klientovi.
- Doplněn JSON-LD FAQPage (3 otázky: kde jste, jak se objednat, ceník na dotaz) a stejné otázky jsou viditelně v sekci Časté dotazy.
- Bez online objednávky s výběrem termínu, jen poptávka a telefonický termín.
- NESPLNĚNO: fotky. Chybí UNSPLASH_ACCESS_KEY v prostředí, takže hero slideshow (min 3 fotky) a galerie (min 6 fotek) nejsou. Stopky QA B0 hero a A5 fotky zůstávají. Po doplnění klíče Builder doplní fotky z dotazů z QA kola 2.
- Telefon +420 773 776 138 je z pole Airtable, dossier uvádí, že na veřejném zdroji nebyl nalezen (testovací lead). Ověřit před dalším během.
- Stav: web_stage = blokovano, QA nespuštěna, qa_round zůstává 2 (poslední kolo si nechává na opravu fotek).
