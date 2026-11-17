"""Assemble les pages de la maquette (en-tête et pied communs)."""
from pathlib import Path

OUT = Path(__file__).parent / "public"

NAV = [
    ("L'école", "ecole.html", "ecole"),
    ("Formations", "formations.html", "formations"),
    ("Formation continue", "formation-continue.html", "fc"),
    ("Actualités", "actualites.html", "actus"),
    ("Agenda", "agenda.html", "agenda"),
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
      <img src="img/logo-noir.webp" width="144" height="56" alt="École supérieure de journalisme de Lille">
    </a>
    <button class="menu-toggle" aria-expanded="false" aria-controls="nav">Menu</button>
    <nav class="nav" id="nav" aria-label="Navigation principale">
{links}
      <a class="btn btn-rouge" href="formations.html">Candidater</a>
    </nav>
  </div>
</header>"""


FOOTER = """<footer class="site-footer">
  <div class="wrap">
    <div class="footer-grid">
      <div>
        <a class="brand" href="index.html"><img src="img/logo-blanc.webp" width="144" height="56" alt="École supérieure de journalisme de Lille"></a>
        <address style="margin-top:20px">50 rue Gauthier-de-Châtillon<br>59046 Lille Cedex<br><a href="tel:+33320304400">03 20 30 44 00</a><br><a href="mailto:contact@esj-lille.fr">contact@esj-lille.fr</a></address>
      </div>
      <div>
        <h3>Se former</h3>
        <ul>
          <li><a href="academie.html">Académie ESJ Lille</a></li>
          <li><a href="licences-pro.html">Licences professionnelles</a></li>
          <li><a href="diplome-generaliste.html">Diplôme généraliste</a></li>
          <li><a href="prepas.html">Prépas et concours</a></li>
          <li><a href="formations-a-distance.html">Formations à distance</a></li>
          <li><a href="formation-continue.html">Formation continue</a></li>
        </ul>
      </div>
      <div>
        <h3>L'école</h3>
        <ul>
          <li><a href="ecole.html">L'école</a></li>
          <li><a href="equipe.html">Équipe et contacts</a></li>
          <li><a href="vie-etudiante.html">Vie étudiante</a></li>
          <li><a href="entreprises.html">Entreprises et alternance</a></li>
          <li><a href="international.html">International</a></li>
          <li><a href="contact.html">Contact et accès</a></li>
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
          <li><a href="soutenir.html">Faire un don</a></li>
        </ul>
      </div>
    </div>
    <div class="footer-bas">
      <span>Association loi 1901, reconnue par la profession. Certifiée Qualiopi.</span>
      <span><a href="mentions-legales.html">Mentions légales</a> &nbsp; <a href="donnees-personnelles.html">Données personnelles</a> &nbsp; <a href="accessibilite.html">Accessibilité</a></span>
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
<link rel="preload" href="fonts/Oswald-Var.woff" as="font" type="font/woff" crossorigin>
<link rel="icon" href="favicon.png">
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
    import pages, pages2
    for args in pages.PAGES + pages2.PAGES2:
        page(*args)
    print("ok", [p[0] for p in pages.PAGES])
