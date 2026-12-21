---
aliases: [poucky-od-adama]
typ: pravidla
---

# Poučky od Adama (učí se z pole feedback v Airtable)

Každá Adamova připomínka k webu se tu stane obecným pravidlem pro všechny další weby. Čtou to Researcher, Builder i QA před každou prací. Adam nesmí stejnou věc říct dvakrát.

**Jak se sem zapisuje.** Ten, kdo zpracuje `feedback` (Researcher bez dossieru, Builder s dossierem), udělá před stavbou tohle:
1. Každý bod z `feedback` přeformuluj jako obecné pravidlo ("Hero nadpis musí obsahovat službu a město", ne "u Davero změň nadpis").
2. Když už stejná poučka je, nepřidávej ji, jen u ní zvyš počet výskytů a připiš lead.
3. Když jde pravidlo změřit (počet prvků, přítomnost sekce, zakázaná fráze), přidej kontrolu do `skilly/web-qa/qa_check.py`. Když ne, zůstane jako vizuální bod pro QA.
4. Připiš řádek do tabulky níže: datum, lead, poučka, měří se skriptem (ano/ne), počet výskytů.
5. Teprve potom web uprav.

| Datum | Lead | Poučka (obecně) | Skript | Výskyty |
|---|---|---|---|---|
| 2026-12-03 | obecně | Web musí mít scroll efekty (reveal prvků, parallax), viz demo-web-standards H1 | ano | 1 |
| 2026-12-03 | obecně | Web musí mít hover efekty na tlačítkách, kartách, fotkách, odkazech (H2) | ano | 1 |
| 2026-12-03 | obecně | Více druhů animací, ne jen základní statický web (H3) | ano | 1 |
| 2026-12-03 | obecně | Víc fotografií: aspoň 10, galerie 8+ (H4) | ano | 1 |
| 2026-12-03 | obecně | Sekce s recenzemi doslova z dossieru, hvězdičky, odkaz na Google (H5) | ano | 1 |
| 2026-12-03 | obecně | Ikony všech sociálních sítí, které byznys používá, a aktivní hledání jejich profilů (H6) | ano | 1 |
| 2026-11-29 | tenisová hala | Logo: typografický wordmark nebo logo klienta, nikdy kreslená ikonka | ne | 1 |
| 2026-11-29 | tenisová hala | 3D prvek vypadá jako skutečný předmět (textura, švy, světlo) a nepřekrývá text ani CTA | ne | 1 |
| 2026-12-04 | Steinsland Jordbær | Žádný 3D model ovoce ani organických předmětů, 3D jen u tvrdých předmětů nebo vůbec, nahradit živými fotkami a parallaxem | ne | 1 |
| 2026-12-05 | obecně, BUDvet | Nové demo weby se staví v repu demos/klienti/<slug>/, ne v Lovable. Stávající lovable.app demo se přestaví do repa a demo_url se nahradí (zadání Adama 5.12.2026) | ne | 3 |
| 2026-12-05 | Elstep, Studio Crystal, BUDvet, Ma Vie, Hanácká hospoda, Kk-Instal, Petr Pícha (8.12.), Svět Stomatologie (8.12.), Buon Gusto Pizzerie (12.12.) | Přestavba mimo Lovable: nový web do repa demos/klienti/<slug>/, nahradit demo_url, Lovable se nepoužívá (zadal Adam) | ne | 9 |
| 2026-12-05 | AUTO ROBERT | Hero s rotující slideshow: 3 fotky, pomalý zoom, přepínání po 5 s, aby hero působil jako prezentační video | ne | 1 |
| 2026-12-05 | AUTO ROBERT | Online rezervace termínu musí být v demu funkční (formulář s potvrzením), protože ji Adam klientovi nabízí | ne | 1 |
| 2026-12-05 | Elstep | Na mobilu nesmí sekce přesahovat přes obrázek ani pás s parallaxem: oříznout pozadí (overflow hidden) a omezit posun, nadpis sekce musí mít odsazení (měří se vizuálně) | ne | 1 |
| 2026-12-05 | Elstep | Formulář po odeslání ukáže potvrzení ("Děkujeme, ozveme se"), nebo se nabídka nesmí tvářit jako poptávka přes web | ne | 1 |
| 2026-12-03 | Zezula | Když klient web už má, nový web musí nabídnout konkrétní benefit (online rezervace, čitelnost pro AI vyhledávače, úspora času), ne jen hezčí vzhled | ne | 1 |
| 2026-12-03 | Zezula | Když klient rezervaci už vede u třetí strany (doktor.cz, Reservio apod.), nový web ji musí obsahovat: odkaz nebo formulář viditelný z hlavní stránky, s potvrzením odeslání | ne | 1 |
| 2026-12-03 | obecně | Každý web musí být čitelný pro AI vyhledávače: jeden H1 s oborem a městem, strukturovaná data (JSON-LD), unikátní meta description, FAQ jako text v HTML, sitemap (doplnit do qa_check.py) | ne | 1 |
| 2026-12-10 | Autoservis Šabatka | Když je na doméně klienta cizí nebo napadený obsah (kasíno, malware), nový web nevychází z jeho obsahu a nepropojuje se s ním. Stavbu přestavby hlásí Adam klientovi, Builder jen zapíše poznámku do předávky | ne | 1 |
| 2026-12-10 | Autoservis Šabatka | Služby na webu jsou karty s názvem, jednou větou a ikonou nebo fotkou (ne jen seznam v textu), bez vymyšlených cen | ne | 1 |
| 2026-12-21 | Kompletautosluzby | Přestavba mimo Lovable: recenze a sociální sítě jen z ověřených zdrojů, když recenze nejsou nalezeny, sekce se vynechá a dossier to zapíše jako NENALEZENY | ne | 1 |
