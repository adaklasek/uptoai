---
slug: pet-automatizaci-pro-freelancera
format: karusel
platforma: instagram
sablona: papir
pilir: Quick win
cil: ulozit + sledovat + komentar AI
lead_magnet: pet-automatizaci (PDF Pet automatizaci, krok za krokem)
stav: ke-grafice
---

# 5 automatizací, které ušetří freelancerovi 4 hodiny týdně

## 1. Pro koho a jaký problém
Freelancer, který sám dělá zakázky, fakturaci, poptávky i reporty a večer dopisuje administrativu. Chce vědět, co si nastavit jako první.

## 2. Hook
Vybraný (od Adama): **„Jsi freelancer? Tady je 5 automatizací, které ti ušetří 4 hodiny týdně!“**
Podtitul: „Nastavíš si je za jedno odpoledne a vrátí ti hodiny každý týden.“

## 3. Hodnota: všech 5 automatizací rozepsaných
| # | Automatizace | Tok | Ušetří | Výpočet |
|---|---|---|---|---|
| 1 | Faktury samy do účetnictví | Gmail (faktura v příloze) → Make → Fakturoid | 50 min týdně | 10 faktur × 5 min |
| 2 | Poptávky s odpovědí do 5 minut | Gmail (poptávka) → Claude (návrh odpovědi) → Airtable (zápis) | 40 min týdně | 8 poptávek × 5 min |
| 3 | Upomínky po splatnosti | Tabulky (faktury) → Make → Gmail (upomínka) | 40 min týdně | 4 upomínky × 10 min |
| 4 | Schůzka rovnou do úkolů | Přepis schůzky → Claude (shrnutí) → Notion (úkoly) | 45 min týdně | 3 schůzky × 15 min |
| 5 | Týdenní report klientům | Tabulky (data) → Claude (shrnutí) → Gmail (pátek 16:00) | 60 min týdně | 3 klienti × 20 min |

Součet: 50 + 40 + 40 + 45 + 60 = **235 min týdně = skoro 4 hodiny**. Za rok 235 min × 52 = 12 220 min = **zhruba 200 hodin**. Všechna čísla jsou odhad, v textu je to řečeno.

Jak každou nastavit (jedna věta na slide, plný návod je v PDF za komentář AI):
1. Make: modul „Watch emails“ v Gmailu s filtrem na přílohu, modul Fakturoid založí doklad, Claude přečte částku a splatnost.
2. Claude z textu poptávky napíše návrh odpovědi do konceptu, Airtable si zapíše klienta a datum.
3. Make každé ráno projde tabulku, u faktur po splatnosti uloží do Gmailu koncept upomínky. Ty jen schválíš.
4. Claude z přepisu vytáhne úkoly a termíny, Notion je založí.
5. Make v pátek načte tabulku, Claude napíše shrnutí, Gmail uloží koncept pro klienta.

## 4. Slidy
Viz JSON níže (8 slidů: hook, 5 automatizací, součet, CTA).

## 5. CTA
Ulož si příspěvek, sleduj profil (už možná nikdy neuvidíš), napiš AI do komentáře a pošlu návod krok za krokem na všech 5.

## 6. Popisek IG
Jsi freelancer a pořád ti utíká čas na administrativu? 5 automatizací, které si nastavíš za jedno odpoledne a které ti vrátí zhruba 4 hodiny týdně.

1. Faktury samy do účetnictví (50 min)
2. Poptávky s návrhem odpovědi (40 min)
3. Upomínky po splatnosti (40 min)
4. Schůzka rovnou do úkolů (45 min)
5. Týdenní report klientům (60 min)

Čísla jsou odhad: počet úkonů × minuty na jeden. U tebe vyjdou jinak, ale směr je stejný.

Chceš návod krok za krokem na všech pět? Napiš do komentáře AI a pošlu ti ho do zpráv.
Ulož si příspěvek, ať se ti neztratí. A sleduj mě, tenhle profil už možná nikdy neuvidíš.

#automatizace #freelancer #ai #produktivita #podnikani

## 7. Ověření
Make má moduly pro Gmail (Watch emails), Google Sheets, Airtable, Notion i Anthropic Claude. Fakturoid v Make je dostupný jako aplikace. U automatizace 4 je „přepis schůzky“ záměrně obecný: zdrojem může být Meet, Zoom nebo diktafon. Nic z toho se neslibuje jako hotové tlačítko, jde o postup.

```json
{"sablona":"papir","format":"karusel","slides":[
 {"type":"hook","title":"Jsi *freelancer*? Tady je ==5 automatizací==, které ti ušetří 4 hodiny týdně!","size":100,"subtitle":"Nastavíš si je za jedno odpoledne a vrátí ti hodiny každý týden."},
 {"type":"point","n":1,"title":"Faktury samy *do účetnictví*","chain":[{"icon":"gmail","label":"Faktura v e-mailu"},{"icon":"make","label":"Automatizace"},{"icon":"fakturoid","label":"Účetnictví"}],"saves":"Ušetří *50 min* týdně","body":"10 faktur týdně × 5 min přepisování. Make najde přílohu, Claude přečte částku a splatnost, doklad se založí sám."},
 {"type":"point","n":2,"title":"Poptávky s odpovědí *do 5 minut*","chain":[{"icon":"gmail","label":"Poptávka"},{"icon":"claude","label":"Návrh odpovědi"},{"icon":"airtable","label":"Zápis klienta"}],"saves":"Ušetří *40 min* týdně","body":"8 poptávek týdně × 5 min. Odpověď ti čeká v konceptech, ty ji jen zkontroluješ a odešleš."},
 {"type":"point","n":3,"title":"Upomínky *po splatnosti*","chain":[{"icon":"gsheets","label":"Tabulka faktur"},{"icon":"make","label":"Hlídá termíny"},{"icon":"gmail","label":"Upomínka"}],"saves":"Ušetří *40 min* týdně","body":"4 upomínky týdně × 10 min. Každé ráno se projde tabulka a po splatnosti vznikne koncept zdvořilé upomínky."},
 {"type":"point","n":4,"title":"Schůzka *rovnou do úkolů*","chain":[{"icon":"gmeet","label":"Přepis schůzky"},{"icon":"claude","label":"Shrnutí"},{"icon":"notion","label":"Úkoly"}],"saves":"Ušetří *45 min* týdně","body":"3 schůzky týdně × 15 min psaní zápisu. Claude vytáhne úkoly i termíny a Notion je založí."},
 {"type":"point","n":5,"title":"Týdenní report *klientům*","chain":[{"icon":"gsheets","label":"Data"},{"icon":"claude","label":"Shrnutí"},{"icon":"gmail","label":"Pátek 16:00"}],"saves":"Ušetří *60 min* týdně","body":"3 klienti × 20 min. V pátek se načtou čísla, Claude napíše shrnutí a ty ho odešleš."},
 {"type":"result","big":"4 h","title":"týdně zpátky","body":"50 + 40 + 40 + 45 + 60 = 235 min týdně. Za rok zhruba 200 hodin. Je to odhad, u tebe vyjde trochu jinak."},
 {"type":"cta","title":"Chceš návod *krok za krokem* na všech 5?","size":84,"lines":[{"icon":"save","text":"Ulož si tenhle příspěvek, ať se ti neztratí"},{"icon":"follow","text":"Tenhle profil už možná nikdy neuvidíš. Sleduj mě, ať ti další tipy s AI neuniknou"},{"icon":"comment","text":"Napiš *AI* do komentáře a pošlu ti návod"}]}
]}
```
