---
aliases: [demo-web-standards]
name: demo-web-standards
description: Standardy demo webů Uptoai (standard a premium tier). Použij při stavbě, přepracování nebo kontrole demo webu.
---

# Standardy demo webů

Cíl: majitel firmy otevře odkaz a do 5 sekund si řekne "tohle chci". Nikoho nesmí napadnout, že web dělala AI.

## A. Tvrdá pravidla (porušení = web neprojde QA)
1. **Žádné emoji** nikde v obsahu, ikonách ani tlačítkách. Ikony jen jako SVG (Lucide, Phosphor) a střídmě.
2. **Žádná stopa nástroje.** Žádné Lovable, "built with", generátor v meta tagu.
3. **Jen pravdivé údaje z dossieru.** Telefon, adresa, hodiny, ceny, jména, recenze. Co v dossieru není, na webu není. Žádné vymyšlené recenze, čísla ani roky praxe.
4. **Žádné placeholdery:** "Jméno Příjmení", "[email]", "123 456 789", "Lorem ipsum", "Vaše firma", "Popis služby".
5. **Povinné funkce z dossieru.** Když měl starý web rezervaci, nový ji má taky (vložený widget nebo odkaz na jejich systém). Když nabízíme rezervaci, demo má funkční rezervační formulář: výběr služby, datum, čas, jméno, telefon, potvrzovací obrazovka.
6. **Fotky klienta first.** Minimálně 10 fotek (viz H), z toho všechny dostupné dobré fotky klienta, každou použij jen jednou. Doplňky z Unsplash přes API (`UNSPLASH_ACCESS_KEY`, `https://api.unsplash.com/search/photos`, stahuj z `images.unsplash.com`, dodrž atribuci v patičce jedním drobným řádkem "Foto: Jméno / Unsplash" s odkazy, a po použití fotky zavolej její `download_location` z API odpovědi). Nikdy AI ilustrace s textem nebo deformacemi.
7. **Patička:** logo nebo název, adresa s odkazem na mapu, telefon (tel:), e-mail (mailto:), otevírací doba, sociální sítě, IČO, odkaz do Google Map. Mapu nevkládej jako iframe (v náhledech zůstává šedá), použij fotku provozovny s tlačítkem "Otevřít v Mapách". Žádná prázdná patička.
8. **Demo má `noindex`.** `<meta name="robots" content="noindex">`.
9. **Žádný AI patos.** Zakázané vzorce: krátké heslovité věty typu "Jeden kurt. Žádné kompromisy.", "Žádné X." a "Bez X." jako samostatná věta, trojice sloves ("Přijedete, převléknete se, hrajete"), "za minutu", "bez starostí", "postaráme se o vše", "v klidu", "žádné příplatky", "Tenis i v lednu." a podobné řečnické zkratky. Piš věcně jako člověk z oboru: oznamovací věty s konkrétním faktem.
10. **Žádná nepodložená tvrzení.** Přívlastky jako "rychlý", "stabilní", "nezáří do očí", "nejlepší" jen tehdy, když jsou v dossieru se zdrojem.
11. **WhatsApp tlačítko.** Když má firma WhatsApp nebo mobilní číslo, web má plovoucí WhatsApp tlačítko vpravo dole: zelené kulaté tlačítko s ikonou WhatsApp, jemný puls, po 6 s bublina s krátkou výzvou (na mobilu až po odscrollování hero, nesmí překrývat CTA), odkaz `wa.me` s předvyplněnou zprávou. Bublina jde zavřít.
12. **Sociální sítě.** Každý profil, který dossier uvádí (Instagram, Facebook, TikTok, Google profil), musí být na webu: ikona v hlavičce nebo patičce a u Instagramu i sekce s odkazem na profil. Když firma profil nemá, nic nevymýšlej.
13. **Logo.** Když má klient logo, použij ho. Když ne, čistý typografický wordmark. Nikdy nekresli vlastní amatérské ikonky (míček z kroužků, zub z čar).

## B. Struktura prodejní landing page (oba tiery)
0. **Hero na pozadí jako fotoshooting (výchozí pro oba tiery):** když má klient aspoň 3 fotky, hero je slideshow jeho fotek. Každá fotka 3 s, plynulé prolnutí, každá má jiný pohyb (pomalé přiblížení, oddálení, posun zleva doprava, shora dolů, tzv. Ken Burns), takže to působí jako krátké video. Tmavý gradient pro čitelnost textu. Respektuj `prefers-reduced-motion`.
1. **Hero:** konkrétní nadpis (služba + město nebo hlavní přínos), podnadpis s důkazem (hodnocení, roky, specializace), primární CTA (Rezervovat / Zavolat), sekundární CTA. Velká fotka klienta.
2. **Důkaz hned pod hero:** hodnocení z Google, počet recenzí, 3 krátké citace.
3. **Služby s cenami** (karty bez emoji, s fotkou nebo jemnou ikonou).
4. **Proč my:** 3 až 4 konkrétní důvody z dossieru, ne fráze.
5. **Galerie prací** (fotky klienta).
6. **O nás / tým** se jmény, pokud jsou v dossieru.
7. **Recenze** doslovně se jménem.
8. **FAQ:** 4 až 6 otázek, které zákazníci reálně řeší (cena, parkování, jak dlouho to trvá, platba kartou). Jen odpovědi z dossieru.
9. **Rezervace nebo kontakt** s formulářem.
10. **Patička** podle A7.
- Sticky header s telefonem a CTA. Na mobilu tlačítko "Zavolat" vždy po ruce.

