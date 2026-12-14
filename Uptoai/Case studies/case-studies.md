---
typ: case-studies
spustit: ne
---

# Case studies

Jak to funguje: každá studie začíná v **Drafts**. Dolaď ji (komentáři nebo přímo v textu), zapiš `spustit: ano` a agent Case Study ji vylepší, doplní výstupy pro web (`uptoai.cz/reference/<slug>/`), LinkedIn a nabídku. Hotovou přesune do **Done**. Postup a kontrola: [[case-study]] a [[case-study agent]].

Značky v textu:
- `[ODHAD]` číslo je spočítané modelově, výpočet je u něj. Nahraď skutečným číslem klienta.
- `[OVĚŘIT]` cena nebo detail, který musíš potvrdit.
- `[NAHRADIT CITACÍ]` recenze je návrh. Přepiš ji podle toho, co ti klient doopravdy řekl, a až se souhlasem klienta ji použij.

---

# 1. Drafts

## V marketingové agentuře jsme zkrátili proces založení klienta z 18 minut na 2

stav: **hotovo**, anonymně. Na webu už je kratší verze: `reference/marketingova-agentura-obchodni-proces/`. Je potřeba verzi na webu nahradit touto verzí tady v obsidianu
Klient: přední česká marketingová agentura, přibližně 30 lidí
Nástroje: HubSpot, Make, Slack, Google Drive, Claude, Teamwork, 

**Úvod:**
Znáte to? Zavolá vám klient. Pošle vám poptávku s otázkou na cenu. Vy začnete zakládat deal v Hubspotu nebo jiném CRM, vyplňovat veškeré potřebné údaje a vytvářet složku na gdrive s podklady?

#### Nám se na tomto procesu podařilo ušetřit více než 90% času!

**Souhrn v číslech**
- Založení klienta: z 18 minut na 2 minuty
- Čas obchodníka: o cca 13 hodin týdně méně
- Ztracené dealy: cca 10 % ztrát, dnes hlídané automaticky

**Výchozí stav**
Každý nový klient znamenal ruční práci: Založit deal v Hubspotu, založit složku na Disku včetně příslušných podsložek, vytvořit kanál ve Slacku, přizvat lidi, nastavit podklady, vytvořit tásk v teamworku, doplnit chybějící údaje. Seniornímu obchodníkovi to v průměru zabralo 18 minut, když všechno šlo tak, jak mělo. Obchodníci si navíc před každým callem sami dohledávali informace o firmě i o lidech, kteří na call přijdou, a nabídky psali ručně.

**Problém**
Zhruba desetina dealů nedopadla jen proto, že po callu nikdo včas neposlal follow-up s nabídkou. Příprava na call a psaní nabídek zabíraly obchodníkům hodiny týdně, které jim chyběly na samotný prodej.

**Jak probíhala spolupráce**
1. Nejprve jsme provedli celkový audit obchodního procesu. 
2. Pak jsme postupně procházeli jednotlivé automatizace, kdy jsme přesně definovali, co se musí stát, aby se deal mohl posunout dále. 
3. Na základě přesně stanovených kroků jsme vytvořili architekturu sales procesu, na jejímž základě jsme rutinní kroky automatizovali podle pravidel. 
4. Po implementaci následovalo 14-denní zkušební období, kdy jsme dané automatizace sledovali a zkontrolovali, jestli všechno běží tak, jak má.

**Řešení**
Sada automatizací v Make s napojením na HubSpot, Slack, Google Drive a Claude:
1. Založení klienta: po vytvoření dealu v Hubspotu vznikne složka na gDrive a kanál ve Slacku pro klienta i pro obchodní tým.
2. Hlídání neaktivních dealů: deal bez pohybu dostane upozornění dřív, než vychladne.
3. Analýza klienta: podklady z veřejných rejstříků a webu firmy připravené před callem, včetně toho, na co je potřeba se doptat.
4. Příprava na call: otázky na schůzku, profil člověka, který se callu účastní, a na co si dát pozor.
5. Pravděpodobnost dealu: odhad šance na uzavření podle dostupných dat.
6. Nabídka: Vyšperkovaná a osobní prezentace s nabídkou je připravena automaticky jen pár minut po callu. Obchodník ji jen zkontroluje s připraveným follow-up emailem a pošle.

