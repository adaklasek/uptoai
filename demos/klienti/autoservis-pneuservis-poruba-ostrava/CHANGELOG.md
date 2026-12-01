# Changelog

## Kolo 0 (první verze, Web Builder 1. 12. 2026)
- Landing page podle dossieru (tier standard): hero slideshow (3 fotky, Ken Burns), žlutý sezónní pruh přezutí, důkaz 4,8 / 5 s napočítáním a 3 citacemi, 8 služeb (4 s fotkou, 4 s ikonou), Proč k nám, O servisu, Recenze, FAQ, Poptávka, patička.
- Klient nemá web, sítě ani fotky: ilustrační fotky z Pexels (atribuce v patičce, v textu se netvrdí, že jde o tuto dílnu). Unsplash API klíč chybí.
- Logo neexistuje: typografický wordmark Barlow Condensed, PNEUSERVIS žlutě.
- Poptávka bez e-mailu (firma ho nemá): formulář složí zprávu a odešle přes WhatsApp nebo SMS na 603 446 105, potvrzovací obrazovka.
- Otevírací doba Po-Pá 8:00-16:00 podle dossieru (zdroje se rozcházejí, ověřit u klienta). Živý indikátor otevřeno/zavřeno.
- Mapa bez iframe: fotka s tlačítky Navigovat (Google) a Otevřít v Mapách (Mapy.cz).
- Bez cen, jmen, IČO, e-mailu a sociálních sítí (dossier je nemá). Bez 3D prvku (standard tier).

## Kolo 1 (přepracování podle QA kola 1, Web Builder 1. 12. 2026)
1. Kontakt: fotka v mapové kartě nahrazena Google Maps iframe (lazy, grayscale .6, 420 px desktop / 300 px mobil). Tlačítka Navigovat a Otevřít v Mapách pod mapou. Nepoužitá fotka motor-dilna-800.webp smazána.
2. Recenze: hvězdičky u citace D. C. odstraněny (hvězdy v hero odznaku zůstaly).
3. Kontakt desktop: mapa max 420 px, pravý sloupec už není delší než levý.
4. Mobil: body padding-bottom 140 px, plovoucí WhatsApp a telefon zmenšeny na 52 px.
5. Hero: "Autoservis a pneuservis v Ostravě-Martinově" jako kicker nad H1, H1 "Poctivý servis a pneu za férovou cenu".
6. Nová sekce "Jak to u nás probíhá" (3 kroky: Zavoláte, Cenu řekneme předem, Opravíme a vysvětlíme) mezi službami a Proč k nám, odkaz Postup v menu.
7. Formulář: date input nahrazen výběrem (Je mi to jedno, Tento týden, Příští týden), část dne má výchozí "Kdykoliv".
Zachováno: grafit a signální žlutá s diagonálním pruhem, sezónní pruh, blok 4,8 s počítadlem, doslovné recenze se zdrojem.
