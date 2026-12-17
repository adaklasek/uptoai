---
typ: návrh
stav: návrh (Adam rozhoduje o bodech označených ROZHODNUTÍ)
---

# Návrh systému obsahu

Cíl v jedné větě: jedna myšlenka vstoupí, z ní vznikne balík assetů, sází se v Canvě podle šablon, Adam schválí přesunem a Buffer posty naplánuje. Adam dělá hlas a schválení. Zbytek jde přes agenty.

## 1. Tři vstupy

### a) Grafické podklady (zdroje)

Fotky, krátká videa, textury a pozadí. Zdroje, ze kterých se stahuje:
- **Unsplash** (fotky, pozadí, příroda a vesmír). Klíč `UNSPLASH_ACCESS_KEY` už je nastavený.
- **Pexels** (fotky a krátká videa).
- **Pixabay** (záloha pro videa).

Témata podle Adamova zadání:
- pozadí: vesmír, příroda, voda, světlo (pro sklo a průsvitné panely),
- mindset škálování: cesta, horizont, žebřík, hory,
- práce a technika: ruce u notebooku, abstraktní toky dat, uzly a linky.

Zakázáno: identifikovatelné lidé bez souhlasu, loga třetích stran, obrázky s textem (text se sází v Canvě).

Kde to leží:
- Jedna složka na Google Drive v hubu, `Podklady/Zdroje`, a v ní `index.csv` se sloupci `soubor, zdroj (URL), licence, tagy, použito v`. Licence se zapisuje při stažení, ne z paměti. Unsplash i Pexels dovolují komerční použití bez uvedení autora, ale zápis do indexu je jediný způsob, jak to ověřit za půl roku.
- Do Canvy jdou jen podklady, které se budou opakovaně používat, do složky `LOGOS AND OTHER GRAPHICS`. Ostatní se stahují na vyžádání. Canva struktura složek je pevná, agent nezakládá nové.

Adam navrhoval nahrát rovnou 150 obrázků. Doporučuju menší sadu, 40 až 60 kusů podle témat, protože index se hůř udržuje u většího počtu a Canva vyhledávání u 150 kusů bez tagů moc nepomáhá.

### b) Brand manuál

Zdrojem pravdy zůstává `skilly/brand-uptoai/SKILL.md` (logo, barvy, písmo, styl obrázků). Doplňuju tři věci, které v něm chybí.

**Dvě rodiny šablon, ne jedna.**
- **Papír** (platí dnes): krémový papír, EB Garamond s kurzívou, Inter, zvýrazňovač `#DDF7A1`. Viz `obsah/social-workflow.md`.
- **Sklo** (nový směr od Adama): iOS styl, průsvitné panely a rozmazané pozadí, jemné vlnky, bubliny pro tlačítka a CTA. Nový, zatím netestovaný.

ROZHODNUTÍ (Adam): Sklo přidat jako třetí řadu vedle Papíru, nebo ho použít jako náhradu? Doporučuju přidat, otestovat na 3 postech a teprve pak rozhodnout. Papír má hotové šablony a nic se nerozbije.

**Dva písma v repu, jeden systém.** SKILL uvádí Fraunces, Inter a JetBrains Mono. Papír používá EB Garamond a Inter. Obojí je v Canvě. ROZHODNUTÍ: buď sjednotit na jednu sadu pro každou rodinu (Papír: EB Garamond + Inter, Sklo: Inter + JetBrains Mono), nebo nechat Fraunces jen pro web. Doporučuju druhou variantu: každá rodina má jeden serif a jeden sans, a SKILL se upraví podle toho.

**Prvky (komponenty pro Canvu).**
- Logo: šestiúhelník, jen v bílé a tmavé verzi, volný prostor aspoň polovina výšky.
- Tlačítka: pill tvar, u Skla průsvitné s rozmazaným pozadím, u Papíru plné zelené `#1F6B3A`.
- Bubliny a panely: u Skla jeden typ (světlé sklo s 1 px okrajem), žádné gradienty navíc.
- Ikony: jednotná čára 2 px.
- CTA pás: spodní 120 px slidu, vždy stejná pozice (follow, komentář `AI`, uložit).

### c) Myšlenky

Viz třetí dokument `03 Myšlenky a proč je agent nebere`. Krátce: nápady v Obsidianu existují, ale jen jeden agent je čte a ten dnes neběží.

