# Automatizace eFaktúry (Slovensko, od 1. 1. 2027)

Know-how poznámka: příležitost, jak ji plně zautomatizovat a jak z toho udělat balíček, který prodáváme. Stav k 10. 12. 2026. Fakta jsou ze zdrojů dole, co je odhad nebo nápad, je označené `[NÁVRH]` nebo `[OVĚŘIT]`.

## 1. Příležitost jednou větou

Od 1. 1. 2027 musí slovenští plátci DPH vystavovat, odesílat i přijímat faktury mezi firmami jako strukturovaná data přes síť Peppol, přes certifikovaného poskytovatele doručovací služby ("digitální poštář"). PDF v e-mailu nestačí. Hodně firem to nechá na poslední chvíli, a kdo to nestihne, má problém s fakturací i s DPH.

## 2. Co o povinnosti víme (ověřeno ve zdrojích)

- Účinnost od 1. 1. 2027, doručování přes Peppol a certifikované poskytovatele (PDS). Seznam poskytovatelů vede finanční správa. Fakturoid mezi nimi je.
- Model: výměna faktur přes Peppol a hlášení údajů finanční správě při vystavení. Formát je strukturované XML (Peppol BIS Billing a slovenská specifikace SK TDD).
- Příjem eFaktúr musí umět každý podnikatel na Slovensku, odesílat povinně plátci DPH.
- Certifikovaný poskytovatel se dá používat přes účetní program, webovou nebo mobilní aplikaci a u některých poskytovatelů i přes API (např. Qvalia nabízí web, API a integrace).
- Dobrovolně šlo systém používat už od 2. čtvrtletí 2026. Infrastruktura finanční správy je podle oznámení z 21. 8. 2026 hotová.
- `[OVĚŘIT]` Slibované "měkké přistání" u sankcí od 1. 1. do 31. 3. 2027 (zmiňuje jeden přehled z roku 2025). Před použitím v prodeji ověřit na finanční správě.
- `[OVĚŘIT]` Zákonná doba archivace e-faktur a přesné podmínky pro české firmy. Český podnikatel je dotčený jen se slovenskou provozovnou nebo DPH registrací na Slovensku.

## 3. Pro koho to prodávat

Realisticky nejsilnější cílovka:
1. Slovenské firmy (10 až 100 lidí) se stovkami faktur měsíčně a vlastním ERP, kde "zapnout poštáře v aplikaci" nestačí.
2. České firmy se slovenskou dceřinkou nebo provozovnou registrovanou k DPH.
3. Účetní a fakturační kanceláře, které obsluhují slovenské klienty (jeden balíček, mnoho klientů).

Menší freelanceři si vystačí s Fakturoidem a naším návodem zdarma. Slouží jako vstupní lead magnet, ne jako zákazník balíčku.

## 4. Jak to plně zautomatizovat (cílová architektura)

Zásada: neděláme vlastního poštáře (to je certifikace). Napojíme se na certifikovaného poskytovatele a kolem něj postavíme automatizaci, kterou za klienta dřív dělali lidé.

**A) Příprava dat (jednorázově)**
Hromadná kontrola číselníku odběratelů a dodavatelů: IČO, DIČ nebo IČ DPH, adresa, e-mail, příznak plátce. Chybějící údaje doplní AI z veřejných registrů a zbytek jde klientovi ke schválení. Výstup: čistý číselník a seznam rizikových odběratelů.

**B) Odchozí faktury (vystavení až doručení)**
1. Faktura vznikne v klientově systému (Fakturoid, Pohoda, Money, ERP).
2. n8n workflow ji zachytí, zkontroluje povinná pole a pravidla (součet, měna, DPH, odběratel je slovenský plátce).
3. Odešle ji přes PDS (nativně v programu, nebo přes API poskytovatele).
4. Sleduje stav doručení. Neúspěšné doručení: automatická oprava, nebo upozornění s přesným důvodem.
5. Archivuje fakturu a potvrzení do úložiště a zapíše stav do Airtable.

**C) Přijaté faktury**
1. Příchozí eFaktúra z PDS se přes webhook nebo API dostane do n8n.
2. AI (Claude) navrhne předkontaci, středisko a zakázku, a porovná s objednávkou nebo smlouvou.
3. Neobvyklé věci (jiná částka než v objednávce, nový dodavatel, duplicita) jdou ke schválení do e-mailu nebo Slacku, běžné se zaúčtují samy.
4. Zápis do účetnictví klienta přes API nebo import.
5. Upomínky a hlídání splatnosti.

**D) Dohled a reporty**
Týdenní report a dashboard (Airtable nebo Sheets): počet odeslaných a přijatých, chybovost, průměrná doba doručení, nezaplacené po splatnosti, faktury čekající na schválení. Chodí automaticky každý týden (stejný princip jako náš Prompt na pátek).

