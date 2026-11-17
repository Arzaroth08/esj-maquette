"""Pages ajoutées pour la maquette complète (18 pages + modèles + légal)."""

AV = '<span class="a-verifier" title="À confirmer avec la communication">{}</span>'


def av(t):
    return AV.format(t)


def fil(*items):
    parts = ['<a href="index.html">Accueil</a>']
    for label, href in items[:-1]:
        parts.append(f'<a href="{href}">{label}</a>')
    parts.append(items[-1][0])
    return '<p class="fil">' + " › ".join(parts) + "</p>"


def faits(rows):
    return '<dl class="faits">' + "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in rows) + "</dl>"


def contact(nom, role, tel, mail):
    tel_href = "+33" + tel.replace(" ", "")[1:]
    return f'''<div class="contact-box" id="contact">
        <h3 style="margin:0 0 10px">{role}</h3>
        <p><strong>{nom}</strong></p>
        <p><a href="tel:{tel_href}">{tel}</a></p>
        <p><a href="mailto:{mail}">{mail}</a></p>
      </div>'''


def page_detail(fil_html, surtitre, titre, lede, faits_rows, sections, cta=("Candidater", "#admission")):
    """Gabarit commun : en-tête de page + sommaire collant + corps."""
    som = "".join(f'<li><a href="#{sid}">{st}</a></li>' for sid, st, _ in sections if st)
    corps = "".join((f'<h2 id="{sid}">{st}</h2>' if st else "") + html for sid, st, html in sections)
    cta_html = f'<a class="btn btn-rouge" href="{cta[1]}">{cta[0]}</a>' if cta else ""
    return f'''
<div class="wrap">
  {fil_html}
  <header class="page-head">
    <p class="muted" style="margin:0">{surtitre}</p>
    <h1>{titre}</h1>
    <p class="lede">{lede}</p>
    {faits(faits_rows) if faits_rows else ""}
  </header>
</div>
<div class="wrap section">
  <div class="cols">
    <aside class="sommaire" aria-label="Sommaire">
      <ol>{som}</ol>
      {cta_html}
    </aside>
    <article class="prose">{corps}</article>
  </div>
</div>
'''


def page_simple(fil_html, titre, lede, corps):
    return f'''
<div class="wrap">
  {fil_html}
  <header class="page-head">
    <h1>{titre}</h1>
    <p class="lede">{lede}</p>
  </header>
</div>
<div class="wrap section">{corps}</div>
'''


F = ("Formations", "formations.html")

# ---------------------------------------------------------------- Formations
PARCOURS = """
<div class="parcours">
  <a href="academie.html"><img src="img/icones/academie.webp" alt=""><span class="niveau">Après le bac</span><div><h3>Académie ESJ Lille</h3><p>Une licence à l'Université de Lille et la préparation aux concours, de la L1 à la L3.</p></div><span class="format">1 à 3 ans, à Lille</span><span class="fl" aria-hidden="true">›</span></a>
  <a href="licences-pro.html"><img src="img/icones/proxi.webp" alt=""><span class="niveau">Bac +3</span><div><h3>Licences professionnelles</h3><p>Journalisme de sport, journalisme de proximité à Lille ou à Nancy.</p></div><span class="format">1 an, alternance possible</span><span class="fl" aria-hidden="true">›</span></a>
  <a href="diplome-generaliste.html"><img src="img/icones/master.webp" alt=""><span class="niveau">Bac +5</span><div><h3>Diplôme généraliste, grade master</h3><p>Deux ans, six spécialisations, double diplôme avec Sciences Po Lille.</p></div><span class="format">2 ans, à Lille</span><span class="fl" aria-hidden="true">›</span></a>
  <a href="prepas.html"><img src="img/icones/edc.webp" alt=""><span class="niveau">Concours</span><div><h3>Prépas et concours</h3><p>Prépa égalité des chances, prépa hybride, téléprépa, coachings.</p></div><span class="format">Sur place ou à distance</span><span class="fl" aria-hidden="true">›</span></a>
  <a href="formations-a-distance.html"><img src="img/icones/multimedias.webp" alt=""><span class="niveau">À distance</span><div><h3>Formations à distance</h3><p>Licence de journalisme numérique, masters en management des médias, climat et médias.</p></div><span class="format">Depuis l'étranger</span><span class="fl" aria-hidden="true">›</span></a>
  <a href="formation-continue.html"><img src="img/icones/telepreparation.webp" alt=""><span class="niveau">Professionnels</span><div><h3>Formation continue</h3><p>Sessions courtes, VAE, formations certifiées Qualiopi.</p></div><span class="format">Toute l'année</span><span class="fl" aria-hidden="true">›</span></a>
  <a href="stages-jeunes.html"><img src="img/icones/emi.webp" alt=""><span class="niveau">11-20 ans</span><div><h3>Stages jeunes</h3><p>Une semaine de journalisme pendant les vacances scolaires.</p></div><span class="format">Lille et Paris</span><span class="fl" aria-hidden="true">›</span></a>
</div>
"""

