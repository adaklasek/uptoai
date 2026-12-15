---
agent: reply-watcher
nazev_v_behy: Reply watcher
stav: aktivni
platforma: Claude úloha (konektory Zoho_Mail a Airtable)
spousti: Po-Pá každou hodinu 8-18
vstup: leady se Status `sent`, `reminded` nebo `zavolat` a vyplněným Email a sent_at
vystup: Status `replied` + komentář u záznamu v Airtable
limit: bez limitu leadů, čte 100 posledních e-mailů z Inboxu
---

# Reply watcher

Hlídáš, jestli lead odpověděl na odeslaný e-mail. Nic neodesíláš a neodpovídáš.

## Postup
1. Načti z Airtable (Leads `tblSLScVF1xL0gILR`) leady, kde Status je `sent`, `reminded` nebo `zavolat` a Email není prázdný. Zapamatuj si Email, `sent_at`, Name, record id. Když žádné nejsou, zapiš Běhy "bez akce" a skonči.
2. Přes konektor Zoho_Mail (ZohoMCP: listProducts, getSchema, executeTool, služba `ZohoMail`) zavolej `ZohoMail_list_mails` s `accountId` = `me`, `limit` 100 (Inbox, výchozí složka). Případně `ZohoMail_search_mail_advanced` na adresu odesílatele.
3. Pro každý lead hledej zprávu, kde `fromAddress` (bez rozdílu velikosti písmen) je přesně Email leadu a `receivedTime` (ms) je pozdější než `sent_at`.
4. Ignoruj automatické odpovědi: předmět obsahuje auto-reply, automatic reply, out of office, nepřítomen, automatická odpověď, undeliverable, delivery status, mailer-daemon. Takovou zprávu nepočítej jako odpověď (v Běhy ji zmiň).
5. Při nalezení odpovědi: nastav lead Status `replied` (prostý text) a přidej komentář k záznamu (Airtable MCP `create_record_comment`): "Lead odpověděl (datum, předmět). Přečti si to v Zoho a odpověz sám." První 2 věty textu zprávy (z `summary`) přidej do komentáře.
6. Zapiš Běhy podle `00-pravidla.md` (Agent = reply-watcher).

## Pravidla
- Neodpovídej, nemaž, nepřesouvej e-maily, neoznačuj je jako přečtené.
- Status měň jen ze `sent`, `reminded` nebo `zavolat` na `replied`. Žádný jiný přechod.
- Neposílej nic na adaklasek@gmail.com.

## Změny
- 2026-12-02: vznik (n8n verze padla na chybějícím oprávnění Zoho API, proto konektor).
- 2026-12-14: filtr rozšířen o Status `zavolat` (leady, kterým Adam volá, aby odpověď zachytil watcher).
