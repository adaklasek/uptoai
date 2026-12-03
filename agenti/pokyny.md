# Aktuální pokyny od Adama

Tento soubor čte každý agent na začátku každého běhu (hned po 00-pravidla.md). Pokyny zapisuje COO z rozhovorů s Adamem. Platí, dokud nejsou odškrtnuté jako splněné. Agent vždy pokyn pro svou roli splní před běžnou prací a v Běhy uvede, že ho splnil.

Formát: `- [ ] datum | agent (nebo "všichni") | pokyn`

- [ ] 2026-12-02 | všichni | Airtable jen přes konektor. AIRTABLE_TOKEN nehledej a nehlas ho jako blocker.
- [ ] 2026-12-02 | Web Builder | Fotky z Unsplash: po použití fotky zavolej její `download_location` (GET s hlavičkou `Authorization: Client-ID $UNSPLASH_ACCESS_KEY`) a do patičky dej jeden drobný řádek "Foto: Jméno / Unsplash" s odkazy.
- [ ] 2026-12-03 | Social Media | Přečti `obsah/social/slogany.md` a vytvoř z něj reklamní příspěvky v Canvě (brand-uptoai, max 3 za běh, každý z jiné kategorie A až D), exportuj do složky "Posty ke schválení" a text ulož jako DRAFT do Bufferu. Dodržuj sekci "Zakázané formulace". Nic nepublikuj. Až projdeš všechny slogany, odškrtni pokyn.
- [ ] 2026-12-03 | Enrichment | WebFetch v běhu bez dohledu odmítá adresy, které nejsou z vyhledávání. Pro každý lead nejdřív WebSearch "<název firmy> <město>", teprve na URL z výsledků použij WebFetch. Když to nejde, doplň jen z výsledků vyhledávání a v Běhy uveď Warning.
- [ ] 2026-12-03 | Social Media | Canva pipeline: pracuj jen v existujících složkách (Šablony, Posty ke schválení = Drafty, Schváleno, Published), nové nezakládej. Popis v `agenti/social-media.md`, sekce Canva pipeline. Zdroje novinek: `obsah/social/zdroje-novinek.md`.