FORMATIONS = f'''
<div class="wrap">
  {fil(F)}
  <header class="page-head" style="border-bottom:0">
    <h1>Formations</h1>
    <p class="lede">Du lycée à la reconversion, l'ESJ Lille accompagne chaque étape pour devenir journaliste. Trouvez la formation qui correspond à votre niveau.</p>
  </header>
</div>
<div class="wrap" style="padding-bottom:clamp(48px,6vw,80px)">{PARCOURS}</div>
<section class="section section-ecole">
  <div class="wrap">
    <div class="modele">
      <div>
        <h2 class="encart">Devenir journaliste</h2>
        <p class="lede" style="margin-top:20px">En France, la voie la plus courante passe par une des 14 écoles reconnues par la profession, accessibles sur concours après un bac +2 ou un bac +3.</p>
      </div>
      <ol class="etapes prose" style="margin:0">
        <li><div><strong>Après le bac</strong>Une licence, idéalement avec l'Académie ESJ Lille, pour la culture générale et la méthode.</div></li>
        <li><div><strong>Bac +2 ou bac +3</strong>Préparer les concours des écoles reconnues : prépa, téléprépa ou coaching.</div></li>
        <li><div><strong>Entrée en école</strong>Licence professionnelle en un an, ou diplôme de niveau master en deux ans.</div></li>
        <li><div><strong>Premier poste</strong>Stages, alternance et réseau des anciens ouvrent les portes des rédactions.</div></li>
      </ol>
    </div>
  </div>
</section>
'''

# ---------------------------------------------------------------- Académie
ACADEMIE = page_detail(
    fil(F, ("Académie ESJ Lille",)),
    "Après le bac, avec l'Université de Lille",
    "Académie ESJ Lille",
    "Une licence de l'Université de Lille et, en parallèle, une formation au journalisme de l'ESJ Lille. En troisième année, une préparation intensive aux concours des écoles reconnues.",
    [("Durée", "1 à 3 ans"), ("Places en L1", "175 par an"), ("Cours ESJ", "6 à 8 h par semaine"), ("Admis en école reconnue", "67 %")],
    [
        ("principe", "Le principe", """<p>Les étudiants suivent une licence de l'Université de Lille et, en parallèle, les cours de l'ESJ Lille, intégrés à leur emploi du temps grâce à des équivalences. À la fin, ils obtiennent une licence (180 ECTS) et un certificat d'initiation au journalisme.</p>
<div class="annees">
  <div><h3>L1 et L2</h3><p>Culture générale, initiation aux médias, écriture, anglais des médias. Une partie de la L2 peut se faire à l'étranger avec Erasmus.</p></div>
  <div><h3>L3</h3><p>Préparation intensive aux concours des écoles reconnues : épreuves écrites et orales, coaching, anglais.</p></div>
</div>
<p>Environ 190 heures de cours ESJ par an. En moyenne sur quatre ans, 67 % des étudiants ont intégré une formation au journalisme reconnue par la profession.</p>"""),
        ("admission", "Admission", f"""<ul>
<li><strong>En L1</strong> : sur Parcoursup, phase de vœux de janvier à mars ({av("dates 2027 à confirmer")}).</li>
<li><strong>En L2 ou L3</strong> : avec 60 ou 120 ECTS, ou après une ou deux années de CPGE, sur eCandidat puis formulaire de l'ESJ Lille.</li>
</ul>
<p>Le dossier est examiné sur les résultats scolaires et la motivation. Les attendus : bonne maîtrise du français et de l'anglais, culture générale, intérêt pour les médias, autonomie.</p>"""),
        ("frais", "Frais", """<table class="frais"><thead><tr><th scope="col">Année</th><th scope="col">Frais annuels</th></tr></thead><tbody>
<tr><td>L1 et L2</td><td>de 0 € à 3 700 €</td></tr>
<tr><td>L3</td><td>de 0 € à 4 500 €</td></tr>
<tr><td>Frais de dossier Parcoursup</td><td>0 € (boursiers) ou 100 €</td></tr>
</tbody></table>
<p>Le montant dépend de l'échelon de bourse. Paiement : un acompte en juillet, puis le solde en une ou quatre fois.</p>"""),
        ("contact", "Contact", contact("Annick Cartigny", "Une question sur l'Académie ?", "03 20 30 44 36", "annick.cartigny@esj-lille.fr")),
    ],
)