**Výsledky**
| | Před | Po |
|---|---|---|
| Založení klienta | 18 min | 2 min |
| Ztracené dealy kvůli nedostatku času | cca 10 % | nyní hlídané automaticky |
| Příprava obchodníka | manuální | automatická cca 13 h týdně méně |

**Feedback:** "Za poslední 3 týdny se toho podařilo dokončit víc než za poslední půlrok."

**Výsledek:**
V marketingové agentuře jsme dokázali zkrátit proces vytvoření klienta a navazujících kroků o 90%, konkrétně z 18 minut na dvě. Pokud vás zajímá úspora na obchodním procesu, dosaďte si fixní hodinovou mzdu obchodníka a jejich počet v týmu. 

**Zaujalo vás to?** 
Pokud byste měli zájem o něco podobného, neváhete se nám ozvat, nebo si s námi rovnou zarezervujte bezplatnou konzultaci, kde se podíváme na to, co by šlo automatizovat u vás. 

(tady je potřeba hodit tlačítko na rezervaci schůzky)

---

## Prop tradingové firmě jsme zvýšili open rate ze 4 % na 21 % a ušetřili 65% času na komunikaci

stav: **hotovo**, anonymně. Na webu už je kratší verze: `reference/prop-trading-emailova-kampan/`. Tu je potřeba nahradit tady touto vylepšenou studií. 
Klient: prop tradingová firma z USA, 60 lidí
Nástroje: Brevo, Make, Intercom, Custom API

**Souhrn v číslech**
- Open rate e-mailů: 4 % na 21 %
- Tržby: přibližně +15 %
- O 65 % méně času na komunikaci

**Úvod**
I když se může zdát, že všechno jede tak, jak má a vlastně je všechno v pořádku, nemusí to tak vždy být. Na první pohled to vypadá dobře. Kampaň běží, tržby jsou, noví klienti taky, tak co by se mělo řešit? 
Problém je v tom, že na stole necháváte spoustu peněz, které jen stačí sebrat a od kterých vás dělí jen správné nastavení kampaní. Toto konkrétně byl případ našeho klienta, kterému jsme pomohli zvýšit open rate kampaní ze 4% na 21% a pomocí správné optimalizace snížít čas supportu strávený na komunikaci přibližně o 65%.

**Výchozí stav**
Firma získává přibližně 15 000 nových kontaktů měsíčně. Kampaně se posílaly ručně a všichni dostávali stejné sdělení bez ohledu na to, v jaké fázi zákazník je a o jaký produkt se zajímá.

**Problém a jeho cena**
Při 15 000 nových kontaktech měsíčně nešlo ručně oslovit každého ve správný moment. Open rate se držel kolem 4 %, většina e-mailů zůstala nepřečtená a kontakty se nezměnily v platící zákazníky. Firma neměla správně nastavené pokročilé filtry, neměla definované lifecycle stages, segmenty zákazníků a všechny házela do jednoho pytle. 

**Řešení**
Celá e-mailová kampaň zautomatizovaná v Brevu:
1. Zákaznická cesta: návrh životního cyklu od registrace po opakovaný nákup.
2. Rozdělení zákazníku na segmenty podle toho, jaký produkt využívají. 
3. Nastavení triggerů podle vlastností kontaktu: e-mail odchází ve chvíli, kdy se u kontaktu něco změní, ne podle kalendáře.
4. Osobní uvítací dopis od CEO pro každý nový kontakt.
5. Emailová personalizovaná sekvence pro zákazníky, kteří by jinak nepřišli. 
6. Segmentace podle produktu. Automatické zařazení do segmentu podle předem stanovených kritérií. 

