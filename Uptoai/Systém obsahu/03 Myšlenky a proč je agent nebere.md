---
typ: diagnostika
stav: zjištěno 17.12.2026, oprava čeká na Adamovo potvrzení
---

# Myšlenky a proč je agent nebere

## Co jsem zjistil

1. **Social Media agent neběží od 11.12.** Rutina `trig_01B8US4h95DkNNT4A2cYtjkF` má `enabled: false` a `ended_reason: moved_to_project`. Poslední běh je z 11.12. Po přesunu do projektu (14.12.) se používá nové ID z paměti: `trig_01EquNwoiBhJtbSdh8at9pe4`. Nezkontroloval jsem, zda je zapnutá.
2. **Výstupy se zastavily 14.12.** Poslední commit do `social/posty.json`, `social/inspirace.md` a `obsah/social/podklady/` je z 14.12. Od té doby v repu nepřibyl žádný post ani podklad.
3. **Nápady jsou v souboru, který čte jen Social agent.** `Uptoai/Nápady/Inspirace sociální sítě/inspirace.md` má v sekci 3 „Mé vlastní nápady“ jeden nezaškrtnutý bod. Sekce 2 „Příspěvky k replikaci“ má 9 odkazů, všechny nezaškrtnuté. Agent je má zpracovávat při každém běhu, ale běh neproběhl.
4. **COO nápady neposílá dál.** COO Obsidian na poznámky odpovídá (16.12 napsal „Zpracováno: … bez změny, odkaz už je tam“), ale nápad nepředává agentovi. Předání jde jen přes ClickUp a jen když COO nápad označí za použitelný. Tenhle krok se v běhu často nedělá.
5. **Ruční předání přes `fire_trigger` nefunguje.** Podle paměti z 16.12 nové ID hlásí „routine starts a new thread, cannot run with added text“. Jediná funkční cesta je ClickUp úkol s tagem `agent:<slug>` přes n8n `byjCkRgpqOmB5oW8`.

Shrnutí: nápady nezmizely, ale nikdo je nečte, protože jediný agent, který je čte, je vypnutý a COO je nepředává dál.

## Návrh zapojení (nejmenší změna)

1. **Zapnout Social agenta (nové ID).** Zapnutím se začnou plnit drafty v Bufferu. To je viditelná změna, proto ji potvrď, než ji spustím. Doporučuju zapnout jen na Po a Pá ráno, aby byl nejdřív vidět první běh.
2. **Předávání nápadů bez COO.** Každý nový bod `- [ ]` v `Uptoai/Nápady/` se denně zkopíruje do ClickUp úkolu `agent:social` přes n8n. COO nic nerozhoduje, jen se hlídá, že úkol vznikl.
3. **Lhůta 2 dny.** Nápad, který do 2 dnů nedostane podklad, jde do týdenního reportu jako „nezpracováno“ (Rulebook, řádek 4).
4. **Formát zůstává.** `- [ ]` a odsazené detaily už dnes fungují. Adam nemusí měnit způsob psaní.

Co z toho potřebuji od tebe:
- ano na zapnutí rutiny (bod 1),
- ano na automatické předávání do ClickUpu (bod 2), protože mění workflow.

Po tvém ano: zapnu rutinu, ověřím první běh v repu (nový commit do `social/posty.json`) a zapíšu výsledek do Dashboardu.