## 2. Tok výroby

1. **Vstup:** myšlenka z Obsidianu (`- [ ]`), měsíční hlasová session, nebo podklad od agenta.
2. **Balík:** z jedné myšlenky agent připraví podklad v `obsah/social/podklady/` a rozbalí ho na 1 karusel, 1 LinkedIn post, 1 krátký text pro Ester a 3 hooky pro outreach. Šablona podle `obsah/grafika/00-sablony.md`.
3. **Podklady:** agent vybere 1 až 3 obrázky ze `Podklady/Zdroje` podle tagů a zapíše je do `index.csv` jako `použito v`.
4. **Sazba:** kopie šablony z `01_TEMPLATES` do `02_WORKINGS`, číslovaný název. Žádné nové šablony bez schválení.
5. **Schválení:** Adam komentuje v Canvě, nebo přesune do `03_APPROVED`. Dnes je to jediný krok, který dělá člověk.
6. **Publikace:** Buffer, `addToQueue`, Instagram a LinkedIn. Po naplánování přesun do `04_PUBLISHED`, který slouží jako banka inspirace.

## 3. Měsíční hlasová session (jediná věc, kterou dělá jen Adam)

Jednou měsíčně, 60 minut, procházka s diktafonem (nebo ElevenLabs, pokud to Adam chce). Pět otázek adaptovaných z workshopu:

1. Co je na AI, co o ní tvoji klienti myslí špatně?
2. Jaké běžné pravidlo ve tvém oboru porušuješ a proč?
3. Co jsi ve firmě udělal, co by na internetu nikdo nenašel?
4. Co bys hájil v podcastu zítra, i když se to nemusí líbit?
5. Co tě tento měsíc v práci naštvalo nebo zaskočilo?

Přepis jde do Obsidianu do `Uptoai/Nápady/Hlasová session/YYYY-MM.md`. Agent z něj udělá balík z bodu 2 výše. Tím se splní Adamovo „svůj hlas, svoje videa, svoje věci“.

## 4. Prvních 20 kusů (plán, ne hotové)

Cíl je 20 hezkých kusů, které dávají smysl. Pak už jen replikace a nové nápady.

| Počet | Typ | Téma | Pozadí a grafika | Šablona |
|---|---|---|---|---|
| 6 | Karusel | Mindset škálování (dělat méně, systémy místo úsilí) | příroda, horizont, cesta | Papír knihovna |
| 4 | Karusel | Praktický návod z AI (jeden nástroj, jeden výsledek) | abstraktní toky dat, ruce u notebooku | Papír karusel |
| 4 | Test Skla | Stejné 4 posty znovu ve Sklu (A/B podle reakcí) | vesmír, voda, světlo | Sklo (nová) |
| 3 | Reel obálka | Krátké videa z Pexels s textem v Canvě | příroda, město | Obálka reelsu |
| 3 | CTA kus | Follow + komentář AI, jeden na každý měsíc | jednolitá barva, logo | Tma |

Pozor na čísla. Ke každému kusu se píše jen to, co jde doložit. Žádné „přes 1000 firem“ a žádné výsledky klientů, dokud k tomu není písemný souhlas.

## 5. Co jsem vzal z Canva kopie Founder OS deck (10 z 29 slidů přečteno)

- **Tabulka týmu podle měsíčního zisku** (od 0 do 15 000 USD sám, pak postupně copywriter, social manager, closer, designer). Slouží jako orientace pro budoucí nábor, ne jako cíl.
- **Delegation formula:** měsíční náklad na nového člověka dělený jednotkovým příspěvkem = počet prodaných jednotek na break-even. Použitelné, až budeme něco najímat. Dnes není potřeba.
- Zbylých 19 slidů jsem nečetl. Pokud v nich je něco, co chceš z kopie vzít, řekni, který slide.

## 6. Co dál (pořadí)

1. Adam: ano na Rulebook (`01`), ano na Sklo jako test, rozhodnutí o fontech.
2. Adam: pošle hlasovou session za tento měsíc (klidně jen 3 odpovědi, zbytek doplní agent).
3. COO: založí složku `Podklady/Zdroje` v Drive a `index.csv`, stáhne prvních 40 kusů podle tabulky v bodě 4.
4. Social agent: viz `03`, nejdřív zapnout rutinu.