Vedle toho jsme pomohli postavit vlastního AI agenta trénovaného pro zákaznickou podporu a zautomatizovali část práce risk teamu.

**Jak probíhala spolupráce**
Nejprve jsme provedli detailní zmapování všech procesů, spolupracujících teamů. Vedle toho jsme definovali zákaznickou cestu, navrhli ideální cestu zákazníka a k cestě přiřadili lifecycle stages. Na základě toho jsme pak vydefinovali situace, kdy se zákazník v lifecycle stages přesouvá. K těmto bodům jsme pak přiřadili triggery, které spouští automatickou komunikaci. Na systému dál pracujeme.

**Výsledky**
| | Před | Po |
|---|---|---|
| Open rate | 4 % | 21 % |
| Tržby | výchozí stav | přibližně +15 % |
| Čas risk týmu | 100 % | 35 % |
| Odesílání kampaní | ručně | automaticky |

U klienta jsme dosáhli nejen snížení nároků na manuální zákaznickou péči, ale postavili jsme systém a pravidla, díky kterým je možné automaticky reagovat na to, v jaké fázi se zákazník nachází. Dokázali jsme tak zvýšit prodeje a vylepšit zkušenost zákazníků s podporou a komunikací. Ke káždému zákazníkovi tak systém přistupuje individuálně podle jeho stage a toho, kde se nachází, aniž by byl potřeba lidský zásah. Vedle toho jsme více než 4x zvedli open rate u emailových kampaní na základě personalizace, doručení ve správnou chvíli a s ohledem na aktuální situaci u zákazníků našeho klienta. 

**Feedback:** "V emailové schránce u nás v supportu je zhruba třetina toho, co tam bylo předtím"

**Obrázky pro case studies:**
![[Pasted image 20261214152218.png]]

![[Pasted image 20261214152335.png]]
---

## 1.3 Advokátní kancelář získala 17 hodin týdne zpět: poptávky, dokumenty a fakturace běží samy

stav: koncept k doladění. Čísla jsou modelová `[ODHAD]`, nahraď skutečnými.
Klient: advokátní kancelář, 6 lidí (3 advokáti, 2 koncipienti, 1 asistentka), ČR
Nástroje: Microsoft 365 (Outlook, SharePoint, Word), Airtable, Make, Claude, Fakturoid `[OVĚŘIT, podle skutečného nasazení]`

**Souhrn v číslech**
- Ušetřeno cca 17 hodin týdne `[ODHAD]`
- Odpověď na novou poptávku do 5 minut místo "do druhého dne"
- 0 zmeškaných lhůt, každá lhůta má automatický kalendář a připomínky
- Návratnost investice cca 2 měsíce `[ODHAD]`

**Výchozí stav**
Poptávky chodily e-mailem, přes formulář na webu a telefonem. Někdo je přepsal do tabulky, ověřil, jestli kancelář nezastupuje protistranu, a odpověděl. Smlouvy, plné moci a výzvy vznikaly kopírováním starých dokumentů. Hodiny se zapisovaly zpětně z paměti a fakturace na konci měsíce zabírala půl dne. Lhůty hlídal každý advokát ve svém kalendáři.

**Problém a jeho cena**
- Poptávka, na kterou se odpoví za dva dny, často odejde k rychlejší kanceláři.
- Advokát s hodinovou sazbou 2 500 Kč trávil desítky minut denně třídením pošty a přepisováním údajů.
- Zpětně zapsané hodiny vedou k nezachyceným hodinám, které se nikdy nevyfakturují.
- Zmeškaná lhůta je nejdražší chyba, jakou kancelář může udělat.