# ---------------------------------------------------------------- Licences pro
LICENCES = page_detail(
    fil(F, ("Licences professionnelles",)),
    "Bac +3, avec l'Université de Lille",
    "Licences professionnelles",
    "Un an pour devenir journaliste opérationnel, en formation initiale ou en alternance. Deux filières : le sport et l'information de proximité.",
    [("Niveau d'entrée", "Bac +2"), ("Durée", "1 an"), ("Alternance", "Possible"), ("Diplômes", "Licence pro + certificat ESJ")],
    [
        ("sport", "Journalisme de sport", """<p>La seule formation spécialisée en journalisme de sport parmi les écoles reconnues. Environ 15 étudiants par promotion, 11<sup>e</sup> promotion en 2026-2027.</p>
<ul>
<li>Formation transmédia : presse écrite, radio, télévision, agence, web.</li>
<li>Quinze week-ends de reportage et la couverture d'événements réels, comme Paris-Roubaix.</li>
<li>Seize semaines de stage en rédaction.</li>
<li>Nouveau en 2026 : la filière est accessible en apprentissage.</li>
</ul>
<p>Rédactions partenaires : L'Équipe, Radio France, RMC Sport, Canal+, Eurosport, beIN Sport, Le Parisien, entre autres.</p>"""),
        ("proximite", "Journalisme de proximité", """<p>La presse écrite et le web au plus près des territoires : actualité locale, écriture web, photo, données, podcast.</p>
<div class="annees">
  <div><h3>À Lille</h3><p>En formation initiale (stage d'un mois et CDD d'été de dix semaines en presse locale) ou en apprentissage pendant un an.</p></div>
  <div><h3>À Nancy</h3><p>En contrat de professionnalisation avec le groupe Ebra, à Houdemont dans les locaux de L'Est Républicain : 672 heures de cours et 1 148 heures en rédaction.</p></div>
</div>"""),
        ("admission", "Admission", """<p>Le concours est ouvert dès 120 ECTS (bac +2). Il comprend une inscription en ligne, un dossier pédagogique et un oral à distance de 30 minutes.</p>
<ol class="etapes">
<li><div><strong>Session 1</strong>Inscriptions jusqu'au 4 février 2027, oral du 16 au 19 mars.</div></li>
<li><div><strong>Session 2</strong>Inscriptions du 15 au 28 avril, oral les 20 et 21 mai.</div></li>
<li><div><strong>Session 3</strong>Inscriptions du 27 mai au 8 juin, oral les 24 et 25 juin.</div></li>
</ol>
<p class="muted" style="font-size:15px">Dates de la filière proximité à Lille. Les dates de la filière sport et de Nancy sont à confirmer.</p>"""),
        ("frais", "Frais", """<table class="frais"><thead><tr><th scope="col">Situation</th><th scope="col">Frais annuels</th></tr></thead><tbody>
<tr><td>En alternance</td><td>pris en charge par l'Afdas</td></tr>
<tr><td>Formation initiale, boursiers</td><td>de 0 € à 4 000 €</td></tr>
<tr><td>Formation initiale, non-boursiers</td><td>de 5 250 € à 6 000 €</td></tr>
</tbody></table>
<p>En alternance, l'étudiant est rémunéré selon son âge et ne paie que les frais de dossier et la CVEC.</p>"""),
        ("contact", "Contact", contact("Séverine Batot", "Filières sport et proximité à Lille", "03 20 30 44 44", "severine.batot@esj-lille.fr")
         + contact("Lucas Valdenaire", "Filière proximité à Nancy", "03 20 30 44 72", "lucas.valdenaire@esj-lille.fr").replace('id="contact"', '')),
    ],
)

# ---------------------------------------------------------------- Prépas
PREPAS = page_detail(
    fil(F, ("Prépas et concours",)),
    "Préparer les concours des écoles de journalisme",
    "Prépas et concours",
    "Quatre façons de se préparer aux concours des écoles reconnues par la profession, selon votre situation, votre budget et votre lieu de vie.",
    [],
    [
        ("comparer", "Comparer les prépas", """<div style="overflow-x:auto"><table class="frais comparatif">
<thead><tr><th scope="col">Formule</th><th scope="col">Pour qui</th><th scope="col">Format</th><th scope="col">Prix</th></tr></thead><tbody>
<tr><td><strong>Prépa égalité des chances</strong></td><td>Boursiers, en L3 ou master</td><td>30 semaines, dont 4 en présentiel à Lille, Bondy et Paris</td><td>Gratuite</td></tr>
<tr><td><strong>Prépa hybride Lille</strong></td><td>Habitants de la métropole lilloise</td><td>184 h : cours du soir mardi et jeudi, et travail en ligne</td><td>2 100 €</td></tr>
<tr><td><strong>Téléprépa</strong></td><td>Tout le monde, sans sélection</td><td>En ligne, environ 12 h par semaine, de septembre à avril</td><td>1 490 €</td></tr>
<tr><td><strong>Semaine de coaching</strong></td><td>Admissibles et candidats</td><td>Une semaine en présentiel à Lille ou à Paris</td><td>800 €, ou 590 € avec la téléprépa</td></tr>
</tbody></table></div>"""),
        ("edc", "Prépa égalité des chances", """<p>Créée avec le Bondy Blog, elle prend en charge la formation, les inscriptions aux concours et les déplacements, grâce à ses mécènes (fondation TF1, France Télévisions, groupe M6, fondation Culture et Diversité, département du Nord).</p>
<ul><li>25 à 30 jeunes par promotion, au moins six concours passés chacun.</li><li>Un journaliste référent pour chaque élève.</li><li>Depuis 2009, 60 à 85 % des participants ont intégré une école reconnue.</li></ul>"""),
        ("hybride", "Prépa hybride Lille", """<p>Des cours du soir à l'école les mardis et jeudis de 18 h 30 à 20 h 30, un samedi matin par trimestre, et du travail en ligne. De septembre 2026 à avril 2027, avec des oraux blancs pour les admissibles.</p>"""),
        ("teleprepa", "Téléprépa", f"""<p>Quiz, devoirs corrigés individuellement, visioconférences et oraux blancs, sur la plateforme de l'école. En 2024, 85 % des participants ont été admissibles et 55 % admis.</p>
<p>Option module renforcé d'actualité : +340 €. Une téléprépa est aussi proposée pour le concours de la filière sport ({av("tarif à confirmer")}).</p>"""),
        ("oraux", "Coaching des oraux", f"""<p>Un accompagnement pour les oraux d'écoles de journalisme, le grand oral du bac, les PASS/LAS et les écoles de commerce ({av("détails et tarifs à compléter")}).</p>"""),
        ("contact", "Contact", contact("Rachel Bertout", "Une question sur les prépas ?", "03 20 30 44 35", "rachel.bertout@esj-lille.fr")),
    ],
    cta=("S'inscrire", "#contact"),
)

