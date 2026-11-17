# Maquette de refonte : esj-lille.fr

Proposition de refonte du site de l'ESJ Lille. Maquette de travail, non officielle, non indexée.

- `public/` : site statique (HTML/CSS, aucune dépendance), servi par Cloudflare Pages
- `build.py` + `pages.py` : régénèrent les pages (`python3 build.py`)
- Charte graphique 2025 (esjlille/charte-graphique) : couleurs, Oswald, Roboto, Dreaming Outloud, logos, icônes, motif
- Polices auto-hébergées, aucun appel à Google
- `noindex` via balise meta, `robots.txt` et en-tête `X-Robots-Tag` (`public/_headers`)

Cloudflare Pages : preset None, commande de build vide, dossier de sortie `public`.

## Arborescence (23 pages)

Accueil · Formations (Académie, Licences pro, Diplôme généraliste, Prépas, À distance, Formation continue, Stages jeunes) · L'école, Équipe, Vie étudiante · International · Entreprises · Actualités + article · Agenda + événement · Contact · Soutenir · Mentions légales, Données personnelles, Accessibilité.

Les passages surlignés en jaune (`.a-verifier`) sont à compléter ou confirmer par la communication.

## Redirections

`public/_redirects` liste la correspondance entre les anciennes URL de esj-lille.fr et la nouvelle arborescence (301). À reprendre tel quel au moment de la bascule.

## Photos

Les photos sont pour l'instant chargées depuis `esj-lille.fr/wp-content/uploads/` (maquette uniquement). Pour la mise en production : les récupérer en haute définition auprès de la communication, les convertir en WebP/AVIF et les héberger avec le site. Vérifier les droits à l'image des personnes photographiées.
