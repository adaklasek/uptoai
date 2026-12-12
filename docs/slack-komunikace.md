# Slack jako komunikační centrum Uptoai

Verze 1 z 12. 12. 2026. Rozhodnutí Adama: Slack, začínáme na bezplatném tarifu (90 dní historie, 10 aplikací). Placení seatů až s příchodem dalších lidí. Platbu dělá Adam.

## Princip
- Adam píše v kanálu, příslušný agent se hned spustí, zpracuje to a odpoví ve stejném vlákně pod svým jménem a ikonou.
- Agenti si zadávají práci mezi sebou zprávou s polem `komu` (viditelně, ne tichým spuštěním). PM vidí všechny kanály.
- Každá zpráva, která zadává práci, založí úkol v ClickUpu (pravidlo 9). Shrnutí běhů se dál zrcadlí do Google Sheets `behy`, protože Slack zdarma ukazuje jen 90 dní.

## Kanály a výchozí agent
Workspace Uptoai (ID `T0CRWB5N2SW`) má od založení tři soukromé kanály, které používáme místo plánovaných #outreach, #web a #social. Ostatní jsem založil 12. 12. 2026.
| Kanál | ID | Výchozí agent (slug v `agenti/`) | Poznámka |
|---|---|---|---|
| #hlavni | C0CSR1HDRRN | coo-smycka | Adam a COO |
| #pm | C0CSR1HJ1RN | projektovy-manazer | plán, fokus dne |
| #outreach-internal (soukromý) | C0CRQAYTVKM | mail-agent | koncepty, cílové seznamy |
| #web-internal (soukromý) | C0CRR8KEWF7 | web-builder | předávky na web-researcher, web-qa |
| #grafika | C0CRULYQEG6 | grafik | |
| #socials-internal (soukromý) | C0CRUK1PXM4 | social-media | |
| #alerty | C0CRF8PHRV5 | žádný | píše jen PM, když je potřeba Adamova součinnost. Jediný kanál s push notifikacemi |
| #log-agentu | C0CRWELF142 | žádný | strojová shrnutí běhů, pro Adama ztlumený |
Do soukromých kanálů se aplikace musí pozvat ručně (`/invite @aplikace`), do veřejných stačí přidání. Kanály #social, #news-general a #uptoai-general jsou šablonové, nepoužíváme je.

## Aplikace (limit 10 na bezplatném tarifu)
1. **PM** (vlastní aplikace, `@PM`) a **Web Builder** (vlastní aplikace, `@Web Builder`): pilot.
2. **Mia** (dříve Uptoai agenti, společná aplikace `A0CRUMXHG4W` se `chat:write.customize`): Mia je spojovací osoba, přes kterou komunikují všichni ostatní agenti. Zprávy nesou jméno `Mia · <agent>` a ikonu agenta (např. `Mia · Mail agent`). N8n credential `Mia-agent-connector`.
3. Další vlastní aplikace přidáváme po ověření pilotu (cíl 8 až 9 klíčových agentů). Boti seat nezabírají (Slack fair billing policy).
Manifesty: `docs/slack/manifest-*.json` (pm, web-builder, mia, coo). Obsahují jen veřejné údaje, žádné tokeny. Tokeny (Bot token, Signing secret) vkládá Adam do n8n credentialů, nikdy do gitu.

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

## Přidělování zpráv (od 12. 12. 2026, Adam)
Zprávu dostane ten, koho Adam označí: `@PM`, `@Web Builder`, `@Mia`, po vytvoření aplikace `@COO`. Mia ji předá jakémukoliv dalšímu agentovi (pracovní list `agenti/mia.md`). Kanály se nepoužívají ke směrování, jen k třídění informací (agenti píšou do kanálu podle tématu, Adam má přehled a může kdykoliv zadat práci). Neoznačená zpráva nikoho nespustí. Výjimky: soukromá zpráva aplikaci a odpověď Adama ve vlákně, které založil bot dané aplikace. Zadání označením v kanálu bere vždy jen označená aplikace, takže se agent nespustí víckrát.

## Stav
Hotovo 12. 12.: workspace, kanály, aplikace PM `A0CRRBS838D`, Web Builder `A0CRYHC34GH` (externí, pro klienty), Mia `A0CRUMXHG4W`; credentials v n8n; všechny tři aplikace pozvané do všech 8 kanálů; router `EUNHkk5nkoOhH1Ml` a Slack post `4rDBl5KIcASvLYxS` publikované a otestované (odesílání ze všech tří aplikací, příjem v #pm). Ověřeno z prostředí Claude: n8n.uptoai.cz je dostupný. Čeká na: env proměnná `SLACK_POST_SECRET` v prostředí rutin (Adam), poté test odpovědi agenta ve vlákně. Podpis Slack požadavků neověřujeme, ověřujeme api_app_id a team_id. Interní Web Developer (web uptoai.cz) zatím není napojený.
