# Changelog: MUDr. Lucia Opletalová, Brno-Lesná

## Kolo 1, 2026-12-04 (Web Builder, build z dossieru, tier premium)
- Postaven jednostránkový web v kódu (HTML, CSS, JS), ne v Lovable. Vlastní barvy a rozložení, vzor dentalmedicine.cz použit jen jako úroveň kvality.
- Data jen z dossieru a z webu zubarbrno.cz (načten 4.12.2026): telefon, e-mail, adresa, IČO, otevírací doba, služby, jazyky CZ/EN/DE, příjem nových pacientů, objednávání telefonicky.
- Ceny: "Ceník na dotaz" (ceny nebyly v podkladech ani na webu).
- Hodnocení: 4,3 z 5 a 8 hodnocení z firmy.cz, s odkazem na zdroj. Doslovné recenze v podkladech nejsou, sekce s citacemi proto vynechána (Researcher ji musí doplnit hledáním).
- Sociální sítě: nenalezeny, nic na webu neuvedeno.
- Formulář "Poptat termín" bez online výběru termínu. V demu se neodesílá, jen zobrazí potvrzení (napojení na Formspree doplnit až po schválení).
- Fotky: 11 fotek z Unsplash (přímé odkazy na images.unsplash.com, autoři v patičce). Klientské fotky nejsou dostupné. Unsplash API klíč v prostředí chybí, proto není volán download_location (pokyn z 2.12.2026 nelze splnit bez klíče).
- Hero slideshow z fotek klienta, 3D prvek, WhatsApp tlačítko a sociální ikony nejsou: chybí podklady (fotky klienta, WhatsApp, sociální sítě).
- Mapa je nahrazena fotkou a tlačítkem "Otevřít v Mapách" (iframe se v náhledech zobrazuje šedě).
- Demo má noindex. Žádný odkaz na Lovable.

## Kolo 2 (2026-12-04), oprava podle QA kola 1 (skóre 4/10, Web Builder)
1. WhatsApp plovoucí tlačítko (wa.me/420721133991) na všech stránkách, bublina po 6 s, jde zavřít.
2. Hero je slideshow ze 3 fotek (hero, ordinace, recepce), plynulé prolnutí a pomalé přiblížení.
3. Sekce recenzí: 3 doslovné citace z ZnamyLekar.cz (zdroj odkázán v sekci). Hvězdičky u jednotlivých recenzí nejsou na zdroji vidět, proto se nezobrazují. Recenze jsou z let 2012 až 2013, nejnovější na stránce nebyla načtena celá. Souhrn firmy.cz 4,3 z 5 (8 hodnocení) zůstává.
4. Ikony sociálních sítí: NEJSOU. Hledání nenašlo žádný profil firmy (Instagram, Facebook, TikTok), nic nevymýšlím.
5. FAQPage v JSON-LD a viditelná sekce Dotazy: 4 otázky z dossieru (objednání, otevírací doba, rajský plyn a analgosedace, děti).
6. Text pod 13 px: eyebrow 0,85 rem, podpis značky 0,82 rem, patička 0,86 rem.
7. Po opravě znovu spuštěn qa_check.py a screenshoty desktop a mobil (viz Průběh v Běhy).
Poznámka: qa_round v Airtable byl 4 (předchozí kola), QA předal jako kolo 1. Hodnota v Airtable nebyla měněna.
