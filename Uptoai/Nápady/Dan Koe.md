---
typ: inspirace
zdroj: Dan Koe (thedankoe.com, YouTube, newsletter)
aktualizováno: 2026-12-14
---

# Dan Koe: poznatky pro Uptoai

Tvůrce a autor, který učí stavět jednoosobový byznys. Adam ho sleduje jako inspiraci (YouTube, web). Níže je shrnutí z veřejných zdrojů, přeformulované vlastními slovy. Kde jde o výklad třetí strany, je to u zdroje poznamenané.

## 1. Hlavní myšlenky

1. **Jeden člověk plus AI jako páka.** Klíčová je tvoje specifická znalost a vkus (neobvyklá kombinace zkušeností). AI zrychluje všechny, originalitu ale nedodá. Člověk řeší úsudek, AI transformaci textu. Zdroj: [shrnutí videa](https://heinhtet-space.pages.dev/sources/koe-one-person-business-2026/), [rozbor jeho AI workflow](https://appliedai.pages.dev/blog/how-dan-koe-uses-ai). Obě jsou stránky třetích stran, ne jeho vlastní text.
2. **Klasický model (publikum, potom infoprodukt nebo koučink) dosahuje stropu.** Statické kurzy se většinou nedokončují. Podle shrnutí videa má budoucnost "guided application", tedy malá AI aplikace, která učí, zadává úkoly a opravuje, místo archivu lekcí. Pro nás je to spíš nápad k inspiraci než přímý návod, protože shrnutí samo uvádí, že se to na konzultanty a lokální služby přenáší špatně.
3. **Obsahový stroj ve třech krocích: výzkum, newsletter, distribuce.** Krátké posty testují nápady. Co zabere, se rozšíří do jednoho dlouhého týdenního textu. Z něj AI udělá desítky titulků, krátké postřehy na X, osnovu videa a skripty pro každou platformu. Prompty nesdílí a zdůrazňuje, že důležitější je architektura než přesné prompty. Zdroj: [appliedai](https://appliedai.pages.dev/blog/how-dan-koe-uses-ai).
4. **Newsletter je hlavní aktivum.** Vlastní publikum (e-mailový seznam) je důležitější než sociální sítě, které jen přivádějí lidi. Na [jeho webu](https://thedankoe.com/) je newsletter The Koe Letters, knihy, placené průvodce Future Proof (obsah, marketing, AI systémy, aktualizované několikrát měsíčně) a AI nástroj Eden.
5. **Brand, mise a novost místo "autenticity".** Trh je podle něj přesycený tvrzeními, odlišuje značka a příběh. Jeho jádro sdělení je pracovat méně, vydělávat více a užívat si života. To je téměř totožné s tím, co Adam říká o zákaznících.
6. **Rychlost a přizpůsobivost.** Výhoda jednoho člověka je rychle otočit směr, když se trh změní. Začni malé a vypusť něco funkčního.

## 2. Co z toho použít v Uptoai

**Pozicování Adama (osobní značka)**
- Vystupovat jako člověk s konkrétní zkušeností (marketing, AI, rizika), ne jako anonymní agentura. Na webu a v e-mailech jedna věta o tom, čím se liší (specifická znalost: české malé firmy a jejich provoz).
- Obsah psát z praxe: co jsem u konkrétní firmy automatizoval, kolik času to ušetřilo. Case study máme ve složce `Uptoai/Case studies`.

**Sociální sítě a obsahové formáty**
1. **Jeden týdenní "hlavní kus"** (LinkedIn článek nebo dlouhý post z reálného případu). Z něj Social Media agent nařeže karusely, krátké posty, hooky a skripty reelů. Nepsat vše od nuly.
2. **Test krátkým postem.** Co dostane nejvíc reakcí na LinkedInu a Instagramu v týdnu, to se příští týden rozpracuje do karuselu a e-mailu. Agent si má vést seznam "vítězů" v `social/posty.json`.
3. **Titulkový generátor.** Ke každému tématu 20 variant háčků, Adam vybere 1 až 2.
4. **Sběr zdrojů do AI.** Přepisy Adamových videí a hovorů s klienty vkládat jako vstup, agent z nich vytahuje argumenty a citlivá místa zákazníků.

**Nabídka**
- Prodávat výsledek (čas, klienti, klid), ne technologii. Dan Koe i Adamova zpětná vazba míří stejným směrem. Detaily přepracování nabídky řeší samostatný úkol.
- "Guided application" jako idea: u retainerů nabídnout klientovi malého interního AI asistenta nad jeho vlastními daty a postupy (ne kurz). Je to produktizace, ne jednorázový web. Otestovat u 1 klienta, až bude.

**E-mail jako aktivum**
- Pro vlastní publikum založit měsíční nebo dvoutýdenní newsletter pro české živnostníky (jeden praktický tip na automatizaci). Zatím jen návrh, není součástí A/B testu freelancer vs Uptoai.

**Co nepřebírat**
- Model "publikum plus infoprodukt" je pro nás pomalý. Naším cílem jsou první platící klienti, ne audience za rok. Dan Koe z toho nedělá služby pro lokální firmy.

## 3. Skills a pluginy (stav k 14.12.2026)

Důležité: nenašel jsem **žádné oficiální skills ani pluginy od Dana Koea**. Vše, co se pod jeho jménem nabízí, jsou neoficiální balíčky třetích stran. Nic neinstalovat bez kontroly kódu a bez Adamova souhlasu, jen vyhodnotit.

| Co | Zdroj | Co to je | Doporučení |
|---|---|---|---|
| dan-koe (skill) | [skills.sh](https://www.skills.sh/kluless13/claude-skills/dan-koe) | Skill od uživatele kluless13, nutí Clauda odpovídat ve stylu Dana Koea (osobní rozvoj, mnoho zájmů jako výhoda, práce jako hra) | Nepoužívat. Styl Dana Koea nechceme kopírovat, jde o cizí hlas a my potřebujeme Adamův. |
| one-person-business (skill) | [agent-skills.md](https://agent-skills.md/skills/kluless13/claude-skills/one-person-business) | Skill od kluless13, nic nenaznačuje spojení s Dan Koem. Obsah jsem neviděl (stránka ho neukázala) | Před případným použitím přečíst zdrojový kód na GitHubu. Zatím nepotřebné. |
| Skool komunita "Agent Skills Academy" | [skool.com](https://www.skool.com/agentskillsacademy/how-to-build-a-business-using-ai-skills-chaining-and-the-folder-that-runs-it) | Placená komunita třetí strany (cca 9 USD měsíčně), balíčky řetězených skills | Nekupovat. Vlastní skills už máme v repu (`skilly/`) a řetězení řeší Agent Runner. |
| Eden | [thedankoe.com](https://thedankoe.com/) | Jeho AI plátno a úložiště souborů (spoluzakladatel) | Jen sledovat, aktuálně nepotřebné. |

**Co se nám hodí jako vlastní skill (doporučení, nestavět bez zadání):**
- `social-viral-content` rozšířit o krok "jeden hlavní kus na týden a z něj odvozené formáty" a seznam vítězných postů.
- Nový pracovní list pro Social Media agenta: titulkový generátor (20 háčků na téma).

## 4. Poznámka k obrázku od Adama

Schéma s položkami dream outcome, delivery mechanism, speed of results, guarantee a result nepochází od Dana Koea. Je to variace na Hormoziho rovnici hodnoty nabídky (vysněný výsledek, pravděpodobnost úspěchu, čas, úsilí). Pro přepracování nabídky je použitelné bez ohledu na autora.

## Zdroje
- [thedankoe.com](https://thedankoe.com/)
- [Shrnutí videa o jednoosobovém byznysu 2026](https://heinhtet-space.pages.dev/sources/koe-one-person-business-2026/)
- [Rozbor jeho AI workflow (appliedai)](https://appliedai.pages.dev/blog/how-dan-koe-uses-ai)
- [dan-koe skill (kluless13)](https://www.skills.sh/kluless13/claude-skills/dan-koe)
- [one-person-business skill (kluless13)](https://agent-skills.md/skills/kluless13/claude-skills/one-person-business)
- [Agent Skills Academy](https://www.skool.com/agentskillsacademy/how-to-build-a-business-using-ai-skills-chaining-and-the-folder-that-runs-it)
