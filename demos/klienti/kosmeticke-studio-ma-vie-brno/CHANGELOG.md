# Changelog: Kosmetické studio Ma Vie

## Kolo 1, 2026-12-02 (Web Builder, předání z Researcheru)
- Přepracování podle feedbacku Adama: bez placeholderů, služby popsané, bez vymyšlených cen.
- Rezervace: tlačítko Objednat vede na https://studio-ma-vie.myfox.cz/ (rezervační systém je z jejich webu, URL se generuje dynamicky).
- Otevírací doba: na webu je nadpis Provozní doba, hodiny chybí. Nezobrazeno.
- Fotky: žádné ověřené fotky klienta, Unsplash API klíč v běhu chybí. Web je typografický. Doplnit fotky studia a prací.
- 3D prvek a scroll efekty (premium): zatím nejsou. Doplnit po dodání fotek.
- Instagram @mavie_kosmetickestudio: odkaz nenačten, uveden jen handle. Ověřit URL.
- Barvy: vlastní paleta v duchu beauty (rose, zlatá), ne převzatá z webu klienta.

## Kolo 2, 2026-12-02 (Web Builder, rebuild podle QA kola 1)
- Opraveno: WhatsApp (plovoucí tlačítko vpravo dole a tlačítka v hero a kontaktu) na wa.me/420737157006.
- Opraveno: sociální sítě z dossieru (Instagram maya_beauty.brno a Facebook) jsou v patičce. Účet @mavie_kosmetickestudio do patičky nedán (kosmetika Janssen, dle dossieru).
- Opraveno: sekce FAQ (4 otázky z dossieru) a JSON-LD FAQPage.
- Opraveno: texty menší než 13 px (eyebrow, popisky mapy) zvětšeny na 13,1 px.
- Opraveno: karty služeb mají "Ceník na dotaz, zavolejte" místo "Cena na dotaz".
- Provozní doba zůstává nezobrazena (dosud neověřena).
- Stále otevřené: 0 fotek. UNSPLASH_ACCESS_KEY v prostředí chybí, image API nelze přes allowlist vyhledat. Web proto nepředán QA, web_stage zůstává rebuild.
- Stále otevřené: premium efekty (slideshow hero, 3D prvek) čekají na fotky. Zůstává jemný fade-in při scrollu.