# ---------------------------------------------------------------- À distance
DISTANCE = page_detail(
    fil(F, ("Formations à distance",)),
    "Pour les francophones à l'étranger",
    "Formations à distance",
    "Des diplômes de l'Université de Lille et de l'ESJ Lille, suivis depuis votre pays, avec des journalistes et des enseignants qui vous corrigent individuellement.",
    [("Étudiants", "Plus de 30 nationalités"), ("Format", "100 % en ligne"), ("Niveaux", "Bac +3 et bac +5"), ("Depuis", "2004")],
    [
        ("licence", "Licence de journalisme numérique", """<p>Une licence professionnelle de presse écrite et en ligne, en dix mois, avec un stage de 6 à 12 semaines dans une rédaction de votre pays. 12 nationalités en 2024.</p>
<ul><li>Écriture, vérification de l'information, déontologie, desk.</li><li>Vidéo mobile, OSINT, désinformation, intelligence artificielle.</li><li>Pour les titulaires d'un bac +2 résidant hors de France. 2 500 €.</li></ul>"""),
        ("management", "Master international en management des médias", """<p>Un master 2 coorganisé avec l'IAE Lille depuis 2004, accessible avec un bac +4. 20 nationalités en 2024.</p>"""),
        ("climat", "Master 2 Climat et médias", f"""<p>{av("Présentation, durée et tarif à compléter par l'équipe pédagogique.")}</p>"""),
        ("admission", "Admission", """<p>Sélection sur dossier par un jury de l'Université de Lille et de l'ESJ Lille. Un ordinateur et une connexion internet suffisent.</p>"""),
        ("contact", "Contact", """<div class="contact-box" id="contact"><h3 style="margin:0 0 10px">Relations internationales</h3><p><a href="mailto:relations-internationales@esj-lille.fr">relations-internationales@esj-lille.fr</a></p></div>"""),
    ],
)

# ---------------------------------------------------------------- Formation continue
FC = page_detail(
    fil(("Formation continue",)),
    "Pour les professionnels",
    "Formation continue",
    "Depuis plus de 30 ans, l'ESJ Lille forme les journalistes en poste et toutes celles et ceux qui ont besoin du savoir-faire journalistique.",
    [("Certification", "Qualiopi"), ("Groupes", "5 à 15 personnes"), ("Pratique", "Plus de 50 %"), ("Format", "Sur place ou à distance")],
    [
        ("sessions", "Les sessions", f"""<p>Des journées de 7 heures, en petits groupes, où les mises en situation occupent plus de la moitié du temps. Le catalogue complet est en ligne.</p>
<p><a class="btn" href="#">Voir le catalogue des formations</a></p>
<p>{av("Ajouter ici 4 à 6 formations phares (titre, durée, prochaine date).")}</p>"""),
        ("vae", "Validation des acquis (VAE)", """<p>Faites reconnaître votre expérience de journaliste par un diplôme. L'école est certifiée Qualiopi pour l'accompagnement à la VAE.</p>"""),
        ("financer", "Financer sa formation", f"""<p>{av("Détailler les financements possibles : employeur, Afdas, OPCO, CPF.")}</p>"""),
        ("inscription", "S'inscrire", """<ul><li>Par téléphone, par mail ou par courrier auprès du service formation continue.</li><li>Confirmation et convention au plus tard trois semaines avant la session, ou sous 36 heures pour une inscription tardive.</li><li>Adaptations possibles en cas de handicap, avec notre référente.</li></ul>"""),
        ("contact", "Contact", f"""<div class="contact-box" id="contact"><h3 style="margin:0 0 10px">Service formation continue</h3><p><strong>Sidonie Watrigant</strong>, directrice</p><p><strong>Pauline Hauet</strong>, coordinatrice</p><p>{av("Téléphone et mail du service à ajouter")}</p></div>"""),
    ],
    cta=("Voir le catalogue", "#sessions"),
)

# ---------------------------------------------------------------- Stages jeunes
STAGES = page_detail(
    fil(F, ("Stages jeunes",)),
    "11-20 ans, pendant les vacances",
    "Stages jeunes",
    "Une semaine pour découvrir le journalisme dans les studios et la salle de rédaction de l'école, encadrée par des journalistes en activité.",
    [("Âge", "11 à 20 ans"), ("Durée", "Une semaine"), ("Horaires", "9 h 30 à 17 h 30"), ("Lieux", "Lille et Paris")],
    [
        ("stages", "Les stages", f"""<div class="annees">
  <div><h3>Actualité générale</h3><p>Reportage, interview, écriture : réaliser son propre journal. À Lille et à Paris.</p></div>
  <div><h3>Journalisme de sport</h3><p>Couvrir un événement sportif comme un pro.</p></div>
  <div><h3>Reporter d'images</h3><p>Tourner et monter un reportage vidéo.</p></div>
  <div><h3>Écriture de séries</h3><p>Imaginer et écrire une série, pour les 15-25 ans.</p></div>
</div>
<p>{av("Ajouter les dates 2027 et les tarifs de chaque stage.")}</p>"""),
        ("pratique", "Infos pratiques", """<ul><li>Repas au restaurant universitaire voisin, ou sur place à l'école.</li><li>Hébergement possible selon les sessions.</li><li>Remboursement intégral si l'école annule le stage.</li></ul>"""),
    ],
    cta=("Réserver un stage", "#stages"),
)

