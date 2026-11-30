---
typ: data
agent: "[[social-media]]"
---

# Lead magnety (PDF zdarma)

| Slug | Název | Klíčové slovo | Landing | Vytvořeno |
|---|---|---|---|---|
| gemini-gmail-cesky | Gemini v Gmailu česky: 10 zadání (web stránka, bez formuláře) | GMAIL | https://uptoai.cz/zdarma/gemini-gmail-cesky/ | 2026-11-30 |
| fakturace-z-chatu | Fakturace z chatu: Fakturoid + ChatGPT / Claude, návod a 20 dotazů (8 stran) | FAKTURA | https://uptoai.cz/zdarma/fakturace-z-chatu/ | 2026-11-30 |

## Klíčová slova v komentářích (IG automatizace)
Každý karusel končí slidem: 1. Sleduj tenhle účet, 2. Napiš do komentáře SLOVO, odkaz pošlu do zpráv. Automatizace (ManyChat nebo n8n) pošle do DM URL z tabulky výše podle klíčového slova. Nové slovo = nový řádek v tabulce + nastavit v automatizaci.

## Buffer
- organizationId: 6b0d7144fbfef10b7a1d7d78 (My organization, Free plán: 3 kanály, max 10 naplánovaných postů, drafty se nepočítají)
- Instagram channelId: 6b0d71bc8541f09ecbf57ae8 (uptoai.cz, business)
- LinkedIn channelId: 6b0d720c8541f09ecbf57d45 (stránka uptoai.cz)
- Časová zóna účtu Buffer: Europe/London (dueAt nepoužívat, jen drafty)
- Free plán NEPODPORUJE `firstComment` (IG ani LinkedIn, API vrací 400). Neposílat ho; odkaz do komentáře přidá Adam ručně, nebo upgrade Bufferu.
- LinkedIn: `assets:[{document:{url: carousel.pdf, title, thumbnailUrl: 1.png}}]` funguje (typ carousel).
