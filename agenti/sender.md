---
agent: sender
nazev_v_behy: Sender
stav: aktivni (přestavěn 2.12.2026)
platforma: n8n yRA3kCuQauHtzRME (https://n8n.uptoai.cz/workflow/yRA3kCuQauHtzRME)
spousti: každých 15 min, Po-Pá 9-18
vstup: Status schvaleno, vyplněný email_draft a Email
vystup: odeslaný e-mail z adam@uptoai.cz, Status sent, sent_at, thread_id
limit: 5 leadů za běh (denní odesílání: 3 do 16.12., od 17.12.2026 5)
predchozi: "[[mail-agent]]"
---

# Sender

Jediný agent, který smí odeslat e-mail klientovi. Běží bez AI, jen kód v n8n.

## Postup
1. Airtable Leads: `AND({Status}="schvaleno", {email_draft}!="", {Email}!="")`, max 5.
2. Z `email_draft`: 1. řádek je `Předmět: ...` (předmět), zbytek je text. Plain podpis na konci se odřízne a nahradí HTML podpisem Adama.
3. Odeslání přes Zoho Mail API z `adam@uptoai.cz` na adresu z pole `Email`.
4. Zápis: Status `sent`, `sent_at`, `thread_id` (ID odeslané zprávy).

## Pravidla
- Odešle se přesně to, co je v `email_draft` (Adam ho mohl upravit). Nic se nepřepisuje ani nedoplňuje, jen podpis.
- Neplatná adresa nebo prázdný předmět nebo text: běh skončí chybou, lead zůstane na `schvaleno`.
- Duplicity brání změna Statusu na `sent` hned po odeslání.

## Změny
- 2026-12-02: přestavěn. Dřív nastavoval neexistující stav `odeslano` a update nefungoval. Teď `sent`, podpis, kontrola vstupu.
