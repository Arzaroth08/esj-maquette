"""Assemble les pages de la maquette (en-tête et pied communs)."""
from pathlib import Path

OUT = Path(__file__).parent / "public"

NAV = [
    ("L'école", "index.html#ecole", "ecole"),
    ("Formations", "formation-diplome-generaliste.html", "formations"),
    ("Formation continue", "index.html#formations", "fc"),
    ("Actualités", "actualites.html", "actus"),
    ("Agenda", "index.html#agenda", "agenda"),
]


def header(active):
    links = "\n".join(
        f'      <a href="{href}"{" aria-current=\"page\"" if key == active else ""}>{label}</a>'
        for label, href, key in NAV
    )
    return f"""<a class="skip" href="#contenu">Aller au contenu</a>
<div class="proto" role="note"><strong>Maquette de travail</strong>, proposition de refonte du site de l'ESJ Lille. Contenus en cours de validation, ne pas diffuser.</div>
<header class="site-header">
  <div class="wrap">
    <a class="brand" href="index.html" aria-label="ESJ Lille, accueil">
      <span class="brand-mark" aria-hidden="true">ESJ</span>
      <span class="brand-name">École supérieure de journalisme de Lille</span>
    </a>
    <button class="menu-toggle" aria-expanded="false" aria-controls="nav">Menu</button>
    <nav class="nav" id="nav" aria-label="Navigation principale">
{links}
      <a class="btn btn-rouge" href="formation-diplome-generaliste.html#admission">Candidater</a>
    </nav>
  </div>
</header>"""


FOOTER = """<footer class="site-footer">
  <div class="wrap">
    <div class="footer-grid">
      <div>
        <a class="brand" href="index.html"><span class="brand-mark" aria-hidden="true">ESJ</span><span class="brand-name">École supérieure de journalisme de Lille</span></a>
        <address style="margin-top:20px">50 rue Gauthier-de-Châtillon<br>59046 Lille Cedex<br><a href="tel:+33320304400">03 20 30 44 00</a><br><a href="mailto:contact@esj-lille.fr">contact@esj-lille.fr</a></address>
      </div>
      <div>
        <h3>Se former</h3>
        <ul>
          <li><a href="#">Académie ESJ Lille</a></li>
          <li><a href="#">Licences professionnelles</a></li>
          <li><a href="formation-diplome-generaliste.html">Diplôme généraliste</a></li>
          <li><a href="#">Prépas et concours</a></li>
          <li><a href="#">Formations à distance</a></li>
          <li><a href="#">Formation continue</a></li>
        </ul>
      </div>
      <div>
        <h3>L'école</h3>
        <ul>
          <li><a href="#">Histoire et valeurs</a></li>
          <li><a href="#">Équipe et formateurs</a></li>
          <li><a href="#">Vie étudiante</a></li>
          <li><a href="#">Entreprises et alternance</a></li>
          <li><a href="#">Presse</a></li>
          <li><a href="#">Nous rejoindre</a></li>
        </ul>
      </div>
      <div>
        <h3>Suivre l'ESJ</h3>
        <ul>
          <li><a href="#">Instagram</a></li>
          <li><a href="#">LinkedIn</a></li>
          <li><a href="#">YouTube</a></li>
          <li><a href="#">TikTok</a></li>
          <li><a href="#">Lettre d'information</a></li>
          <li><a href="#">Faire un don</a></li>
        </ul>
      </div>
    </div>
    <div class="footer-bas">
      <span>Association loi 1901, reconnue par la profession. Certifiée Qualiopi.</span>
      <span><a href="#">Mentions légales</a> &nbsp; <a href="#">Données personnelles</a> &nbsp; <a href="#">Accessibilité</a></span>
    </div>
  </div>
</footer>
<script src="assets/site.js" defer></script>"""


def page(fname, title, desc, active, body):
    html = f"""<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="preload" href="fonts/InterDisplay-Black.woff" as="font" type="font/woff" crossorigin>
<link rel="stylesheet" href="assets/style.css">
</head>
<body>
{header(active)}
<main id="contenu">
{body}
</main>
{FOOTER}
</body>
</html>
"""
    (OUT / fname).write_text(html, encoding="utf-8")


if __name__ == "__main__":
    import pages
    for args in pages.PAGES:
        page(*args)
    print("ok", [p[0] for p in pages.PAGES])
