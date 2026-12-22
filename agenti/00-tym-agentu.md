---
typ: index
aktualizovano: 2026-11-26
---

# Tým agentů Uptoai

Každý agent má jeden soubor. Ten soubor je jeho pracovní list: agent si ho při každém běhu stáhne z GitHubu a dělá přesně to, co v něm stojí. **Úprava souboru v Obsidianu = úprava agenta** (po pushnutí, obvykle do 5 minut).

Společná pravidla pro všechny: [[00-pravidla]].

## Akvizice (pipeline leadů)
```
Hunter (Make) → Lead Analyst → ┬→ draft_web → Web Researcher → Web Builder ⇄ Web QA (max 3 kola) ┐
                               └→ draft_automation → Analyst ─────────────────────────────────────┴→ Mail agent → prepared → Adam odešle
```
| Agent | Co dělá | Kdy |
|---|---|---|
| Hunter | hledá firmy přes Apify (Make 10030268, prompt v Make) | Po-Pá 13:25 |
| [[lead-analyst]] | nový lead: doplní data, nastaví Status | každých 15 min (n8n) |
| [[enrichment]] | doplní prázdná pole u starších leadů | Po-Pá 10:37, 14:37 |
| [[analyst]] | Pain u draft_automation | Po-Pá 11:37, 14:37, 17:37 |
| [[web-researcher]] | dossier o firmě, tier, build prompt | Po-Pá 10:07, 13:07, 16:07 + předávky |
| [[web-builder]] | demo web jako vlastní kód, standard nebo premium | předávka od Researchera/QA, záloha Po-Pá :45 |
| [[web-qa]] | kritické hodnocení, feedback, schválení | předávka od Buildera, záloha Po-Pá 10:23 až 17:23 |
| [[brand-design]] | vypnuto, sloučeno do Web Researchera (soubor musí zůstat, čte ho běžící úloha) | |
| [[mail-agent]] | koncept e-mailu v Zoho | Po-Pá 9 až 17 (n8n) |

## Marketing
| Agent | Co dělá | Kdy |
|---|---|---|
| [[social-media]] | IG karusel + LinkedIn post jako draft v Bufferu, lead magnety PDF, sledování trendů | Po-Pá 6:47 |
| [[instagram-outreach]] | 10 IG profilů + DM | Po-Pá 8:30 |
| [[ester-linkedin]] | 2 příspěvky + 5 outreach | Po, Čt 8:00 |
| [[ester-blog]] | článek o AI novinkách | St 10:00 |
| [[ester-email]] | odpovědi z ester@uptoai.cz | Po-Pá 9:00 |
| [[web-agent]] | úpravy uptoai.cz, schválené články, ukázky práce (řídíš v `obsah/`) | Po-Pá 9:41, 15:41 |
| [[grafik]] | art director: veškeré vizuály (PDF, posty, reels, web, reklamy, infografiky, identity klientů), zadává ChatGPT přes API, sazba v Canvě, brand `skilly/brand-uptoai` | na úkol `agent:grafik` (hned přes Dispečera) |
| [[tovarna-kreativ]] | 3 koncepty, vzorek, po schválení dávka reklam (v testu) | úkol `agent:tovarna-kreativ` |
| [[blog-publisher]] | vypnuto, nahrazen Web agentem | |
| [[ester-persona]] | kdo je Ester | |

## Prodej
| Agent | Co dělá | Kdy |
|---|---|---|
| [[case-study]] | případová studie z hotového projektu, 5 výstupů | na vyžádání |
| [[rozbor-hovoru]] | z přepisu hovoru zápis k leadu, úkoly a zpětná vazba (v testu) | úkol `agent:rozbor-hovoru` |

## Řízení
| Agent | Co dělá | Kdy |
|---|---|---|
| [[coo-clickup]] | orchestrace Backlogu | Po-Pá 5x denně |
| [[clickup-kontrola]] | hodinová kontrola Backlogu | Po-Pá každou hodinu |

## Skilly (návody, které agenti používají)
Přehled s popisem: [[00-skilly]]. Najdeš je ve složce `skilly/`.

## Stav spolupráce (26.11.2026)
- **Hunter nic nehledá**: v cílech není žádný aktivní řádek, poslední dny "nalezeno 0 firem".
- **Web větev stojí**: 39 leadů `draft_web` nemá web ani podklady, Brand & Design brief nenapíše, Web Builder nemá z čeho stavět.
- **46 leadů čeká v `prepared`** na Adamovo schválení (`schvaleno`, pak odešle Sender).
- **ClickUp agenti** nemají přístup do ClickUpu, jen 15x denně hlásí stav.

## Web větev (od 27.11.2026, pilot)
Mezistav webu drží pole `web_stage` (Status zůstává `draft_web`): prázdné → `build` (Researcher hotov) → `qa` (Builder hotov) → `rebuild` (QA vrátil) → `qa` → … → `ready` (QA schválil, teprve teď Mail agent a Adam). `blokovano` = málo podkladů.