# ---------------------------------------------------------------- L'école
ECOLE = page_detail(
    fil(("L'école",)),
    "Depuis 1924",
    "L'école",
    "Une des premières écoles de journalisme d'Europe, et la première créée parmi les 14 formations reconnues par la profession en France.",
    [("Création", "1924"), ("Statut", "Association loi 1901"), ("Écoles reconnues en France", "14"), ("Certification", "Qualiopi")],
    [
        ("histoire", "Histoire", f"""<p>Fondée en 1924 à Lille, l'école a fêté son centenaire en 2024. {av("Ajouter 4 ou 5 dates marquantes : fondateurs, reconnaissance par la profession, arrivée rue Gauthier-de-Châtillon, partenariats avec Sciences Po Lille et l'Université de Lille.")}</p>"""),
        ("valeurs", "Valeurs", """<div class="modele" style="grid-template-columns:1fr"><dl>
<div><dt>Associative</dt><dd>Une association loi 1901, gouvernée avec la profession.</dd></div>
<div><dt>Indépendante</dt><dd>Aucun groupe de presse ni fonds d'investissement ne la contrôle.</dd></div>
<div><dt>Non lucrative</dt><dd>Des frais de scolarité calculés selon les revenus des familles.</dd></div>
</dl></div>"""),
        ("organisation", "Organisation", f"""<p>{av("Présenter la gouvernance : président, conseil d'administration, direction générale, direction des études.")}</p>
<p><a class="lien" href="equipe.html">Qui contacter à l'école</a></p>"""),
        ("locaux", "Les locaux", f"""<img class="photo" src="https://esj-lille.fr/wp-content/uploads/2023/05/36-shootingESJ2_20211026-NLEE5288-2.webp" alt="La façade en briques de l'ESJ Lille" loading="lazy" decoding="async">
<p>Au 50 rue Gauthier-de-Châtillon à Lille : salle de rédaction, studios de télévision et de radio, grand amphithéâtre. {av("Compléter : équipements, centre de documentation.")}</p>"""),
        ("partenaires", "Partenaires", """<p>Université de Lille, Sciences Po Lille, IAE Lille, et des dizaines de rédactions partenaires pour les stages et l'alternance. L'école est membre de la CEJ et de la Fesic, et labellisée Erasmus+.</p>"""),
        ("recrutement", "Nous rejoindre", f"""<p>{av("Lien vers les offres d'emploi et l'appel à intervenants.")}</p>"""),
    ],
    cta=None,
)

# ---------------------------------------------------------------- Équipe
def personne(nom, role, tel=None, mail=None):
    lignes = f"<strong>{nom}</strong><span>{role}</span>"
    if tel:
        lignes += f'<a href="tel:+33{tel.replace(" ", "")[1:]}">{tel}</a>'
    if mail:
        lignes += f'<a href="mailto:{mail}">{mail}</a>'
    return f'<li><div class="ph" aria-hidden="true"></div><div>{lignes}</div></li>'


EQUIPE = page_simple(
    fil(("L'école", "ecole.html"), ("Équipe",)),
    "Qui contacter",
    "Une question sur une formation, un concours ou un partenariat ? Voici la bonne personne.",
    f"""<div class="annuaire-groupes">
<section><h2 class="h-groupe">Admissions et formations</h2><ul class="annuaire">
{personne("Annick Cartigny", "Académie ESJ Lille", "03 20 30 44 36", "annick.cartigny@esj-lille.fr")}
{personne("Séverine Batot", "Licences pro sport et proximité", "03 20 30 44 44", "severine.batot@esj-lille.fr")}
{personne("Lucas Valdenaire", "Licence pro proximité, Nancy", "03 20 30 44 72", "lucas.valdenaire@esj-lille.fr")}
{personne("Nassira Allouss", "Diplôme généraliste", "03 20 30 44 10", "nassira.allouss@esj-lille.fr")}
{personne("Rachel Bertout", "Prépas et concours", "03 20 30 44 35", "rachel.bertout@esj-lille.fr")}
</ul></section>
<section><h2 class="h-groupe">Formation continue</h2><ul class="annuaire">
{personne("Sidonie Watrigant", "Directrice de la formation continue")}
{personne("Pauline Hauet", "Coordinatrice de la formation continue")}
</ul></section>
<section><h2 class="h-groupe">Communication et presse</h2><ul class="annuaire">
{personne("Adeline Hamonet", "Responsable communication et marketing, contact presse")}
</ul></section>
<section><h2 class="h-groupe">Direction</h2><p>{av("Ajouter la direction générale et la direction des études, avec photos.")}</p></section>
</div>""",
)

