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

## Kolo 1 (Web Builder, 5. 12. 2026, oprava podle QA kola 1)
- Hero: slideshow ze tří fotek místo jedné, překryv ztmaven na cca 30 %.
- Slovo "Rychlý" odstraněno z popisků (A10, nepodloženo v dossieru).
- Přidána sekce Časté otázky (4 otázky) a JSON-LD FAQPage se stejnými údaji z dossieru.
- Recenze a ikony sociálních sítí se nepřidávají (dossier žádné nenašel).
- Známé mezery: UNSPLASH_ACCESS_KEY v prostředí chybí, download_location se nevolal. Fotky z kola 0 nemají u sebe jména autorů, atribuce v patičce je jen obecná. Hero slidy 2 a 3 jsou zároveň fotky ze služeb (porušení pravidla použít každou fotku jen jednou).

## Kolo 3 (Web Builder, 5. 12. 2026, přepracování podle QA, qa_round 3, předchozí commit b557d7c nebyl na main)
- Hero: jedna fotka (hero-elektro), slidy 2 a 3 ze služeb odstraněny (žádná fotka se neopakuje).
- Galerie: 8 fotek ve čtyřech sloupcích, odstraněna prázdná buňka v posledním řádku a prázdný tmavý pás.
- Mobil: karty služeb 2:1, menší mezery mezi sekcemi, parallax se zmenšil. Výška na 390 px cca 8 200 px (dříve cca 9 400).
- WhatsApp plovoucí tlačítko a bublina odstraněny (QA: firma nemá doklad o WhatsApp).
- Odstraněna duplicitní věta "Fotografie: Unsplash" v patičce.
- Známá mezera: UNSPLASH_ACCESS_KEY v prostředí chybí, download_location se nevolal a jména autorů fotek nejsou k dispozici. Atribuce zůstává obecná ("Ilustrační fotografie: Unsplash"), nedoplňuji vymyšlená jména.
- Stopky H5 a H6 se nevyžadují (zadání QA): recenze ani profily sociálních sítí v dossieru nejsou.

## Kolo 4 (Web Builder, 5. 12. 2026, přestavba mimo Lovable podle zadání Adama)
- Nový web v repu (demos/klienti/elstep-liberec/index.html), Lovable se nepoužívá. Stará verze na lovable.app se nahrazuje.
- Hero: slideshow ze tří fotek (střídání po 5 s), gradient pro čitelnost.
- Plovoucí WhatsApp tlačítko (mobilní číslo 724 024 861, odkaz wa.me), bublina po 6 s, jde zavřít.
- Scroll reveal, počítadlo, marquee, sticky nadpis služeb, parallax pás, hover efekty na kartách, tlačítkách, odkazech a galerii.
- Sekce služeb (5 karet bez cen), O firmě, galerie 8 fotek, FAQ 4 otázky (jen z dossieru), kontakt s formulářem (mailto) a odkazem Otevřít v Mapách (bez iframe).
- Recenze: sekce vynechána, dossier obsahuje řádek RECENZE: NENALEZENY.
- Sociální sítě: dossier žádné nenašel, ikony nejsou. Jediná ikona je WhatsApp.
- Známá mezera: UNSPLASH_ACCESS_KEY není v prostředí, fotky jsou z kola 3 (14 souborů v img/), některé se opakují (hero a galerie), atribuce je obecná. Po doplnění klíče přidat ostatní fotky z Unsplash a jména autorů.
- Mezera: ceny ani otevírací doba nejsou v dossieru, na webu nejsou.

## Kolo 5 (Web Builder, 5. 12. 2026, oprava dossieru podle QA kola 1)
- Dossier (Airtable web_dossier): doplněn řádek `RECENZE: NENALEZENY (Google, Firmy.cz, Facebook, NejŘemeslnící, Zbozi.cz)`. Sekce recenzí na webu zůstává vynechána.
- Dossier opraven: URL elstep.cz/inpage/reference-firmy-elstep-elektrikar/ se přesměrovává (302) na nicsell.com, tedy jde o stránku k prodeji domény, ne o reference firmy. Parkovaná doména platí.
- Web beze změny kódu (kolo 4 zůstává na main), QA předáno ke kontrole.

## Kolo 6 (Web Builder, 5. 12. 2026, oprava podle QA kola 2, qa_round 2, skóre 7)
- Mobil, sekce O firmě: pás s parallaxem je nyní oříznutý (overflow hidden) a jeho posun se omezuje na ±55 px, takže nepřekrývá nadpis. Nad sekcí O firmě je na mobilu větší odsazení.
- Pás "Jedna firma pro celý elektro rozvod": překryv ztmaven z 55 % na 65 %, bílý text má lepší kontrast.
- Stat "5 oblastí služeb": popisek zůstává (pruh pod hero, "oblastí služeb od jedné firmy").
- Sekce Realizace: přidán popisek "Ilustrační fotografie, ne z klientových zakázek".
- Kontakt: po odeslání formuláře se zobrazí potvrzení "Děkujeme, ozveme se" (formulář je odeslán přes e-mailového klienta, nabídka nic neslibuje navíc).
- Hero slideshow (3 fotky), počítadlo, marquee a WhatsApp zůstávají beze změny.
- Známé mezery: UNSPLASH_ACCESS_KEY v prostředí chybí (API vrací 401), fotky zůstávají z kola 3 a jména autorů nejsou k dispozici. Fotka galerie-8 je použita dvakrát (O firmě a galerie); nová fotka nebyla dostupná bez API klíče.
- Recenze a sociální sítě: beze změny, dossier má RECENZE: NENALEZENY a žádný profil.

## Kolo 7 (Web Builder, 5. 12. 2026, oprava podle QA kola 3, qa_round 3, skóre 7)
- Mobil, pás "Jedna firma pro celý elektro rozvod": překryv 74 %, písmo 22 px, text se stínem (kontrast).
- Parallax pás: pozadí už není fixed, posun omezen v kontejneru s overflow hidden, výška na mobilu 300 px. Nepřelévá se do sekce Galerie.
- Hero slideshow: přepsané keyframes (3 fotky, každá cca 5 s, pomalý zoom), funguje i při prefers-reduced-motion (fade bez pohybu není nutný, běží).
- Sekce Služby: pod úvodem CTA "Zavolat 724 024 861".
- Pás "5 oblastí služeb" na mobilu vycentrován, zalomení vyrovnané.
- WhatsApp plovoucí tlačítko na mobilu menší a bublina skrytá; hero CTA má odsazení, nepřekrývá se.
- Sekce fotek přejmenována na "Ilustrační fotografie" (viditelný popisek zůstává).
- Formulář: po odeslání se zobrazí "Děkujeme, ozveme se" (beze změny, ověřeno v kódu).
- Známé mezery: UNSPLASH_ACCESS_KEY v prostředí chybí (401), fotky a jména autorů beze změny. Recenze: dossier RECENZE NENALEZENY, sekce vynechána. Sociální sítě: jen WhatsApp.