**Řešení**
1. **Příjem poptávek.** Formulář na webu i e-mail na poptávky projdou AI třídením: obor, naléhavost, shrnutí případu na 5 řádků. Klient dostane do 5 minut potvrzení s dotazy na chybějící údaje. Zápis založí kartu v Airtable.
2. **Kontrola střetu zájmů.** Jména stran se automaticky porovnají s databází stávajících a bývalých klientů a protistran. Shoda se označí červeně, advokát rozhodne.
3. **Založení spisu.** Po přijetí případu vznikne spis v Airtable, složka v SharePointu se šablonovou strukturou a úkoly pro koncipienta.
4. **Generování dokumentů.** Plné moci, výzvy k plnění, smlouvy a podání vznikají z firemních šablon ve Wordu. Agent doplní údaje ze spisu a navrhne klíčové ustanovení podle typu případu. Advokát dokument jen zkontroluje a upraví.
5. **Hlídání lhůt.** Každá lhůta ze spisu skončí v kalendáři se 3 připomínkami (10, 3 a 1 den předem). Soudní doručenky a datové zprávy se při zpracování pošty automaticky převedou na lhůty.
6. **Pošta.** Agent třídí příchozí e-maily podle spisu, shrne dlouhá vlákna na 3 věty a připraví koncept odpovědi v hlase konkrétního advokáta. Odešle vždy člověk.
7. **Hodiny a fakturace.** Z kalendáře, e-mailů a dokumentů ve spisu se navrhne denní výkaz. Advokát ho potvrdí jedním klikem. Poslední den v měsíci vznikne koncept faktur ve Fakturoidu.
8. **Přehled pro klienta.** Klient dostává týdenní shrnutí stavu věci bez telefonátu navíc.

Co se bezpodmínečně nedělá: žádný text nejde klientovi ani soudu bez schválení advokáta, citlivá data nejdou do veřejných nástrojů a pracuje se na Claude přes API s vypnutým trénováním na datech.

**Kolik času to ušetří** `[ODHAD]` (týdně, celá kancelář)
| Činnost | Před | Po | Ušetřeno |
|---|---|---|---|
| Příjem a třídění poptávek (25 týdně) | 5 h | 1 h | 4 h |
| Příprava dokumentů (8 týdně) | 6 h | 2 h | 4 h |
| Třídění pošty a koncepty odpovědí (3 advokáti, 25 min denně každý) | 6,25 h | 0 | cca 6 h |
| Výkazy hodin a fakturace | 5 h | 1,5 h | 3,5 h |
| Celkem | | | cca 17 h |

**Analýza nákladů** `[ODHAD, ceny OVĚŘIT]`
| Položka | Částka |
|---|---|
| Hodnota ušetřeného času: 17 h týdně × 4,33 × interní náklad 700 Kč/h | cca 51 600 Kč měsíčně |
| Nezachycené hodiny, které se teď fakturují: 5 h měsíčně × 2 500 Kč | cca 12 500 Kč měsíčně |
| Přínos celkem | cca 64 100 Kč měsíčně |
| Implementace (jednorázově) | 95 000 Kč |
| Paušál Uptoai + nástroje (Airtable, Make, API) | 18 000 + 3 500 = 21 500 Kč měsíčně |
| Čistý přínos | cca 42 600 Kč měsíčně |
| Návratnost implementace | 95 000 / 42 600 = cca 2,2 měsíce |

**Konkrétní přínosy**
- Rychlejší reakce na poptávku, méně ztracených klientů.
- Čas advokátů se přesouvá z administrativy na fakturovatelnou práci a klienty.
- Lhůty jsou hlídané systémem, ne pamětí.
- Fakturace je kompletní a dělá se za 15 minut místo půl dne.
- Jednotný styl dokumentů a menší riziko chyby při přepisování údajů.
- Kancelář může přijmout víc případů bez nového administrativního zaměstnance.

**Jak probíhala spolupráce**
Týden auditu (mapa procesů, šablony, příklady dokumentů), 4 týdny postupné implementace, vždy po jednom modulu a s ostrým provozem. Poté měsíční paušál: úpravy šablon, nové typy dokumentů a hlídání provozu.