# ---------------------------------------------------------------- Vie étudiante
VIE = page_detail(
    fil(("L'école", "ecole.html"), ("Vie étudiante",)),
    "Étudier à Lille",
    "Vie étudiante",
    "Des médias étudiants, des associations et une ville étudiante : la vie à l'ESJ ne se limite pas aux cours.",
    [],
    [
        ("medias", "Médias étudiants", f"""<img class="photo" src="https://esj-lille.fr/wp-content/uploads/2026/11/esj-lille-etudiant-e-s-octobre-2024119-1024x683.jpg" alt="Une étudiante travaille sur son ordinateur" loading="lazy" decoding="async"><p>{av("Présenter les médias étudiants et le magazine école.")}</p>"""),
        ("associations", "Associations", f"""<p>{av("BDE, comité des fêtes, associations sportives et culturelles.")}</p>"""),
        ("logement", "Se loger et se restaurer", f"""<p>Un restaurant universitaire se trouve à côté de l'école. {av("Ajouter les conseils logement (CROUS, résidences partenaires).")}</p>"""),
        ("handicap", "Handicap", """<p>Une référente handicap accompagne les étudiants et les stagiaires pour adapter les cours et les examens. Contactez-la avant la rentrée.</p>"""),
        ("aides", "Bourses et aides", """<p>Les frais de scolarité dépendent des revenus du foyer et de l'échelon de bourse du CROUS. L'école facilite aussi l'accès à des prêts étudiants.</p>"""),
    ],
    cta=None,
)

# ---------------------------------------------------------------- International
INTERNATIONAL = page_detail(
    fil(("International",)),
    "Une école ouverte sur le monde",
    "International",
    "Des étudiants de dizaines de pays, des reportages à l'étranger et un département qui forme des journalistes dans plus de 50 pays.",
    [("Pays d'intervention", "Plus de 50"), ("Diplômés internationaux", "Plus de 600"), ("Label", "Erasmus+"), ("Département international", "Depuis 1992")],
    [
        ("etudier", "Étudier à l'ESJ Lille", """<p>Le diplôme généraliste accueille chaque année une dizaine d'étudiants internationaux, avec une procédure d'admission dédiée (niveau C1 en français).</p>
<p><a class="lien" href="diplome-generaliste.html#admission">Admission au diplôme généraliste</a></p>"""),
        ("distance", "Se former à distance", """<p>Licence de journalisme numérique et master en management des médias, depuis votre pays.</p><p><a class="lien" href="formations-a-distance.html">Les formations à distance</a></p>"""),
        ("mobilite", "Mobilité des étudiants", """<ul><li>Spécialisation journalisme international en deuxième année, avec un reportage à l'étranger.</li><li>Échange avec l'Université Laval, au Québec.</li><li>Année de césure possible.</li></ul>"""),
        ("cooperation", "Coopération internationale", """<p>Depuis 1992, l'école forme, audite et conseille des médias hors de France, de la Moldavie au Burundi en passant par l'Afrique de l'Ouest. Elle conçoit aussi des formations sur mesure.</p>"""),
        ("erasmus", "Erasmus+", f"""<p>Labellisée en 2023. {av("Lien vers la charte ECHE et la déclaration de politique Erasmus+.")}</p>"""),
        ("contact", "Contact", """<div class="contact-box" id="contact"><h3 style="margin:0 0 10px">Relations internationales</h3><p><a href="mailto:relations-internationales@esj-lille.fr">relations-internationales@esj-lille.fr</a></p></div>"""),
    ],
    cta=None,
)

# ---------------------------------------------------------------- Entreprises
ENTREPRISES = page_detail(
    fil(("Entreprises",)),
    "Recruter, soutenir, former",
    "Entreprises et médias",
    "Accueillez nos stagiaires et nos alternants, recrutez nos diplômés, formez vos équipes ou soutenez l'école.",
    [],
    [
        ("recruter", "Recruter", """<p>Créez gratuitement un compte recruteur sur la plateforme Communauté ESJ Lille : publiez vos offres, consultez la CVthèque et recevez des alertes de candidats.</p><p><a class="btn" href="#">Créer un compte recruteur</a></p>"""),
        ("stages", "Stages et alternance", f"""<ul><li>Stage d'été de deux mois en presse quotidienne régionale, entre les deux années du diplôme généraliste.</li><li>Stages de deuxième année dans le média de spécialité.</li><li>Alternance en licence pro et en deuxième année du diplôme généraliste.</li></ul><p>{av("Ajouter un contact par type de stage.")}</p>"""),
        ("taxe", "Taxe d'apprentissage", f"""<p>Le solde de la taxe d'apprentissage finance les bourses, le matériel et la Prépa égalité des chances. {av("Ajouter le code UAI et la marche à suivre sur la plateforme SOLTéA.")}</p>"""),
        ("former", "Former vos équipes", """<p>Sessions de formation continue et formations sur mesure pour les rédactions et les services de communication.</p><p><a class="lien" href="formation-continue.html">La formation continue</a></p>"""),
        ("contact", "Contact", """<div class="contact-box" id="contact"><h3 style="margin:0 0 10px">Partenariats et recrutement</h3><p><strong>Adeline Hamonet</strong>, responsable communication et marketing</p></div>"""),
    ],
    cta=("Nous contacter", "#contact"),
)

# ---------------------------------------------------------------- Agenda
def evt(jour, mois, titre, info, href="#", important=False, passe=False):
    cls = "evt" + (" important" if important else "") + (" passe" if passe else "")
    return f'<a class="{cls}" href="{href}"><time>{jour}<small>{mois}</small></time><h3>{titre}</h3><p>{info}</p></a>'


