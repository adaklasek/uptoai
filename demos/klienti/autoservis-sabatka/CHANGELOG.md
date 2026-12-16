# CHANGELOG Autoservis Šabatka

- Kolo 1 (16.12.2026): přestavba mimo Lovable. Nový web v repu podle feedbacku od Adama (služby v kartičkách, fotky, grafika, scroll a hover efekty). Fotky z Unsplash: 8 kusů. Doplnit na 10+ a připsat autory každé fotky (výsledky vyhledávání narazily na limit 50 požadavků za hodinu, pak se nepodařilo získat jména fotografů).
- Doména autoservis-sabatka.cz je podle zadání napadená (obsah kasína). Web nepřebírá nic ze staré domény. Klienta upozornit přes Adama.
- Kolo 2 (16.12.2026, oprava podle QA kola 1, skóre 4/10): (1) emoji hvězdičky odstraněny, hodnocení bez hvězdiček; (2) WhatsApp odkaz wa.me na +420 602 109 995 v hlavičce, hero, kontaktu a patičce; (3) sekce recenzí: dossier má jen 1 pravdivou recenzi, takže místo karet je odkaz na Firmy.cz s větou z dossieru (URL je vyhledávání na Firmy.cz, ověřit); (4) foto-8 existuje a je v repu, všechny odkazy na img/ jsou ověřené; (5) kontaktní formulář (jméno, telefon, vůz, termín) s potvrzením "Děkujeme, ozveme se", bez online rezervace; (6) JSON-LD AutoRepair a FAQPage, FAQ jako text v HTML.
- Otevřené: fotek je 8, cíl je 10+. Unsplash API vrací rate limit (50 za hodinu), jména fotografů proto nejsou doplněná. Až limit přejde, přidat 2 fotky a připsat "Foto: Jméno / Unsplash".
- Služby jsou přepsány jen na názvy z dossieru, bez vymyšlených detailů (filtry, kontrola napínání, "připravíme vůz").
