# Slack jako komunikační centrum Uptoai

Verze 1 z 12. 12. 2026. Rozhodnutí Adama: Slack, začínáme na bezplatném tarifu (90 dní historie, 10 aplikací). Placení seatů až s příchodem dalších lidí. Platbu dělá Adam.

## Princip
- Adam píše v kanálu, příslušný agent se hned spustí, zpracuje to a odpoví ve stejném vlákně pod svým jménem a ikonou.
- Agenti si zadávají práci mezi sebou zprávou s polem `komu` (viditelně, ne tichým spuštěním). PM vidí všechny kanály.
- Každá zpráva, která zadává práci, založí úkol v ClickUpu (pravidlo 9). Shrnutí běhů se dál zrcadlí do Google Sheets `behy`, protože Slack zdarma ukazuje jen 90 dní.

## Kanály a výchozí agent
| Kanál | Výchozí agent (slug v `agenti/`) | Poznámka |
|---|---|---|
| #hlavni | coo-smycka | Adam a COO |
| #pm | projektovy-manazer | plán, fokus dne |
| #outreach | mail-agent | koncepty, cílové seznamy |
| #web | web-builder | předávky na web-researcher, web-qa |
| #grafika | grafik | |
| #social | social-media | |
| #alerty | žádný | píše jen PM, když je potřeba Adamova součinnost. Jediný kanál s push notifikacemi |
| #log-agentu | žádný | strojová shrnutí běhů, pro Adama ztlumený |

## Aplikace (limit 10 na bezplatném tarifu)
1. **PM** (vlastní aplikace, `@PM`) a **Web Builder** (vlastní aplikace, `@Web Builder`): pilot.
2. **Uptoai agenti** (společná aplikace se `chat:write.customize`): ostatní agenti píšou s vlastním jménem a ikonou u zprávy.
3. Další vlastní aplikace přidáváme po ověření pilotu (cíl 8 až 9 klíčových agentů). Boti seat nezabírají (Slack fair billing policy).
Manifesty: `docs/slack/manifest-*.json`. Obsahují jen veřejné údaje, žádné tokeny. Tokeny (Bot token, Signing secret) vkládá Adam do n8n credentialů, nikdy do gitu.

## Tok zpráv
1. Slack pošle událost na `https://n8n.uptoai.cz/webhook/slack-events/<aplikace>` (Webhook node, ověření podpisu, okamžitá odpověď 200 do 3 s, zpracování na pozadí).
2. Router: ignoruje zprávy botů, deduplikuje podle `event_id` a `ts` (zpráva s mention přijde jako `message` i `app_mention`), určí agenta podle mention, soukromé zprávy aplikaci, rodiče vlákna a kanálu.
3. Router stáhne kontext vlákna, založí úkol v ClickUpu a zavolá Runner (`6mg4y9ovRrawrSFv`) s `{agent, text, channel, thread_ts}`.
4. Agent odpoví přes workflow „Slack post" (`agent`, `kanal`, `thread_ts`, `text`, volitelně `komu`). Pole `komu` spustí dalšího agenta.

## Pojistky
- Max 5 předání v jednom vlákně (počítadlo v n8n), při překročení zpráva do #alerty.
- Router nereaguje na zprávy botů, předání je jen přes `komu`.
- Denní strop spuštění na agenta, nastaví se v routeru.
- Notifikace Adamovi: push jen #alerty a zmínky v #hlavni.

## Stav
Čeká na: workspace „Uptoai" (Adam), vytvoření aplikací z manifestů (Chrome, Adamovo přihlášení), tokeny do n8n (Adam). Poté router, Slack post, rozšíření Runneru o `text` a pravidlo v `agenti/00-pravidla.md`.
