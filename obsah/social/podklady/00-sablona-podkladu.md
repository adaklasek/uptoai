# Šablona obsahového podkladu (content brief)

Každý post (karusel, reel, jednotlivý obrázek, story) má nejdřív **podklad**. Teprve z něj se dělá grafika. Autor podkladu je Social Media agent, grafiku z něj sází Grafik bez dalšího vymýšlení obsahu. Soubor: `obsah/social/podklady/<slug>.md`, render: `python3 social/sablony/render_post.py obsah/social/podklady/<slug>.md social/ig/<slug>`.

Základní pravidlo: **v podkladu je všechno rozepsané doslova**. Když je karusel „5 automatizací“, podklad obsahuje všech 5 automatizací s názvem, krokem, nástroji, časem a výpočtem. Grafik nic nedoplňuje, jen sází. Chybí-li v podkladu cokoliv, vrací ho autorovi.

## Struktura souboru

```
---
slug: <slug>
format: karusel | reel | jeden-obrazek | story
platforma: instagram + linkedin (popisek pro každou síť zvlášť)
sablona: papir | tma
pilir: <z rotace>
serie: <volitelně>
cil: co má čtenář po postu udělat (uložit, sledovat, napsat AI)
lead_magnet: <slug nebo ne>
zdroj: adam | inspirace | replikace
stav: koncept | ke-grafice | v-canve | ke-schvaleni | schvaleno | publikovano | pozastaveno
---

# <Téma>

## 1. Pro koho a jaký problém
1 až 2 věty. Konkrétní člověk (freelancer, grafik, účetní), konkrétní bolest.

## 2. Hook (první slide)
5 variant, vybraná označena. Hook oslovuje čtenáře („Jsi freelancer?“, „Přestaň…“), obsahuje číslo nebo výsledek, max 12 slov.

## 3. Hodnota (co čtenář dostane)
Co si odnese, co si může hned zkusit. Konkrétní, žádná teorie. U seznamu („5 věcí“) tu jsou VŠECHNY položky plně rozepsané.

## 4. Slidy doslova
Tabulka: č. | typ | titulek | text | nástroje (ikony) | poznámka. Každý slide obstojí sám, jedna myšlenka na slide.

## 5. CTA (poslední slide)
Tři akce, žádná neexistující: Ulož si příspěvek, Sleduj profil, Napiš AI do komentáře. Povinná formulace „tenhle profil už možná nikdy neuvidíš“.

## 6. Popisek IG
Řádek 1 jiný hook, 3 až 6 krátkých odstavců, CTA, 3 až 5 hashtagů.

## 7. Ověření
Zdroje u každého tvrzení o nástrojích, výpočty u každého čísla, kontrola pravopisu.

## 8. Data pro render
První blok ```json s polem slides (typy v `social/sablony/render_post.py`: hook, point, tools, list, text, steps, result, cta, cover). Markup: *kurzíva*, ==zvýraznění==, **tučně**.
```

## Kontrola podkladu před grafikou
- [ ] Má hlavu (hook s oslovením) a patu (CTA s třemi akcemi)?
- [ ] Doručuje hodnotu: čtenář má po posledním slidu něco, co může použít?
- [ ] Všechny položky seznamů jsou rozepsané, počet sedí s hookem?
- [ ] Každé číslo má výpočet, každý nástroj ověřenou funkci?
- [ ] Žádné „uložit na později“ jako tlačítko, žádné „zkopíruj“, žádné „připnuto“, žádný popisek typu „REELS · 30 SEKUND“?
- [ ] Pravopis (napiš, ne napi č), čeština celého postu?