## C. Design
- Typografie: výrazný nadpisový font + čitelný textový (Google Fonts). Beauty: Cormorant Garamond, Playfair, Fraunces. Právo a finance: Libre Caslon, Inter Tight. Auto a řemesla: Barlow Condensed, Archivo. Nikdy samotný Inter, Roboto nebo Arial.
- Barvy odvozené z loga a fotek klienta, max 1 akcentová barva. Hodně prostoru, velká typografie, asymetrie, překryvy fotek. Ne "3 karty vedle sebe s ikonou" všude.
- Mikrointerakce jsou povinné a měří se, viz sekce H (reveal při scrollu, hover, počty). Respektuj `prefers-reduced-motion`.
- Výkon: fotky WebP, `loading="lazy"`, LCP pod 2,5 s, žádné těžké knihovny ve standard tieru.

## D. 3D prvek z oboru (volitelný, jen u tvrdých předmětů)
**Zákaz (Adam 4.12.2026):** žádný 3D model ovoce, zeleniny, jídla ani jiných organických tvarů (3D jahoda nebyla hezká). U takových oborů 3D vynech a nahraď živými fotkami klienta, parallaxem a jemnými animacemi. 3D je povinné nikdy, jen když jde o tvrdý předmět a dá se udělat opravdu věrně.

Jeden 3D objekt, který souvisí s oborem a dělá web živým: tenisový míček nebo raketa, pneumatika nebo disk, nůžky, zubní kartáček, láhev produktu. Three.js (importmap z jsDelivr), realistické materiály (filc, kov, guma, sklo), skutečný tvar (např. šev tenisového míčku jako křivka na kouli), světla key a rim. Reaguje na myš a scroll, jemně se pohybuje (skok, rotace). Nesmí překrývat nadpis ani CTA, na mobilu menší. Když WebGL selže, prvek zmizí a web funguje dál. Žádné kreslené ani "clipart" modely.

## E. Premium tier (navíc)
Cíl: "wow" efekt jako produktové stránky Apple. Vyber jeden hlavní efekt podle oboru, nepřeplácat:
1. **Scroll image sequence (Apple efekt):** video produktu nebo prostoru (start frame → end frame) rozložené na 60 až 120 snímků WebP, vykreslené na `<canvas>` podle pozice scrollu (GSAP ScrollTrigger, sticky sekce). Zdroj videa: video klienta, nebo vygenerované přes Runware (obrázek start a konec, pak image-to-video). Když má úloha konektor Higgsfield, smíš použít i ten: každé generování stojí kredity, proto max 2 klipy na web a jen u tieru premium. Když konektor chybí, není to chyba, použij Runware. Celková velikost snímků max 4 MB, na mobilu poloviční rozlišení.
2. **3D vrstvy a parallax:** fotky klienta ve vrstvách s hloubkou (CSS `perspective`, GSAP), které se při scrollu rozjíždějí. Vhodné pro salony a interiéry.
3. **WebGL akcent (Three.js):** jemný 3D objekt nebo shader na pozadí hero (tekutý gradient, částice). Vhodné pro právníky a architekty, kde chybí fotky.
- Plynulý scroll (Lenis), text reveal po řádcích, sticky storytelling sekce, kurzor efekty jen na desktopu.
- Fallback bez JS a pro `prefers-reduced-motion`: statická verze, která pořád vypadá skvěle.

## F. Viditelnost pro AI vyhledávače (GEO) a SEO
- JSON-LD `LocalBusiness` (nebo podtyp: `BeautySalon`, `AutoRepair`, `LegalService`, `Dentist`): name, address, geo, telephone, openingHoursSpecification, priceRange, sameAs, `aggregateRating` jen s reálnými čísly z dossieru.
- JSON-LD `FAQPage` z FAQ sekce, `Service` pro hlavní služby.
- Sémantické HTML (header, main, section s nadpisy h2, footer), jeden h1 se službou a městem.
- Title do 60 znaků (služba, firma, město), meta description do 155 znaků, Open Graph obrázek.
- Odstavec "O firmě" psaný fakticky (kdo, co, kde, od kdy, pro koho), aby ho AI mohla citovat.
- Soubor `llms.txt` vedle `index.html` s fakty o firmě.