**Recenze** `[NAHRADIT CITACÍ]`
"Uptoai nám vrátilo pracovní týden, který dřív mizel v administrativě, a na poptávky teď odpovídáme dřív než konkurence. Spolupráce byla od prvního dne konkrétní a bez zbytečné technologické omáčky."
Jméno a role: majitel advokátní kanceláře, anonymně `[OVĚŘIT souhlas]`

---

## Osobní AI agent pro realitního makléře místo asistentky: poptávky vyřízené do 5 minut, automatická emailová schránka

stav: koncept k doladění. Čísla jsou modelová `[ODHAD]`, nahraď skutečnými.
Klient: samostatný realitní makléř, region ČR
Nástroje: Gmail nebo Outlook, Google Kalendář, realitní CRM (Pipedrive nebo Airtable) `[OVĚŘIT]`, Make, Claude, úprava fotek přes AI `[OVĚŘIT nástroj]`

**Souhrn v číslech**
- Ušetřeno cca 12 hodin týdně `[ODHAD]`
- Odpověď na poptávku ze Sreality a webu do 5 minut, i v noci a o víkendu
- 0 nezaložených dealů, každá poptávka je v CRM bez ručního zápisu
- Nahrazuje asistentku na zhruba 20 hodin týdně `[ODHAD]`

**Výchozí stav**
Makléř vyřizoval vše sám nebo s asistentkou na částečný úvazek. Poptávky chodily z inzertních portálů, z webu, z Instagramu i telefonem. Do CRM se zapisovaly večer, nebo vůbec. Prohlídky se domlouvaly dlouhou výměnou zpráv. Fotky se posílaly nevyladěné, popisy se psaly od nuly. A co všechno ještě chybí k prodeji konkrétní nemovitosti (energetický štítek, výpis z katastru, souhlas SVJ, pojištění), si hlídal z hlavy.

**Největší bolesti realitního makléře, které řešíme**
1. **Rychlost odpovědi.** Kupující píše na pět inzerátů naráz a vybere toho, kdo se ozve první.
2. **Ruční zápis do CRM.** Večerní admin, ze kterého se stává únik dealů.
3. **Domlouvání prohlídek.** Desítky zpráv na jednu prohlídku, kolize v kalendáři, cesty mezi lokalitami.
4. **Chybějící podklady k nemovitosti.** Zjistí se pozdě, těsně před smlouvou.
5. **Inzeráty a fotky.** Popisy, úprava fotek a publikace na víc portálů zabírají večery.
6. **Follow-up.** Kupující po prohlídce, vlastníci se zprávou "co nového", nedokončené nabídky.
7. **Pasivní nabírání nových nemovitostí.** Na to, co nejvíc vydělává, zbývá nejméně času.

**Řešení: osobní AI agent makléře**
1. **Odpovědi na poptávky.** Agent odpovídá v hlase makléře, personalizovaně podle inzerátu a dotazu (cena, dispozice, termín prohlídky). Rutinní dotazy zodpoví sám, citlivé (vyjednávání ceny, právní otázky) předá makléři s navrženou odpovědí.
2. **Kvalifikace.** Pomocí dvou, tří dotazů zjistí rozpočet, financování (hypotéka ano či ne), termín a seriózní zájem a označí poptávku A, B nebo C.
3. **Zápis do CRM.** Z každého e-mailu, zprávy a hovoru (přepis nahrávky) vznikne kontakt a deal ve správné fázi, s poznámkami a dalším krokem. Bez ručního přepisování.
4. **Kalendář podle pravidel.** Makléř jednou nastaví preference: prohlídky jen út, čt a so, bloky na cestu, hodina pauzy, žádné prohlídky po 19:00, spojování prohlídek v jedné lokalitě. Agent navrhne kupujícím konkrétní termíny, potvrdí a zablokuje kalendář i s cestou. Den před pošle připomínku a navigaci.
5. **Hlídání podkladů nemovitosti.** Ke každé nemovitosti vede kontrolní seznam: výpis z katastru, energetický štítek, prohlášení vlastníka, souhlas SVJ, plná moc, pojištění, smlouva o zprostředkování. Agent hlídá, co chybí, pošle vlastníkovi připomínku a makléři dá týdenní přehled.
6. **Inzeráty a fotky.** Z poznámek a parametrů vznikne popis ve stylu makléře a verze pro jednotlivé portály. Fotky se automaticky vyladí (expozice, svislice, jas), případné virtuální vybavení se výrazně označí jako vizualizace.
7. **Follow-up.** Po prohlídce odejde za 2 hodiny děkovací zpráva s dotazem na dojmy. Kupující bez reakce dostanou po 3 a 7 dnech připomenutí. Vlastník nemovitosti dostane týdenní report: počet zobrazení, dotazů, prohlídek a zpětná vazba.
8. **Ranní brief.** V 7:30 přehled dne: prohlídky, poptávky k odpovědi, co čeká na vlastníky a které dealy chladnou.

