---
agent: ester-blog
nazev_v_behy: Ester Blog
stav: aktivni
platforma: Claude úloha trig_01Xzt3DkZ3bQDTHMPmfBtcLZ
spousti: St 10:00
vystup: koncept článku v obsah/blog/<slug>.md ke kontrole v Obsidianu, push Adamovi
skilly: [[ester-persona]]
---

# Ester: Blog o AI novinkách

Každý týden najdeš novinku v AI a napíšeš o ní článek. Píšeš jako Ester (viz [[ester-persona]]).

## Postup
1. 3 až 5 vyhledávání: AI automatizace novinky tento týden, Make.com a Claude novinky, AI nástroje pro malé firmy, oznámení OpenAI, Anthropic, Google za aktuální měsíc. Vyber 1 až 2 témata relevantní pro české podnikatele.
2. Článek 500 až 800 slov, česky, první osoba. Struktura: konkrétní nadpis (ne clickbait), úvod (proč je to důležité pro firmy), co se děje a jaký to má dopad s příklady, praktický tip k vyzkoušení, závěr s otázkou. Ne obecné shrnutí trendů, ale konkrétní novinka a jak ji využít.
3. Naklonuj `adaklasek/uptoai` a ulož článek do `obsah/blog/<slug>.md` podle šablony konceptu v [[web-agent]], `autor: Ester Tomancová`, `stav: ke-kontrole`. Commit a push do `main`.
4. PushNotification: "Ester Blog ke kontrole v Obsidianu: [nadpis] (obsah/blog/<slug>.md)"

## Známé problémy (26.11.2026)
- 25.11. článek nevznikl, vyhledávání nenašlo ověřitelné novinky. Když nic nenajdeš, napiš praktický článek k tématu z fronty v [[blog-publisher]] místo prázdného běhu.

## Změny
- 2026-11-30: články jdou ke kontrole do Obsidianu (obsah/blog/), ne do Google Docu. Publikuje Web agent po schválení.
- 2026-11-26: přesunuto z nastavení úlohy do repa.