## H. Minimum živosti a důvěry (od 3.12.2026, tvrdá pravidla, měří je `qa_check.py`)
Základní statický web je chyba. Každý web (standard i premium) musí mít tohle, jinak se vrací do přestavby:
1. **Scroll efekty.** Aspoň 8 prvků se objeví při scrollu (fade, posun, zvětšení), s postupným zpožděním u skupin karet (stagger). Aspoň jeden nadpis se odhalí po slovech nebo řádcích. Jedna sekce s parallaxem (fotka na pozadí se pohybuje pomaleji než text). Přes `IntersectionObserver` nebo GSAP ScrollTrigger. Prvky pojmenuj třídou `reveal` (nebo `fade-up`, `animate-in`), jinak je kontrola nenajde.
2. **Hover efekty.** Aspoň 8 různých hover pravidel v CSS: tlačítka (posun, stín, změna barvy), karty služeb (zvednutí, stín), fotky v galerii (jemný zoom s ořezem), odkazy v menu (podtržení, které se rozjede), ikony sociálních sítí. Všude `transition` 0,2 až 0,4 s. Na dotykových zařízeních nic nesmí záviset jen na hoveru.
3. **Více druhů animací, aspoň 3 různé:** počítadla čísel (roky, počet zákazníků jen z dossieru), běžící pás s logy nebo hodnocením (marquee), sticky sekce, prolnutí hero, animace ikon při najetí, plynulý scroll k sekcím. Nepřeplácat, vše plynule a s fallbackem `prefers-reduced-motion`.
4. **Fotky: aspoň 10 na stránce**, z toho galerie aspoň 8 a jedna široká fotka přes celou šířku mezi sekcemi. Fotky klienta mají přednost, zbytek z Unsplash podle oboru (A6). Žádná fotka dvakrát.
5. **Recenze.** Samostatná sekce s aspoň 3 recenzemi doslova z dossieru (jméno, hvězdičky jako SVG, zdroj) a odkaz na Google profil. Nad nimi celkové hodnocení a počet recenzí. Když dossier recenze opravdu nemá, sekce se vynechá a Researcher to musí vyřešit hledáním (Google, Firmy.cz, Facebook), ne vymyslet. Když ani po hledání nic není, zapíše do dossieru samostatný řádek `RECENZE: NENALEZENY (kde hledáno)` a kontrola H5 pak web nezastaví.
6. **Ikony sociálních sítí.** Každá síť, kterou firma má (Instagram, Facebook, TikTok, YouTube, LinkedIn, Google profil, WhatsApp), je jako SVG ikona s odkazem v hlavičce nebo patičce, s hover efektem. U Instagramu navíc pás s odkazem a výzvou ke sledování. Researcher hledá profily aktivně (vyhledávání názvu firmy), nespoléhá jen na starý web.
7. **Konverze.** Sticky CTA, telefon klikatelný, formulář nebo rezervace, tlačítko po scrollu zpět nahoru nebo plovoucí kontakt.
8. **Poučky od Adama.** Před stavbou přečti `skilly/demo-web-standards/poucky-od-adama.md`. Každá poučka platí pro všechny weby, ne jen pro ten, u kterého vznikla.

## I. Šablony podle oboru
Cíl je mít pro každý obor schválenou šablonu (kadeřnictví, autoservis, kosmetika, zubař, právník, ...). Registr je v `skilly/web-sablony/00-sablony.md`. Když pro obor schválená šablona existuje, začni z její struktury a efektů, ale vše ostatní je na míru klientovi: texty, barvy z jeho loga, fotky, služby, ceny, recenze. Nic z jiného klienta nesmí zůstat.

## G. Checklist před odevzdáním (Builder) a při kontrole (QA)
- [ ] Žádné emoji (`grep -P '[\x{1F300}-\x{1FAFF}\x{2600}-\x{27BF}]'` nic nenajde)
- [ ] Žádné placeholdery a zakázané fráze
- [ ] Každý údaj sedí s dossierem (telefon, adresa, hodiny, ceny)
- [ ] Povinné funkce z dossieru jsou na webu a fungují
- [ ] Minimálně 10 fotek, fotky klienta použité
- [ ] Patička kompletní
- [ ] JSON-LD validní, h1, title, description
- [ ] Mobil 390 px bez vodorovného scrollu, CTA viditelné
- [ ] Premium: hlavní efekt běží plynule a má fallback
- [ ] `noindex`
- [ ] Hero slideshow z fotek klienta (při 3 a více fotkách)
- [ ] WhatsApp tlačítko (když má firma WhatsApp nebo mobil)
- [ ] Všechny sociální sítě z dossieru odkázané
- [ ] Žádný AI patos a nepodložené přívlastky (pravidla A9 a A10)
- [ ] 3D prvek jen u tvrdých předmětů (nikdy ovoce či organické tvary), nepřekrývá text a má fallback
- [ ] Sekce H: 8+ scroll prvků, 8+ hover pravidel, 3 druhy animací, galerie 8+, sekce recenzí, ikony sociálních sítí
- [ ] Poučky od Adama splněny (poucky-od-adama.md)
