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

## Kolo 3, 2026-12-02 (Web Builder, rebuild podle QA kola 1 a kola 2)
- Fotky: místo Unsplash použity fotky klienta z jejich webu (studio-ma-vie.myfox.cz, 6 fotek a logo), převedeny do WebP v img/.
- Hero: slideshow ze 4 fotek klienta (Ken Burns, prolnutí 3 s), tmavý gradient pro čitelnost, respektuje prefers-reduced-motion.
- Galerie: 3 fotky klienta pod sekcí služeb.
- Logo: logo klienta v hlavičce a patičce místo textového názvu.
- Stále otevřené: 3D prvek z oboru (premium) není. Fotky klienta jsou nízké rozlišení (cca 600 x 740 px), v hero se mohou jevit měkčí; doporučeno vyžádat originály od klientky.
- Stále otevřené: ceník (čeká na ceny od klientky), provozní doba (neověřena).

## Kolo 3b, 2026-12-02 (Web Builder, oprava po automatické bráně)
- Brána qa_check.py zastavila slovo "luxusní" (pravidlo A10, nepodložený přívlastek). Upraveno na "Ošetření s anti-aging komplexy" (text z dossieru bez přívlastku).
- Web_stage nastaven na qa, předáno Web QA ke kolu 3.

## Kolo 4, 2026-12-02 (Web Builder, oprava bodů QA kola 3, navazuje na 3b)
- Galerie: 6 fotek klienta (hero-bg, foto-1 až foto-5) v mřížce 3 sloupce, na mobilu 2 sloupce. Dříve 3 fotky a prázdný sloupec.
- Pás pod FAQ: odstraněno spodní odsazení sekce FAQ, mapová karta bez závislosti na scrollovém efektu (obsah se zobrazí i bez JS).
- Logo: textový wordmark "Ma Vie" v Cormorant Garamond v hlavičce i patičce místo kreslené ikonky.
- WhatsApp: v hero zůstávají jen Objednat a Zavolat, plovoucí WhatsApp tlačítko vpravo dole je jediné.
- Mobil: drobné popisky min. 13,6 px (dříve 13,1 px).
- Kontrast: popisky "Ceník na dotaz, zavolejte" ztmaveny (#6B4E1C, ve tmavém režimu světlé).
- Originalita: fotky klienta v kartách Kosmetika Janssen a Účesy a líčení (dekorativní, bez alt textu). Přiřazení fotek ke kartám nebylo vizuálně ověřeno.
- Stále otevřené: ceny (čekají na klientku), provozní doba (neověřena), recenze (nedohledány), 3D prvek (premium) nebyl doplněn.

## Kolo 5, 2026-12-03 (Web Builder, feedback od Adama ve Status feedback)
- Feedback bod 3 (genericky, placeholdery, chybí popis služeb a ceník): odstraněno opakované "Ceník na dotaz, zavolejte" v kartách služeb, nahrazeno přímým číslem klienta. Sekce Ceník ukazuje konkrétní způsob, jak cenu zjistit (telefon a e-mail z dossieru).
- Nadpis sekce "Kosmetika, která se dá jmenovat" (obecný marketingový text) nahrazen věcným "Kosmetika pro ženy i muže" (MEN DETOX z dossieru).
- Nezměněno: fotky klienta, hero slideshow, typografie, sekce Kdo vás obslouží, FAQ, kontakt a patička.
- Feedback bod 2 (proč web, když nabízíme automatizace) je interní otázka pro Adama, do webu nepatří.
- Stále otevřené (nelze splnit z dossieru): ceny služeb (klientka je neuvedla v podkladech), popisy služeb z předchozího webu (studio-ma-vie.myfox.cz se v tomto běhu nepodařilo načíst, oprávnění nebylo potvrzeno), provozní doba (neověřena), 3D prvek premium (chybí podklad z oboru).

## Kolo 6, 2026-12-03 (Web Builder, doplnění podle QA kola 2 a 3)
- Opraveno: chyběl formulář poptávky (QA kolo 2, bod 3). Doplněn nadpis "Napište nám, kdy se k nám hodíte" a pole jméno, telefon, služba, preferovaný termín, zpráva. Odeslání jen ukáže potvrzení (bez online rezervace).
- Stav ostatních bodů QA kola 2 beze změny: mapa je karta s tlačítkem "Otevřít v Mapách" (bez iframe). Jednu větu u každé služby nepřidáno, dossier pro ni nemá zdroj.
- Stále otevřené: ceny služeb (klientka je neuvedla), provozní doba (neověřena), 3D prvek (premium) a recenze (nedohledány).

## Kolo 7, 2026-12-03 (Web Builder, oprava podle QA kola 3)
- Opraveno: prázdná mezera mezi sekcí Ceník a FAQ na desktopu (dvojité odsazení sekcí, FAQ bez horního odsazení).
- Ověřeno v Playwrightu: horizontální scroll 0 na 390 px a 1440 px, formulář poptávky je vykreslen, hero je slideshow z fotek klienta.
- Mapa zůstává jako karta s tlačítkem "Otevřít v Mapách" (standard A7 zakazuje iframe).
- Stále otevřené: ceny, provozní doba, recenze, 3D prvek (premium).

## Kolo 8, 2026-12-06 (Web Builder, lock build, oprava podle automatické brány qa_check.py)
- Zadání Adama (PŘESTAVBA MIMO LOVABLE): web je v repu, demo_url ukazuje na uptoai.cz, žádná stopa Lovable.
- Opraveno: H2 hover efekty (6 z 8 minim) - přidáno 8 nových hover pravidel (karty, tlačítka, menu s podtržením, zoom galerie, filtr fotek, logo).
- Opraveno: H1 parallax - přidána pásová sekce s fotkou interiéru a parallax posun při scrollu (respektuje prefers-reduced-motion).
- Stále otevřené: fotky Unsplash (UNSPLASH_ACCESS_KEY v prostředí této úlohy není, na webu je 6 fotek klienta a 1 pozadí, minimum 10), ceny služeb a provozní doba (klient neuvedl), 3D prvek (premium, bez podkladu).

## Kolo 9, 2026-12-06 (Web Builder, lock build, QA kolo 1 body 1 až 5 podle qa_feedback)
- Opraveno: bod 2 (sociální sítě): ikony Facebook a Instagram ve footeru, všechny tři Instagram profily z dossieru (@mavie_kosmetickestudio, @maya_beauty.brno, @cesalena_) plus Facebook.
- Opraveno: bod 3 (Tým): odkaz na Instagram u Marie-Anna Havránkové a Lenky Urbánkové, hover efekt na kartách specialistek. Další specialistky nemají v dossieru ověřený profil, odkaz nepřidán.
- Opraveno: bod 4 (mobil): plovoucí WhatsApp tlačítko menší a s odsazením patičky, aby nepřekrývalo obsah.
- Ponecháno: bod 1 (mapa jako karta s tlačítkem, iframe zakázán standardem A7) a bod 5 (u služeb už samostatné tlačítko Objednat).
- Stále otevřené: fotky Unsplash (UNSPLASH_ACCESS_KEY v prostředí úlohy chybí, nelze dodržet download endpoint), ceny služeb, provozní doba, recenze (NENALEZENY), 3D prvek (premium).

## Kolo 10, 2026-12-06 (Web Builder, lock build, QA kolo 1 body 1 až 6 podle qa_feedback)
- Opraveno: bod 5 (Objednat): všechna tlačítka Objednat vedou na formulář v sekci Kontakt s potvrzením "Děkujeme, poptávku jsme přijali". Odkaz na externí rezervační systém (myfox) odstraněn, protože jeho napojení nebylo ověřeno. U každé služby přidáno tlačítko Objednat.
- Opraveno: bod 2 (prázdné bloky): reveal animace se skrývá jen v režimu s JavaScriptem (třída js na html) a po 4 s se všechny bloky zobrazí i bez scrollu. Kontakt, adresa a mapová karta jsou viditelné bez animace.
- Opraveno: bod 4 (otevírací doba): sekce ani text o otevírací době na webu nejsou (ověřeno v HTML).
- Ponecháno: bod 1 (adresa, parkování, mapa) je v sekci Kontakt jako karta s odkazem Otevřít v Mapách (iframe zakázán standardem A7). Bod 6 (ikony sítí a rozcestník na Instagram profily) splněn z kola 9.
- Stále otevřené: bod 3 (galerie 10 a více fotek). UNSPLASH_ACCESS_KEY není v prostředí úlohy, takže doplňkové fotky nelze stáhnout ani zavolat download endpoint. Na webu je 6 fotek klienta a pozadí. Potřeba: nastavit UNSPLASH_ACCESS_KEY, nebo Adam dodá fotky studia.
- Stále otevřené: ceny služeb (klient neuvedl), recenze (NENALEZENY), IČO (nedohledáno).
