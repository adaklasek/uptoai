---
slug: 2026-12-17-obsidian-kontext-agenti
format: karusel
platforma: instagram + linkedin (popisek pro každou síť zvlášť)
sablona: papir (návod v krocích, velká typografie na obálce)
pilir: Jak AI funguje v provozu
serie: ne
cil: uložit + sledovat + komentář AI
lead_magnet: ne
zdroj: adam
stav: ke-grafice
---

# Jak držím kontext agentů v Obsidianu

## 1. Pro koho a jaký problém
Freelancer nebo malý provozovatel, který si nechal postavit pár AI agentů (třeba na posty, e-maily nebo fakturaci). Po týdnu zjistí, že agent zapomněl, co se domluvilo, a pokyny musí psát pořád dokola.

## 2. Hook
Vybraný: „Agenti si nic nepamatují. Kontext musíš držet v souborech.“
Varianty: Pokyn z chatu agentovi zmizí po běhu / Jsi freelancer s AI agenty? Tohle je jediné místo, kde si to pamatují. / Každý pokyn, který má platit i zítra, musí být v souboru. Tady je jak.

## 3. Hodnota
Co držet v souborech (pracovní list každého agenta, společná pravidla, trvalé pokyny), jak to Obsidian zobrazí přehledně a proč se změna projeví hned v dalším běhu.

## 4. Slidy doslova
| č. | typ | titulek | text | nástroje | poznámka |
|---|---|---|---|---|---|
| 1 | hook | Agenti si nic nepamatují | Kontext musíš držet v ==souborech==. | Obsidian, Claude | loga v řadě na obálce |
| 2 | point | Chat se po běhu ztratí | Pokyn napsaný do chatu platí jen do konce běhu. Co má platit trvale, zapiš do souboru, který si agent načte při každém startu. | | |
| 3 | tools | Co u nás drží kontext | Pracovní list každého agenta je markdown soubor. Agent si ho stáhne při každém běhu. Obsidian ho zobrazí přehledně a dá se v něm hledat. | Obsidian, GitHub, Claude | loga v řadě |
| 4 | steps | Jak to nastavit ve 4 krocích | 1. Každý agent má jeden soubor s pracovním listem. 2. Společná pravidla dej do jednoho souboru, který čte každý agent. 3. Trvalé pokyny piš do souboru, ne do chatu. 4. Po každém běhu nech krátký zápis, co se stalo. | Obsidian | tečkový diagram |
| 5 | point | Proč to funguje | Agent nemusí nic vzpomínat. Otevře soubor a ví, co dělat. Změníš jeden řádek a platí pro všechny příští běhy. | | šipka: soubor → agent → běh |
| 6 | result | Co se tím změní | Žádné opakované vysvětlování. Pokyn, který jsi jednou zapsal, dostane každý další běh. | | bez čísel, nic se nepočítá |
| 7 | cta | Ulož si to na příště | Ulož si příspěvek. Sleduj profil, tenhle profil už možná nikdy neuvidíš. Napiš AI do komentáře a pošlu ti materiály zdarma. | | |

## 5. CTA
Ulož si příspěvek, sleduj profil („tenhle profil už možná nikdy neuvidíš“), napiš AI do komentáře.

## 6. Popisek IG
Agent si po včerejšku nic nepamatuje. Pokud to nenapíšeš do souboru.

Pokyn z chatu platí do konce běhu. Pak zmizí.

U nás jsou pracovní listy agentů jako markdown soubory v Obsidianu. Agent si je stáhne při každém běhu, takže když změním jeden řádek, platí od dalšího startu.

Obsidian mi drží přehled, GitHub drží verzi a agent pracuje podle toho, co je zapsané.

Jedno pravidlo: co má platit i zítra, patří do souboru.

Chceš vědět, jak to nastavit u sebe? Napiš AI do komentáře.

#obsidian #ai #agenti #automatizace #produktivita

## 6b. LinkedIn text
Pokyn napsaný agentovi v chatu platí jen do konce jeho běhu. Kontext proto nestačí držet v konverzaci.

U nás držím pracovní list každého agenta jako markdown soubor v Obsidianu. Když chci změnit pravidlo, upravím řádek. Při dalším běhu agent otevře soubor a pracuje podle něj.

Co z toho plyne pro vás, pokud si AI nastavujete sami:
- trvalé pokyny patří do souboru, ne do chatu,
- každý běh má zanechat krátký zápis o tom, co udělal,
- společná pravidla mají být na jednom místě, ne rozesetá po nástrojích.

Ten konkrétní nástroj není důležitý. Důležité je, že kontext žije mimo konverzaci.

Jak držíte kontext u svých AI nástrojů? V chatu, v souborech, nebo ho nedržíte vůbec?

#obsidian #ai #automatizace

## 7. Ověření
- Pracovní listy agentů jsou v `agenti/<agent>.md` a agent si je načte při každém běhu (CLAUDE.md, sekce Pracovní listy agentů). Ověřeno v repu.
- Pokyny z chatu se po skončení běhu ztratí, trvale platí jen to, co je v pracovním listu a v `agenti/pokyny.md` (`agenti/00-pravidla.md`). Ověřeno v repu.
- Žádný vymyšlený příběh ani výsledek klienta, jen popis toho, jak je repo nastavené.
- Nic se nepočítá, proto v postu nejsou žádné výpočty.
- Bez em dash, bez emoji, pravopis zkontrolován.

## 8. Data pro render
```json
{"slides":[
{"type":"hook","title":"Agenti si nic nepamatují","text":"Kontext musíš držet v ==souborech==."},
{"type":"point","title":"Chat se po běhu ztratí","text":"Pokyn napsaný do chatu platí jen do konce běhu. Co má platit trvale, zapiš do souboru, který si agent načte při každém startu."},
{"type":"tools","title":"Co u nás drží kontext","items":["Obsidian","GitHub","Claude"],"text":"Pracovní list každého agenta je markdown soubor. Agent si ho stáhne při každém běhu."},
{"type":"steps","title":"Jak to nastavit ve 4 krocích","items":["Každý agent má jeden soubor s pracovním listem","Společná pravidla dej do jednoho souboru","Trvalé pokyny piš do souboru, ne do chatu","Po každém běhu nech krátký zápis, co se stalo"]},
{"type":"point","title":"Proč to funguje","text":"Agent nemusí nic vzpomínat. Změníš jeden řádek a platí pro všechny příští běhy."},
{"type":"result","title":"Co se tím změní","text":"Žádné opakované vysvětlování. Pokyn, který jsi jednou zapsal, dostane každý další běh."},
{"type":"cta","title":"Ulož si to na příště","items":["Ulož si příspěvek","Sleduj profil, tenhle profil už možná nikdy neuvidíš","Napiš AI do komentáře"]}
]}
```
