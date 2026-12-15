# CHANGELOG: MUDr. Eva Poubová (Opava)

## 2026-12-15, kolo 1 (přestavba mimo Lovable)
- Nový web v repu, ne v Lovable (zadání Adama 13.12.2026). Původní demo `id-preview--f7fbcb97...lovable.app` se nahrazuje.
- Fotky klienta: 6 ukázek práce z původního webu (Webnode CDN), převedeno do WebP. Doplněno 6 fotek z Unsplash (atribuce v patičce).
- Sekce: hero (slideshow z ukázek práce), pruh, O mně, pás s parallaxem, služby, ukázky práce (8 fotek), ceník, proč u nás, časté dotazy, registrace, kontakt, patička.
- Sekce recenzí vynechána: dossier uvádí RECENZE: NENALEZENY.
- Plovoucí WhatsApp tlačítko (mobil 733 669 169 je mobilní číslo, ověřit s klientem).
- Otevírací doba: dossier uvádí dva různé údaje (úvod Po-St 7:30 až 15:00, kontakt Po-Čt 7:30 až 15:00). Na webu je Po-Čt 7:30 až 15:00, Pá po domluvě. Ověřit u klienta před publikací.
- Registrace je zatím jen na úrovni rozhraní (potvrzení "Děkujeme, ozveme se" v prohlížeči), data se nikam neodesílají. Napojit na e-mail nebo Formspree před předáním klientovi.
- IČO zatím nenalezeno, patička bez IČO.

## 2026-12-15, kolo 2 (oprava podle QA 7/10)
- Meta description: oprava chybného tagu, nyní `content` 141 znaků s oborem a městem (QA bod 1).
- Mobil: minimální velikost textu 13 px (popisky, eyebrow) (QA bod 2).
- Mobil: menší mezery sekcí (52 px), nižší pásmo s parallaxem, čtvercová galerie, kratší karty. Stránka je kratší (QA bod 3).
- Reveal: obsah se odhalí i bez scrollu po 2,5 s, a bez JS zůstane viditelný (QA bod 4).
- Hero: zůstává na fotkách klienta z ukázek práce (k1, k3, k5). Obecný obrázek už v hero není (QA bod 5).
- Ukázky práce: popisky výkonu u všech fotek před a po, na mobilu vidět bez hoveru (QA bod 6).
- Otevírací doba: na webu Po-Čt 7:30 až 15:00, Pá po domluvě. Rozpor s úvodem webu zůstává k ověření u klienta (QA bod 7).
- Logo: textový wordmark (QA bod 8).

## 2026-12-15, kolo 4 (oprava podle QA kola 3, 6/10)
- Mezery mezi slovy v nadpisech h1 a h2: skript reveal-words vkládá mezeru jako textový uzel mezi spany, ne uvnitř inline-block spanu (QA bod 1).
- Bod 3 (rozpor otevírací doby Po-St vs Po-Čt): web ponechává Po-Čt 7:30 až 15:00, Pá po domluvě. Ověřit u klienta před předáním.
- Bod 2 (body 1 až 9 z kola 2) byl řešen v kole 2, viz výše.
