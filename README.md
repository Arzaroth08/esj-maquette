# Maquette de refonte : esj-lille.fr

Proposition de refonte du site de l'ESJ Lille. Maquette de travail, non officielle, non indexée.

- `public/` : site statique (HTML/CSS, aucune dépendance), servi par Cloudflare Pages
- `build.py` + `pages.py` : régénèrent les pages (`python3 build.py`)
- Charte graphique 2025 (esjlille/charte-graphique) : couleurs, Oswald, Roboto, Dreaming Outloud, logos, icônes, motif
- Polices auto-hébergées, aucun appel à Google
- `noindex` via balise meta, `robots.txt` et en-tête `X-Robots-Tag` (`public/_headers`)

Cloudflare Pages : preset None, commande de build vide, dossier de sortie `public`.