**E) Provoz**
Hlídání výpadků poskytovatele, změn ve specifikaci finanční správy a aktualizace workflow. Právě tohle je důvod pro retainer.

## 5. Balíček `[NÁVRH]`

Ceny navazují na ceník agentury (implementace od 45 000 Kč, retainer od 18 000 Kč měsíčně, training od 12 000 Kč). Rozsah a ceny je potřeba po prvním pilotu přepočítat.

| Balíček | Co obsahuje | Cena |
|---|---|---|
| **eFaktúra Check** | Audit připravenosti: číselník, výběr PDS, napojení systému, plán do 31. 12. Hotovo za 1 až 2 týdny, výstup je zpráva a seznam kroků. | od 12 000 Kč jednorázově |
| **eFaktúra Autopilot Start** | Odchozí faktury (B) a dohled (D) pro jeden fakturační systém. | od 45 000 Kč + od 18 000 Kč měsíčně |
| **eFaktúra Autopilot Plus** | Start + přijaté faktury (C) s AI předkontací a schvalováním, napojení na účetnictví. | od 80 000 Kč + od 25 000 Kč měsíčně |
| **Pro kanceláře** | Plus pro více klientů s jednou správou, cena za klienta. | individuálně |

Poplatky poskytovatele doručovací služby (např. u Fakturoidu 2 Kč bez DPH za doklad nad měsíční limit) platí klient zvlášť.

Prodejní argument: klient přestane řešit "co když poštář nedoručí a my to zjistíme za měsíc". Fakturace běží, chyby se ohlásí hned a nikdo nic nepřepisuje.

## 6. Jak to prodáváme (trychtýř)

1. Příspěvky na LinkedIn a Instagramu (eFaktúra post, Canva `DAHdUU9tAus`).
2. Lead magnet zdarma: návod a prompt na `uptoai.cz/zdarma/efaktura-slovensko/`.
3. Výzva na konci: zdarma schůzka přes Calendly.
4. Na schůzce nabídnout **eFaktúra Check** jako levný vstup, z něj Autopilot.
5. Outreach (po zahřátí domény): slovenské firmy a kanceláře, kde je faktur hodně. Nástroj explee.org (zkušební verze) otestovat na tomto segmentu.

## 7. Rizika a co ověřit dřív, než to začneme prodávat

- Nejsme poradci pro daně a právo, ve všech materiálech to říkat (už je na stránce).
- Ověřit u 2 až 3 poskytovatelů PDS, jestli mají veřejné API pro odesílání i příjem a za jakých podmínek (sandbox, cena, partnerský program).
- Ověřit, co jde nativně ve Fakturoidu, Pohodě a Money, ať neprodáváme to, co klient dostane zdarma.
- GDPR: dohoda o zpracování, kam se ukládají faktury, přístupy jen na nutné minimum.
- Konkurence: velcí poskytovatelé (Qvalia a další) a účetní programy budou nabízet vlastní integrace. Naše výhoda je čeština a slovenština, rychlost a automatizace procesu kolem faktury, ne samotné doručení.
- Realisticky `[ODHAD]`: poptávka přijde hlavně v prosinci a v lednu. Po 1. 1. se z toho stane servis a provoz, takže retainer je důležitější než jednorázová cena.

## 8. Další kroky

1. Projít dokumentaci 2 až 3 PDS a zapsat, co umí API (půl dne).
2. Postavit demo v n8n nad testovacím provozem Fakturoidu (prosinec, testovací e-faktury jsou zdarma).
3. Sepsat jednostránkovou nabídku **eFaktúra Check** a dát ji na web.
4. Připravit seznam 30 slovenských firem a kanceláří pro oslovení.
5. Po pilotu doladit ceny.

## Zdroje

- Fakturoid, [Peppol na Slovensku](https://www.fakturoid.cz/blog/2026/11/30/peppol-na-slovensku) a [nápověda k eFaktúře](https://www.fakturoid.cz/podpora/faktury/elektronicka-fakturace-slovensko-peppol)
- KPMG Slovensko, [Elektronická fakturácia](https://kpmg.com/sk/sk/sluzby/danove-poradenstvo/elektronicka-fakturacia.html)
- Peppol, [profil Slovenska](https://peppol.org/learn-more/country-profiles/slovakia/) (odkazy na finanční správu a seznam poskytovatelů)
- Qvalia, [Slovakia eFaktúra](https://qvalia.com/slovakia-e-invoicing-efaktura-digital-postman-peppol-solutions/) (příklad poskytovatele s API)
- Fonoa, [infrastruktura eFaktúry](https://www.fonoa.com/resources/blog/slovakia-efaktura-infrastructure-e-invoicing)
- Lookuptax, [eFaktúra](https://lookuptax.com/docs/einvoicing/efaktura-einvoicing-slovakia)

Související: [[00 Uptoai]], [[case-studies]]
