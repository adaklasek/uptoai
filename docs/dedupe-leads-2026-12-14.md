# Sloučení duplicit leadů, 14.12.2026

Schválil Adam ("sluč je"). Zdroj: Airtable Leads, 543 záznamů před, 427 po.

## Výsledek
- Skupin duplicit sloučeno: 115
- Smazaných záznamů: 116 (Airtable koš, jde obnovit)
- Vítěz skupiny: vyšší Status (active > replied > zavolat > reminded > sent > schvaleno > prepared > revize > feedback > draft_* > prázdný > lost), při shodě záznam s demo_url a email_draft
- Vítězi doplněna jen prázdná pole z duplicit (Email, Phone, Web, Pain, core_business). Status se nesnižoval a nikde se nenastavil `schvaleno`.
- Žádný smazaný záznam nebyl ve stavu sent, reminded, zavolat, replied, active ani schvaleno.
- Poznámku `Sloučeno z ...` mají jen vítězové, kterým se něco doplnilo (38 z 115).

## Kritérium shody
Stejné Name + City (bez diakritiky), nebo stejná doména webu u zjevně téže firmy ve stejném městě (DENTplus, Guňka, Elektro Bartl, Šikl & Caha, AVE Dental, Rostislavovo náměstí, Majkusová, Pomp studio, Opletalová, Repredent, Acedental, Bulovka, Dentina, Petr Brno).

## Ponecháno beze změny (pobočky nebo nejisté)
- smilecentrum.cz: 10 záznamů, různé pobočky v Praze (Eliška, Holešovice, Vysočany, Šumperka, Letňany, Horní Počernice). Navíc několik duplicit jedné pobočky (Eliška, Holešovice, Vysočany, Šumperka), vyřešit ručně nebo při Hunter dedupe podle adresy.
- bestdrive.cz: Plzeň a Olomouc (jiné pobočky).
- budvet.cz: BUDvet ROŽNOV je jiná ordinace než U Trojice.
- znamylekar.cz: Poledník a Petzlová (Ostrava) jsou různí lékaři na jedné doméně.
- nazeli.cz: Letňany a Ládví (dvě pobočky).

## Poznámky
- Auto-K.S. je testovací lead z 2.12.2026 (zavolat, testovací e-mail); zůstal vítězem a poznámka se zachovala.
- Demo_url se z duplicit nepřenášelo tam, kde vítěz už měl koncept e-mailu (3 případy), aby e-mail seděl na demo.
