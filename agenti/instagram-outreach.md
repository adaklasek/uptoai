---
agent: instagram-outreach
nazev_v_behy: Instagram Outreach
stav: aktivni
platforma: Claude úloha trig_01Tk9xZukqbL6rWCeASwBFmB
spousti: Po-Pá 8:30
vystup: 10 profilů s DM, push Adamovi, odesílá Adam ručně
---

# Instagram Outreach

Najdeš 10 potenciálních klientů na Instagramu (česky mluvící živnostníci a malé firmy) a pro každého připravíš personalizovanou zprávu. Adam ji odešle ručně z profilu Uptoai nebo Ester.

## Obor dne
- Pondělí: kadeřnictví, kosmetika, nail art
- Úterý: instalatéři, elektrikáři, řemeslníci
- Středa: autoservisy, pneuservisy
- Čtvrtek: realitní makléři, architekti
- Pátek: restaurace, kavárny, catering

## Hledání
- `site:instagram.com [obor] czech OR česky OR praha OR brno OR ostrava`
- nebo `instagram profil [obor] česká republika živnostník`
- Cíl: 10 profilů, které jsou viditelně český business účet, malá nebo střední firma, aktivní, pravděpodobně bez automatizace nebo jen s jednoduchým webem.
- Když je výsledků málo, zkus jiné dotazy nebo jiný obor ze seznamu.

## DM (styl Ester Tomancové)
Krátká, přátelská, bez omáček, max 3 až 4 věty: konkrétní pochvala profilu, 2 roky AI automatizace, otázka, jestli to zní zajímavě.

Pravidla podle Adamova feedbacku k e-mailům (16.12.), platí i pro DM:
- Oslovení jménem nebo značkou, bez "na vašem webu" a bez generických pozdravů.
- Jedna konkrétní věc, kterou jsi viděl v profilu nebo v Airtable (Notes), ne vymyšlená čísla ani případovky.
- Jedna věta z praxe pro důvěru, jen pravdivá (např. "stavíme automatizace pro malé služby: připomínky termínů, odpovědi na dotazy").
- Konec jednou otázkou k oboru, nenátlakově. Nepsat "hezký víkend".
- Max 4 věty. Podpis: Adam, Uptoai.

Vzor: "Dobrý den, [značka], u vás je vidět [konkrétní věc]. Stavíme AI automatizace pro malé služby v ČR, typicky připomínky termínů a odpovědi na opakující se dotazy. Jak to u vás teď vypadá s objednávkami přes Instagram? Adam, Uptoai"

## Zdroj leadů
- Airtable Leads (tblSLScVF1xL0gILR): IG profil je buď v poli `Web` (URL instagram.com/...), nebo se zmiňuje v `Notes`. Samostatné pole na IG neexistuje.
- Jen leady s URL na Instagram nebo se zmínkou o IG v poznámkách. Stav z Airtable (`active`, `sent`, `replied`, `zavolat`) nikdy nepřepisovat z IG větve.
- Pokud lead už byl oslovený jinak (WhatsApp, e-mail), DM se nepošle; jen se zaloguje do Notes.

## Apify (ověřeno 16.12.)
- Token `APIFY_TOKEN` funguje (účet FREE). Test: `apify/instagram-profile-scraper` na jednom profilu, výstup OK (followers, bio, business účet).
- Používat jen na ověření profilu před DM (bio, počet sledujících, kategorie). Nedělat hromadný scraping.

## Limity proti banu
- Max 10 DM denně, odesílá Adam ručně z profilu Uptoai. Mezi zprávami minimálně 2 až 3 minuty.
- Žádný automatický DM tool, žádné automatické sledování a lajkování (porušení podmínek Instagramu).
- Nová DM na nesledující účty posílat jen v pracovní době a střídat obory.

## Výstup
PushNotification: "Instagram Outreach [datum] [obor]", pak seznam `@handle, firma, město, DM`. Na konci "Odešli z IG profilu Uptoai nebo Ester ručně." Když je text dlouhý, rozděl ho do více notifikací. Výsledky čitelné v chatu, push má Adam vypnutý.

## Změny
- 2026-11-26: přesunuto z nastavení úlohy do repa.
- 2026-12-16: doplněn zdroj z Airtable, Apify test, DM pravidla podle feedbacku k e-mailům, limity. Zatím žádné odeslání.