AGENDA = page_simple(
    fil(("Agenda",)),
    "Agenda",
    "Journées portes ouvertes, conférences, salons et dates des concours.",
    f"""<h2 class="h-groupe">À venir</h2>
<div class="agenda">
{evt("23", "novembre 2026", "Conférence de Zeinab Badawi", "17 h, grand amphithéâtre", "article.html")}
{evt("28", "novembre 2026", "Journée portes ouvertes", "9 h à 17 h, à l'école", "evenement.html", True)}
{evt("12", "décembre 2026", "Journée portes ouvertes en ligne", "9 h à 13 h 15")}
{evt("14", "janvier 2027", "Salon du Lycéen et de l'Étudiant", "9 h à 18 h, Lille Grand Palais")}
{evt("30", "janvier 2027", "Journée portes ouvertes", "9 h à 17 h, à l'école")}
{evt("4", "février 2027", "Fin des inscriptions aux concours", "Diplôme généraliste et licence pro, session 1", "diplome-generaliste.html#admission", True)}
{evt("18", "février 2027", "Dossiers pédagogiques en ligne", "Jusqu'au 25 février, diplôme généraliste", "diplome-generaliste.html#admission")}
</div>
<h2 class="h-groupe" style="margin-top:64px">Passés</h2>
<div class="agenda">
{evt("14", "novembre 2026", "Journalivre, salon du livre journalisme et médias", "3<sup>e</sup> édition", passe=True)}
</div>""",
)

EVENEMENT = f'''
<div class="wrap">
  {fil(("Agenda", "agenda.html"), ("Journée portes ouvertes",))}
  <header class="article-head">
    <div class="meta"><span class="cat">Portes ouvertes</span><time datetime="2026-11-28">Samedi 28 novembre 2026</time></div>
    <h1>Journée portes ouvertes</h1>
    <p class="lede">Rencontrez l'équipe pédagogique et les étudiants, visitez les studios et posez toutes vos questions sur les formations et les concours.</p>
  </header>
  <figure class="article-fig"><img class="photo" src="https://esj-lille.fr/wp-content/uploads/2024/12/esj-lille-jpo-3-fev_2638-1024x683.jpg" alt="Une intervenante au micro lors d'une journée portes ouvertes" loading="lazy" decoding="async"><figcaption>Journée portes ouvertes, février 2024.</figcaption></figure>
  <div class="article-corps" style="padding-bottom:clamp(64px,8vw,112px)">
    <div class="prose">
      <h2>Au programme</h2>
      <ul>
        <li>Présentations de chaque formation, de l'Académie au diplôme généraliste.</li>
        <li>Visite des studios de télévision et de radio et de la salle de rédaction.</li>
        <li>Échanges avec les étudiants et les responsables des concours.</li>
        <li>Conseils pour préparer les concours des écoles reconnues.</li>
      </ul>
      <p>{av("Ajouter le programme horaire détaillé.")}</p>
      <h2>Vous ne pouvez pas venir ?</h2>
      <p>Une journée portes ouvertes en ligne a lieu le samedi 12 décembre, de 9 h à 13 h 15.</p>
    </div>
    <aside class="infos" aria-label="Informations pratiques">
      <dl>
        <dt>Date</dt><dd>Samedi 28 novembre 2026</dd>
        <dt>Horaires</dt><dd>9 h à 17 h</dd>
        <dt>Lieu</dt><dd>50 rue Gauthier-de-Châtillon, Lille</dd>
        <dt>Entrée</dt><dd>Gratuite, sur inscription</dd>
      </dl>
      <a class="btn btn-rouge" href="#">S'inscrire</a>
    </aside>
  </div>
</div>
'''

# ---------------------------------------------------------------- Contact
CONTACT = page_simple(
    fil(("Contact",)),
    "Contact et accès",
    "Pour une question précise, écrivez directement à la personne qui suit votre formation.",
    f"""<div class="contact-grille">
  <div>
    <h2 class="h-groupe">Accueil</h2>
    <address class="adresse">École supérieure de journalisme de Lille<br>50 rue Gauthier-de-Châtillon<br>59046 Lille Cedex</address>
    <p><a href="tel:+33320304400">03 20 30 44 00</a><br><a href="mailto:contact@esj-lille.fr">contact@esj-lille.fr</a></p>
    <p>{av("Horaires d'ouverture de l'accueil")}</p>
    <h2 class="h-groupe" style="margin-top:40px">Venir à l'école</h2>
    <p>{av("Métro, bus, V'Lille, parkings à proximité")}</p>
  </div>
  <div class="ph" style="min-height:360px"><span>Plan d'accès (carte sans traceur, type OpenStreetMap)</span></div>
</div>
<h2 class="h-groupe" style="margin-top:64px">Par formation</h2>
<ul class="annuaire">
{personne("Annick Cartigny", "Académie ESJ Lille", "03 20 30 44 36", "annick.cartigny@esj-lille.fr")}
{personne("Séverine Batot", "Licences pro", "03 20 30 44 44", "severine.batot@esj-lille.fr")}
{personne("Nassira Allouss", "Diplôme généraliste", "03 20 30 44 10", "nassira.allouss@esj-lille.fr")}
{personne("Rachel Bertout", "Prépas et concours", "03 20 30 44 35", "rachel.bertout@esj-lille.fr")}
</ul>
<p style="margin-top:32px"><a class="lien" href="equipe.html">Tous les contacts</a></p>""",
)

