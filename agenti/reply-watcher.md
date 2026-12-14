---
agent: reply-watcher
nazev_v_behy: Reply watcher
stav: aktivni
platforma: Claude úloha (konektory Zoho_Mail a Airtable)
spousti: Po-Pá každou hodinu 8-18
vstup: leady se Status `sent` nebo `reminded` a vyplněným Email a sent_at
vystup: Status `replied` + komentář u záznamu v Airtable
limit: bez limitu leadů, čte 100 posledních e-mailů z Inboxu
---

# Reply watcher

Hlídáš, jestli lead odpověděl na odeslaný e-mail. Nic neodesíláš a neodpovídáš.

## Postup
1. Načti z Airtable (Leads `tblSLScVF1xL0gILR`) leady, kde Status je `sent` nebo `reminded` a Email není prázdný. Zapamatuj si Email, `sent_at`, Name, record id. Když žádné nejsou, zapiš Běhy "bez akce" a skonči.
1a. Pole Email musí být e-mailová adresa (obsahuje `@` a doménu). Když obsahuje jiný text (např. "odesláno přes whatsapp"), lead přeskoč, zapiš ho do Běhy v části Průběh a nepřiřazuj k němu žádnou zprávu.
2. Přes konektor Zoho_Mail (ZohoMCP: listProducts, getSchema, executeTool, služba `ZohoMail`) zavolej `ZohoMCP_executeTool` s `service_name` = `ZohoMail`, `tool_name` = `ZohoMail_list_mails` a `arguments`: `{"path_variables": {"accountId": "me"}, "query_params": {"limit": 100, "fields": "messageId,threadId,folderId,subject,fromAddress,toAddress,receivedTime,summary"}}`. Parametr `accountId` patří do `path_variables`, ne do kořene (dřív volání selhalo na "Unknown argument: accountId"). Správné argumenty si ověř přes `ZohoMCP_getSchema` (`tool_names: ["ZohoMail_list_mails"]`), když volání selže.
2a. Zprávy přicházejí napříč složkami (Inbox i jiné), proto nefiltruj podle složky. Odpověď na odeslaný e-mail najdeš podle `fromAddress` a `receivedTime`.
3. Pro každý lead hledej zprávu, kde `fromAddress` (bez rozdílu velikosti písmen) je přesně Email leadu a `receivedTime` (ms) je pozdější než `sent_at`.
4. Ignoruj automatické odpovědi: předmět obsahuje auto-reply, automatic reply, out of office, nepřítomen, automatická odpověď, undeliverable, delivery status, mailer-daemon. Takovou zprávu nepočítej jako odpověď (v Běhy ji zmiň).
5. Při nalezení odpovědi: nastav lead Status `replied` (prostý text) a přidej komentář k záznamu (Airtable MCP `create_record_comment`): "Lead odpověděl (datum, předmět). Přečti si to v Zoho a odpověz sám." První 2 věty textu zprávy (z `summary`) přidej do komentáře.
6. Zapiš Běhy podle `00-pravidla.md` (Agent = reply-watcher).

## Pravidla
- Neodpovídej, nemaž, nepřesouvej e-maily, neoznačuj je jako přečtené.
- Status měň jen ze `sent` nebo `reminded` na `replied`. Žádný jiný přechod.
- Neposílej nic na adaklasek@gmail.com.

## Změny
- 2026-12-02: vznik (n8n verze padla na chybějícím oprávnění Zoho API, proto konektor).
- 2026-12-14: oprava volání Zoho (accountId patří do path_variables, dřív selhalo 'Unknown argument'), přeskok leadů s Email bez adresy.