Zásady: nic závazného (cena, slib, smlouva) agent neodešle bez makléře, vše se loguje a makléř může kdykoli převzít konverzaci.

**Kolik času to ušetří** `[ODHAD]` (týdně)
| Činnost | Před | Po | Ušetřeno |
|---|---|---|---|
| E-maily a zprávy od poptávajících | 4 h | 1 h | 3 h |
| Zápis do CRM | 2,5 h | 0,3 h | 2,2 h |
| Domlouvání prohlídek | 2,5 h | 0,5 h | 2 h |
| Inzeráty a popisy | 2 h | 0,5 h | 1,5 h |
| Úprava fotek | 1,5 h | 0,5 h | 1 h |
| Reporty vlastníkům | 1,5 h | 0,2 h | 1,3 h |
| Hlídání podkladů nemovitosti | 1 h | 0,2 h | 0,8 h |
| Celkem | | | cca 12 h |

**Analýza nákladů** `[ODHAD, ceny OVĚŘIT]`
| Položka | Částka |
|---|---|
| Asistentka na částečný úvazek, 20 h týdně × 250 Kč × 4,33 | cca 21 700 Kč měsíčně |
| Implementace (jednorázově) | 55 000 Kč |
| Paušál Uptoai + nástroje | 18 000 + 2 500 = 20 500 Kč měsíčně |
| Přímá úspora oproti asistentce | cca 1 200 Kč měsíčně |
| Provize z jednoho dodatečného obchodu za půl roku: 5 mil. Kč × 3 % = 150 000 Kč / 6 | cca 25 000 Kč měsíčně |
| Hodnota 12 uvolněných hodin týdně na nabírání nových nemovitostí | podle vlastního výkonu makléře |

Čestně: samotná úspora proti asistentce je malá. Hlavní přínos je v rychlosti odpovědi (agent pracuje 24 hodin denně, 7 dní v týdnu), v nulových ztrátách mezi poptávkou a CRM a v hodinách, které makléř dá do prohlídek a získávání nových zakázek. Při jednom obchodu navíc za půl roku se nasazení zaplatí do 3 měsíců.

**Konkrétní přínosy**
- Odpověď do 5 minut v kteroukoli denní dobu, vyšší podíl poptávek, které dojdou k prohlídce.
- Každá poptávka je v CRM a nic nevychladne bez připomenutí.
- Kalendář odpovídá makléřovým pravidlům, méně kolizí a zbytečných cest.
- Podklady k nemovitosti jsou kompletní dřív, než se blíží smlouva.
- Vlastníci dostávají pravidelné reporty, což zvyšuje jejich důvěru a šanci na exkluzivní smlouvu.
- Makléř má víc času na to, co mu vydělává: prohlídky, vyjednávání a nabírání nemovitostí.

**Jak probíhala spolupráce**
Týden na nastavení hlasu, pravidel kalendáře a kontrolních seznamů, dva týdny stavby a testování v poloostrém provozu (agent psal, makléř schvaloval). Poté plný provoz a měsíční paušál na ladění.

