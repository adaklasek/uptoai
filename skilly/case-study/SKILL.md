---
aliases: [case-study]
name: case-study
description: Tvorba případové studie Uptoai z reálného projektu automatizace (rozhovor, anonymizace, čísla, výstupy pro web, nabídku a LinkedIn). Použij, když Adam chce případovou studii nebo referenci.
---

# Případová studie

Případová studie je hlavní prodejní nástroj nabídky "Provozní automatizace na paušál". Čte ji ředitel nebo majitel firmy s 10 až 100 lidmi. Musí za 60 sekund pochopit: měli stejný problém jako my, tohle udělali, tolik to ušetřilo.

## 1. Než začneš (stopky)
- **Výchozí je anonymní studie** (rozhodnutí Adama 29.11.2026): klient popsaný oborem, zemí a velikostí ("přední česká marketingová agentura, 40 lidí"), důkazy jako anonymizované screenshoty a čísla. Detaily jen na vyžádání potenciálního klienta.
- **Souhlas klienta.** Studie se jménem jen s písemným souhlasem. Bez souhlasu jen anonymní verze. U projektů, které Adam dělal jako zaměstnanec nebo dodavatel jiné firmy (např. FORECOM), musí být ověřené, že smlouva dovoluje použít práci jako referenci. Když to není jisté, studii připrav jako koncept a označ "nepublikovat do ověření smlouvy".
- **Žádné vymyšlené číslo.** Každé číslo (hodiny, Kč, počty) má zdroj: Adam, klient, data z nástroje. Odhad smí být jen označený jako odhad a s výpočtem.
- **Důvěrné údaje nikdy:** jména klientů klienta, interní ceny, obrat, osobní údaje zaměstnanců, screenshoty s daty.

## 2. Podklady (rozhovor s Adamem, max 10 otázek najednou)
1. Jaká firma (obor, počet lidí, země), kdo byl zadavatel (role)?
2. Jak to fungovalo před automatizací? Kdo co dělal ručně, jak často, kolik času týdně?
3. Co to stálo nebo kazilo (zapomenuté úkoly, zpožděné onboardingy, ztracené dealy, chyby)?
4. Co jsme postavili? Nástroje (HubSpot, Make, n8n, Slack, Teamwork, Drive, Airtable, Claude) a tok kroků.
5. Jak dlouho trvala implementace a kdo ji stavěl?
6. Výsledky v číslech: ušetřené hodiny týdně, rychlost (dny na hodiny), chybovost, počet zpracovaných případů.
7. Co se změnilo pro lidi ve firmě? Citace zadavatele (doslovně, se souhlasem).
8. Co běží dál (údržba, nové automatizace, paušál)?
9. Smí se uvést jméno firmy? Logo? Jméno a role citované osoby?
10. Co bylo nejtěžší a jak jsme to vyřešili?

Když je k dispozici Airtable (Clients `tblo7xClSBenPpmA5`, Projects `tblQz7JsE0cywGm6B`), načti z něj, co jde, a ptej se jen na zbytek.

## 3. Struktura studie (dokument)
1. **Nadpis s výsledkem:** "Profesní firma s 40 lidmi zkrátila založení klienta z 2 dnů na 15 minut" (obor, velikost, výsledek). Ne název nástroje.
2. **Souhrn v 3 číslech** (karta nahoře): např. 12 h týdně ušetřeno, 0 zapomenutých onboardingů, 3 týdny implementace.
3. **Výchozí stav:** 3 až 5 vět, konkrétní ruční kroky.
4. **Problém a jeho cena:** co to stálo v čase, penězích, chybách.
5. **Řešení:** tok jako diagram (spouštěč, kroky, výstup) a krátký popis každé automatizace. Nástroje uveď až tady.
6. **Výsledky:** čísla před a po v tabulce.
7. **Citace** zadavatele (když je souhlas).
8. **Jak spolupráce probíhá:** audit, implementace, paušál (odkaz na nabídku).
9. **CTA:** "Chcete zjistit, kolik hodin týdně by se dalo ušetřit u vás? Rezervujte 30minutový audit" (Calendly https://calendly.com/adaklasek/meet).

Délka: 1 strana (do 450 slov) plus diagram. Styl: věcně, česky, bez AI patosu (pravidla A9 a A10 v [[demo-web-standards]] platí i tady), bez em dashů.

## 4. Výstupy (vždy všechny)
1. **Dokument** (Docs artifact, export do PDF pro nabídku).
2. **Stránka na webu** `uptoai.cz/reference/<slug>/` s JSON-LD (Article) a odkazem z `/reference/`. Publikovat jen se souhlasem, jinak větev a PR k review.
3. **LinkedIn příspěvek** (150 až 250 slov) z pohledu Adama: problém, řešení, číslo, otázka na konec.
4. **Odstavec do nabídky a e-mailu** (3 věty), který Mail agent a nabídka mohou použít.
5. Záznam do Airtable Clients nebo Projects: pole s odkazem na studii, pokud existuje.

## 5. Kontrola před odevzdáním
- [ ] Souhlas a smlouva ověřené, nebo je studie označená jako koncept
- [ ] Každé číslo má zdroj nebo je označené jako odhad s výpočtem
- [ ] Nadpis obsahuje výsledek, ne nástroj
- [ ] Žádné důvěrné údaje
- [ ] Žádný AI patos, žádné em dashe
- [ ] Všech 5 výstupů hotových
