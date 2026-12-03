# App2AI (Uptoai): kde co je

Jediný vstup do vaultu. Všechno, co čteš nebo píšeš ty, je tady. Co čtou agenti ze svých pevných cest, zůstává na místě (viz Systém).

| Složka | Co tam je | Kdo píše |
|---|---|---|
| [[Uptoai Dashboard\|Dashboard]] (`Dashboard/`) | tvůj inbox pro COO a odpovědi COO | ty a COO |
| [[Web Points to Improve\|Web Feedback]] (`Web Feedback/`) | požadavky na web uptoai.cz, přepínač `spustit` | ty, Web agent |
| Nápady (`Nápady/`) | slogany na posty, inspirace na sociální sítě | ty, Social Media agent |
| Agenti | viz [[00-tym-agentu]] (soubory jsou ve `agenti/` v rootu repa, protože je čtou rutiny) | ty a COO |
| Systém (`Systém/`) | [[00 Start]], klávesové zkratky | COO |

## Co zůstává v rootu repa a proč (nepřesouvat)
- `agenti/`, `skilly/`, `obsah/`, `social/`, `docs/`: agenti a n8n je čtou z GitHubu podle pevné cesty, přesun by je zastavil.
- `CLAUDE.md`: Claude Code ho čte jen z rootu.
- web uptoai.cz (index.html, blog, demos, reference, ...): GitHub Pages potřebuje root.