**Recenze** `[NAHRADIT CITACÍ]`
"Je to jako mít asistentku, která nikdy nespí a na nic nezapomene. Na poptávky odpovídám okamžitě a večery mám konečně volné."
Jméno a role: realitní makléř, anonymně `[OVĚŘIT souhlas]`

---

## 1.5 Truhlářská firma s 10 lidmi přešla z Excelu na řízený back office: nabídka za 25 minut a žádná zapomenutá poptávka

stav: koncept k doladění. Čísla jsou modelová `[ODHAD]`, nahraď skutečnými.
Klient: truhlářská výroba, 10 zaměstnanců (majitel, office manažerka, 8 lidí v dílně a na montážích), ČR
Nástroje: Airtable (CRM, zakázky, cashflow), Make a n8n (agenti a propojení), Claude, Fakturoid nebo ABRA `[OVĚŘIT]`, Slack nebo WhatsApp pro tým `[OVĚŘIT]`

**Souhrn v číslech**
- Nabídka: 2,5 hodiny na 25 minut `[ODHAD]`
- Reakce na poptávku do 15 minut místo 1 až 2 dnů
- Ušetřeno cca 80 hodin měsíčně v kanceláři `[ODHAD]`
- Přehled o dealech a cashflow v reálném čase místo Excelu
- Návratnost implementace cca 5 měsíců `[ODHAD]`

**Výchozí stav**
Poptávky chodily e-mailem, přes web, telefonem a od architektů. Zapisovaly se do Excelu nebo na papír. Nabídku sestavoval majitel večer podle odhadu z hlavy a z podobných zakázek, protože nebyl čas dohledávat podklady. Rozpracované zakázky, zálohy, splatnosti faktur a nákup materiálu se hlídaly v několika tabulkách a v hlavě. Nikdo přesně nevěděl, kolik firma v daném měsíci vydělá, ani kolik čeká na zaplacení.

**Problém a jeho cena**
- Poptávky se zodpověděly za 1 až 2 dny, část zákazníků mezitím objednala jinde.
- Příprava nabídky zabírala 2 až 3 hodiny a majitel ji dělal navečer, mimo čas na strategii a výrobu.
- Odhady z hlavy kolísaly. Jedna zakázka byla podhodnocená, jiná vyšla draho a prohrála.
- O neuzavřených nabídkách se nikdo nezajímal, protože nebyl čas na follow-up.
- Cashflow se zjišťovalo zpětně z banky.

**Řešení: back office, který běží jako u nás**
Firma používá stejný systém agentů, jaký provozujeme v Uptoai:
1. **Airtable jako zdroj pravdy.** Přechod z Excelu: poptávky, zákazníci, nabídky, zakázky, materiál a faktury jsou v propojených tabulkách. Importovali jsme historii zhruba 200 minulých zakázek (typ, rozměry, materiál, hodiny dílny, cena, marže).
2. **Agent pro příjem poptávek.** Odpoví do 15 minut a v hlase firmy: poděkuje, upřesní chybějící údaje (rozměry, materiál, termín, fotky prostoru), případně nabídne termín zaměření. Poptávka se sama založí jako deal.
3. **Agent pro odhad zakázky.** Z poptávky vyhledá nejpodobnější minulé zakázky a spočítá orientační kalkulaci: materiál, hodiny dílny, montáž, doprava a marže. Majitel dostane hotový návrh s odůvodněním ("podobné zakázky: 3, průměrná cena X"). Příprava nabídky: kontrola a drobné úpravy.
4. **Generování nabídky.** PDF v grafice firmy se rozpisem a podmínkami. Odeslání po schválení.
5. **Follow-up nabídek.** Po 3, 7 a 14 dnech odejde zdvořilé připomenutí. Deal bez reakce se po měsíci uzavře jako ztracený s důvodem.
6. **CRM, které se spravuje samo.** E-maily zákazníků se přiřazují k dealům, fáze se posouvají podle událostí (nabídka odeslána, zaměření, záloha zaplacena, montáž).
7. **Plánování dílny a materiálu.** Přijatá zakázka vytvoří úkoly pro dílnu, termín zaměření a seznam materiálu k objednání. Týdenní plán kapacity ukáže přetížení.
8. **Finance a cashflow.** Faktury a zálohy z účetního systému do Airtable, upomínky před splatností a po ní, týdenní přehled: kolik se čeká na zaplacení, co firma vyfakturuje a kolik zbývá po nákladech.
9. **Ranní brief majitele.** V 7:00 jedna zpráva: nové poptávky, nabídky k odeslání, dnešní montáže, faktury po splatnosti, výhled cashflow na 30 dnů.