# ---------------------------------------------------------------- Soutenir
SOUTENIR = page_detail(
    fil(("Soutenir l'école",)),
    "Faire un don, verser la taxe d'apprentissage",
    "Soutenir l'école",
    "Une école associative et indépendante vit de ses soutiens. Chaque don aide un étudiant à financer ses études ou son matériel.",
    [],
    [
        ("don", "Faire un don", f"""<p>Les dons des particuliers alimentent notamment la bourse Fontaine, qui aide des étudiants à financer leur scolarité. {av("Préciser la déduction fiscale applicable.")}</p><p><a class="btn btn-rouge" href="#">Faire un don en ligne</a></p>"""),
        ("taxe", "Taxe d'apprentissage", """<p>Entreprises, affectez le solde de votre taxe d'apprentissage à l'ESJ Lille.</p><p><a class="lien" href="entreprises.html#taxe">Comment verser la taxe</a></p>"""),
        ("mecenat", "Mécénat", """<p>La Prépa égalité des chances existe grâce à ses mécènes : fondation TF1, France Télévisions, groupe M6, fondation Culture et Diversité, département du Nord.</p>"""),
    ],
    cta=("Faire un don", "#don"),
)

# ---------------------------------------------------------------- Légal
def legal(titre, slug, contenu):
    return (slug, f"{titre} | ESJ Lille", titre, "", page_simple(fil((titre,)), titre, "", f'<div class="prose">{contenu}</div>'))


LEGAL_NOTE = av("Texte à reprendre du site actuel et à faire valider.")
MENTIONS = f"""<h2>Éditeur</h2><p>École supérieure de journalisme de Lille, association loi 1901, 50 rue Gauthier-de-Châtillon, 59046 Lille Cedex. 03 20 30 44 00.</p><p>{av("Numéro SIRET, directeur de la publication.")}</p>
<h2>Hébergement</h2><p>{av("Nom et adresse de l'hébergeur retenu.")}</p><p>{LEGAL_NOTE}</p>"""
DONNEES = f"""<h2>En bref</h2><ul><li>Ce site ne dépose aucun cookie publicitaire.</li><li>La mesure d'audience, si elle est conservée, se fait sans cookie et sans transfert hors UE.</li><li>Les formulaires ne collectent que les données nécessaires à la demande.</li></ul>
<h2>Vos droits</h2><p>{av("Coordonnées du délégué à la protection des données et procédure d'exercice des droits.")}</p><p>{LEGAL_NOTE}</p>"""
ACCESS = f"""<h2>État de conformité</h2><p>{av("Résultat de l'audit RGAA à réaliser après la refonte.")}</p>
<h2>Signaler un problème</h2><p>Si un contenu vous est inaccessible, écrivez à <a href="mailto:contact@esj-lille.fr">contact@esj-lille.fr</a>.</p>"""


PAGES2 = [
    ("formations.html", "Formations | ESJ Lille", "Toutes les formations de l'ESJ Lille, du post-bac à la formation continue.", "formations", FORMATIONS),
    ("academie.html", "Académie ESJ Lille | ESJ Lille", "Licence de l'Université de Lille et préparation aux concours des écoles de journalisme.", "formations", ACADEMIE),
    ("licences-pro.html", "Licences professionnelles de journalisme | ESJ Lille", "Journalisme de sport et journalisme de proximité, en un an, alternance possible.", "formations", LICENCES),
    ("prepas.html", "Prépas et concours | ESJ Lille", "Prépa égalité des chances, prépa hybride, téléprépa et coachings.", "formations", PREPAS),
    ("formations-a-distance.html", "Formations à distance | ESJ Lille", "Licence et masters de journalisme et de management des médias à distance.", "formations", DISTANCE),
    ("formation-continue.html", "Formation continue | ESJ Lille", "Formations courtes et VAE pour les professionnels, certifiées Qualiopi.", "fc", FC),
    ("stages-jeunes.html", "Stages jeunes 11-20 ans | ESJ Lille", "Stages de journalisme pendant les vacances scolaires.", "formations", STAGES),
    ("ecole.html", "L'école | ESJ Lille", "Histoire, valeurs, organisation et locaux de l'ESJ Lille.", "ecole", ECOLE),
    ("equipe.html", "Équipe et contacts | ESJ Lille", "Qui contacter à l'ESJ Lille.", "ecole", EQUIPE),
    ("vie-etudiante.html", "Vie étudiante | ESJ Lille", "Médias étudiants, associations, logement et aides.", "ecole", VIE),
    ("international.html", "International | ESJ Lille", "Étudiants internationaux, mobilité, coopération et Erasmus+.", "", INTERNATIONAL),
    ("entreprises.html", "Entreprises et médias | ESJ Lille", "Recruter, accueillir un alternant, verser la taxe d'apprentissage.", "", ENTREPRISES),
    ("agenda.html", "Agenda | ESJ Lille", "Portes ouvertes, conférences, salons et concours.", "agenda", AGENDA),
    ("evenement.html", "Journée portes ouvertes du 28 novembre | ESJ Lille", "Journée portes ouvertes de l'ESJ Lille.", "agenda", EVENEMENT),
    ("contact.html", "Contact et accès | ESJ Lille", "Adresse, téléphone et contacts par formation.", "", CONTACT),
    ("soutenir.html", "Soutenir l'école | ESJ Lille", "Faire un don ou verser la taxe d'apprentissage à l'ESJ Lille.", "", SOUTENIR),
    legal("Mentions légales", "mentions-legales.html", MENTIONS),
    legal("Données personnelles", "donnees-personnelles.html", DONNEES),
    legal("Accessibilité", "accessibilite.html", ACCESS),
]