Zásady: nabídku a cenu vždy schvaluje majitel, agent mu připraví 90 % práce. Všechny kroky jsou zalogované a po nasazení se kalkulace průběžně učí z nových uzavřených zakázek.

**Kolik času to ušetří** `[ODHAD]` (měsíčně)
| Činnost | Před | Po | Ušetřeno |
|---|---|---|---|
| Příprava nabídek (20 měsíčně) | 50 h | 8 h | 42 h |
| Správa CRM, Excelu a follow-upy | 30 h | 8 h | 22 h |
| Faktury, upomínky, přehled cashflow | 20 h | 6 h | 14 h |
| Plánování materiálu a dílny | 12 h | 6 h | 6 h |
| Celkem | | | cca 84 h |

**Analýza nákladů** `[ODHAD, ceny OVĚŘIT]`
| Položka | Částka |
|---|---|
| Hodnota ušetřeného času: 84 h × 450 Kč/h | cca 37 800 Kč měsíčně |
| Méně ztracených poptávek: 1,5 zakázky měsíčně × 85 000 Kč × marže 25 % | cca 31 900 Kč měsíčně |
| Přínos celkem | cca 69 700 Kč měsíčně |
| Implementace (jednorázově) | 180 000 Kč |
| Paušál Uptoai + nástroje (Airtable, Make, API) | 28 000 + 4 000 = 32 000 Kč měsíčně |
| Čistý přínos | cca 37 700 Kč měsíčně |
| Návratnost implementace | 180 000 / 37 700 = cca 4,8 měsíce |
| Neprovedený nábor administrativy na poloviční úvazek | až cca 20 000 Kč měsíčně navíc, nezapočteno |

**Konkrétní přínosy**
- Odpověď na poptávku do 15 minut, firma už neztrácí zákazníky kvůli zpoždění.
- Nabídka za čtvrt hodiny práce místo dvou a půl, z kalkulací podložených vlastními daty.
- Cena odpovídá reálným nákladům, méně podhodnocených zakázek.
- Každá nabídka má follow-up, nic nezůstane ležet.
- Majitel vidí dealy, kapacitu dílny i cashflow na jednom místě.
- Majitel se místo večerního psaní nabídek věnuje strategii, klíčovým zákazníkům a rozvoji firmy.
- Firma může růst bez nárůstu administrativy.

**Jak probíhala spolupráce**
Dva týdny audit a převod dat z Excelu do Airtable, čtyři týdny postupné nasazení agentů (příjem poptávek, odhad, nabídky, follow-up, cashflow). Každý modul měl týden zkušebního provozu, kdy majitel schvaloval všechny výstupy. Po spuštění měsíční paušál na údržbu, ladění kalkulací a nové automatizace.

**Recenze** `[NAHRADIT CITACÍ]`
"Dřív jsem nabídky psal po večerech a pořád jsem něco hledal v Excelu. Teď mám přehled o zakázkách i penězích a na poptávky se ozveme dřív než kdokoli jiný. Uptoai jsme si vybrali správně."
Jméno a role: majitel truhlářské firmy, anonymně `[OVĚŘIT souhlas]`

---

# 2. Done

(zatím nic)
