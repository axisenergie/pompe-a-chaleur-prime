import os; os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), "public"))
# Guides pratiques (contenu unique) + lien « Guides » sur toutes les pages. Idempotent. À lancer après finalize.py.
import json, re, html, glob

DOM = "https://pompe-a-chaleur-prime.fr/"
e = lambda t: html.escape(t, quote=True)

GUIDES = [{
    "slug": "pompe-a-chaleur-bruit",
    "lien": "Bruit d'une pompe à chaleur : règles, voisinage et emplacement",
    "date": "2026-12-28",
    "title": "Bruit d'une pompe à chaleur : règles, voisinage et bon emplacement",
    "desc": "Pompe à chaleur et voisinage : ce que dit la loi sur le bruit, distance avec le voisin, autorisation de la mairie depuis mars 2026, copropriété et conseils pour bien placer l'unité extérieure.",
    "h1": "Bruit d'une pompe à chaleur : ce que dit la loi et comment bien la placer",
    "lead": "Une pompe à chaleur air/eau bien choisie et bien placée reste discrète. Voici les règles à connaître et les bons réflexes pour éviter tout conflit avec vos voisins.",
    "body": """
<h2>D'où vient le bruit d'une pompe à chaleur ?</h2>
<p>Dans une pompe à chaleur air/eau, l'essentiel du bruit vient de l'unité extérieure : le ventilateur qui brasse l'air et le compresseur. Le module intérieur, installé dans le garage, la buanderie ou la cuisine, est en général beaucoup plus discret. Le niveau sonore varie selon la puissance demandée : la machine travaille davantage par grand froid, et moins à la mi-saison.</p>
<p>Sur la fiche technique et sur l'étiquette énergie d'une pompe à chaleur, le chiffre indiqué en dB(A) est un niveau de <b>puissance acoustique</b> : c'est le bruit émis par l'appareil lui-même. Ce que vous ou votre voisin entendez dépend ensuite de la distance, des murs qui renvoient le son et des obstacles. C'est pourquoi l'emplacement compte autant que le modèle. Pour comparer deux appareils, comparez des chiffres de même nature (puissance acoustique avec puissance acoustique).</p>

<h2>Ce que dit la loi sur le bruit d'une pompe à chaleur</h2>
<p>Pour un particulier, il n'existe pas de limite chiffrée en décibels. Le Code de la santé publique (article R1336-5) prévoit qu'aucun bruit particulier ne doit, <b>par sa durée, sa répétition ou son intensité</b>, porter atteinte à la tranquillité du voisinage ou à la santé de l'homme. Cette règle s'applique de jour comme de nuit. Le trouble peut être constaté sans mesure acoustique, et l'infraction est punie d'une contravention de 3e classe (jusqu'à 450 euros).</p>
<p>En cas de litige, le voisin gêné peut saisir la mairie, qui peut faire constater le trouble et mettre en demeure le propriétaire de l'appareil. Une pompe à chaleur qui ronronne sous la fenêtre d'une chambre voisine peut suffire à créer un trouble : mieux vaut donc l'anticiper dès l'installation.</p>

<h2>Y a-t-il une distance minimale à respecter avec le voisin ?</h2>
<p>Non, aucune distance minimale n'est fixée au niveau national. En revanche, le plan local d'urbanisme (PLU) de votre commune, le règlement d'un lotissement ou celui d'une copropriété peuvent imposer des règles d'implantation. Renseignez-vous auprès de votre mairie avant les travaux. Dans tous les cas, éloigner l'unité extérieure de la limite de propriété reste le meilleur moyen d'éviter un conflit.</p>

<h2>Faut-il une autorisation de la mairie ?</h2>
<p>Les règles ont été assouplies pour les travaux engagés depuis le <b>1er mars 2026</b> (décret n° 2026-117 du 20 février 2026). Selon la fiche officielle Service-Public.fr :</p>
<ul>
<li>si l'unité extérieure <b>n'est pas visible</b> depuis l'espace public, une voie ouverte au public ou un autre immeuble, aucune autorisation d'urbanisme n'est nécessaire ;</li>
<li>si elle est <b>visible</b> et modifie l'aspect extérieur du bâtiment, une <b>déclaration préalable</b> de travaux reste obligatoire ;</li>
<li>dans un <b>secteur protégé</b> (site patrimonial remarquable, abords d'un monument historique, immeuble classé ou inscrit, réserve naturelle), la déclaration préalable est obligatoire même si l'unité n'est pas visible.</li>
</ul>
<p>Le PLU de la commune continue de s'appliquer. En copropriété, l'installation doit en général être autorisée par l'assemblée générale des copropriétaires (vote à la majorité de l'article 25 de la loi du 10 juillet 1965) : consultez votre syndic avant de signer un devis.</p>

<h2>Où placer l'unité extérieure pour limiter le bruit ?</h2>
<ul>
<li><b>Loin de la limite de propriété</b> et de la terrasse ou du jardin de vos voisins.</li>
<li><b>Pas sous les fenêtres des chambres</b>, les vôtres comme celles des voisins.</li>
<li><b>Pas dans une cour fermée ou un recoin</b> : les murs renvoient le son et amplifient la gêne.</li>
<li><b>Sur un support solide</b>, adapté au poids de l'appareil, et désolidarisé du bâtiment pour éviter de transmettre des vibrations dans les murs.</li>
<li><b>Avec un écran ou un capotage acoustique si besoin</b>, à condition de ne pas gêner la circulation de l'air : une unité qui « respire » mal consomme plus et peut devenir plus bruyante.</li>
</ul>
<p>Lors de la visite technique, l'installateur RGE choisit l'emplacement avec vous : distance aux voisins, longueur des liaisons avec le module intérieur, écoulement de l'eau de dégivrage, accès pour l'entretien.</p>

<h2>Bien choisir et bien entretenir sa pompe à chaleur</h2>
<p>Comparez le niveau sonore des modèles proposés sur leur fiche technique. De nombreux modèles disposent d'un mode réduit, souvent appelé « mode nuit », qui limite la vitesse du ventilateur aux heures sensibles. Enfin, un appareil bien entretenu reste plus discret : un ventilateur encrassé ou une fixation desserrée fait vite du bruit. Faites vérifier régulièrement l'installation par un professionnel.</p>
<p>Le test d'éligibilité ci-dessus permet de savoir si vous pouvez bénéficier de la prime CEE pour remplacer votre chaudière fioul ou gaz. Un installateur partenaire certifié RGE de votre secteur vient ensuite étudier votre logement, et l'emplacement de l'unité extérieure, avant tout devis.</p>
""",
    "sources": [("Service-Public.fr : autorisation d'urbanisme pour une pompe à chaleur", "https://www.service-public.gouv.fr/particuliers/vosdroits/F36778"),
                ("Centre d'information sur le bruit (CidB) : fiche pompe à chaleur", "https://www.bruit.fr/images/ressources/fiche_pompe_a_chaleur_cidB.pdf")],
    "faq": [
        ["Quelle distance entre une pompe à chaleur et le voisin ?", "Aucune distance minimale n'est fixée au niveau national. Le plan local d'urbanisme de la commune, ou le règlement d'un lotissement ou d'une copropriété, peut en revanche imposer des règles. Renseignez-vous en mairie et éloignez autant que possible l'unité extérieure de la limite de propriété."],
        ["Faut-il une déclaration préalable pour installer une pompe à chaleur ?", "Depuis le 1er mars 2026, une unité extérieure qui n'est pas visible depuis l'espace public, une voie ouverte au public ou un autre immeuble est dispensée d'autorisation d'urbanisme. Si elle est visible et modifie l'aspect extérieur, ou si le logement est en secteur protégé, une déclaration préalable reste obligatoire."],
        ["Que risque-t-on si sa pompe à chaleur gêne le voisinage ?", "Un bruit qui, par sa durée, sa répétition ou son intensité, porte atteinte à la tranquillité du voisinage est interdit, de jour comme de nuit (article R1336-5 du Code de la santé publique). Il peut être constaté sans mesure et est puni d'une contravention pouvant aller jusqu'à 450 euros."],
        ["Comment réduire le bruit d'une pompe à chaleur déjà installée ?", "Faites contrôler les fixations et supports antivibratiles, nettoyer le ventilateur et vérifier les réglages, dont un éventuel mode nuit. Un écran ou un capotage acoustique peut aider s'il ne gêne pas la circulation de l'air. Si l'unité est mal placée, son déplacement peut être la vraie solution."],
        ["Où trouver le niveau sonore d'une pompe à chaleur ?", "Sur sa fiche technique et sur son étiquette énergie, exprimé en dB(A). Il s'agit du niveau de puissance acoustique de l'appareil : ce que l'on entend dépend ensuite de la distance et de l'environnement."],
    ],
}]

CSS = """<style>
.guide .w{max-width:860px}
.guide h2{margin-top:34px}
.guide p,.guide li{color:var(--ink);font-size:18px;line-height:1.65}
.guide ul{padding-left:22px}
.guide li{margin:6px 0}
.guide .src{font-size:15px;color:var(--mute);border-top:1px solid var(--line);margin-top:34px;padding-top:16px}
.guide .src a{color:var(--gd)}
.gl{margin:22px 0 0;font-size:16px}.gl a{color:var(--gd);font-weight:600}
</style>"""

base = open("index.html", encoding="utf-8").read()

def build(g):
    url = DOM + g["slug"]
    p = base
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Accueil", "item": DOM},
            {"@type": "ListItem", "position": 2, "name": g["h1"], "item": url}]},
        {"@type": "Article", "headline": g["title"], "description": g["desc"], "inLanguage": "fr-FR",
         "datePublished": g["date"], "dateModified": g["date"], "mainEntityOfPage": url, "image": DOM + "img/partage.jpg",
         "author": {"@type": "Organization", "name": "Axis Énergie", "url": DOM},
         "publisher": {"@type": "Organization", "name": "Axis Énergie", "url": DOM}},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in g["faq"]]}]}
    p = re.sub(r'<title>.*?</title>', f'<title>{e(g["title"])}</title>', p, count=1)
    p = re.sub(r'<meta name="claude:search" content=".*?">', '<meta name="claude:search" content="Guide pratique d\'un site de demande de devis pour pompe à chaleur : règles sur le bruit, voisinage, autorisations et emplacement de l\'unité extérieure, avec test d\'éligibilité à la prime CEE. Design sobre bleu marine et vert.">', p, count=1)
    p = re.sub(r'<meta name="description" content=".*?">', f'<meta name="description" content="{e(g["desc"])}">', p, count=1)
    p = p.replace(f'<link rel="canonical" href="{DOM}">', f'<link rel="canonical" href="{url}">')
    p = p.replace('<meta property="og:type" content="website">', '<meta property="og:type" content="article">')
    p = p.replace(f'<meta property="og:url" content="{DOM}">', f'<meta property="og:url" content="{url}">')
    p = re.sub(r'<meta property="og:title" content=".*?">', f'<meta property="og:title" content="{e(g["title"])}">', p, count=1)
    p = re.sub(r'<meta property="og:description" content=".*?">', f'<meta property="og:description" content="{e(g["desc"])}">', p, count=1)
    p = re.sub(r'<script type="application/ld\+json">.*?</script>', lambda m: '<script type="application/ld+json">\n' + json.dumps(ld, ensure_ascii=False) + '\n</script>', p, count=1, flags=re.S)
    p = p.replace('</head>', CSS + '\n</head>', 1)
    p = p.replace('<a class="logo" href="#top"', '<a class="logo" href="/"')
    p = re.sub(r'<h1>.*?</h1>', lambda m: f'<nav class="bc" aria-label="Fil d\'Ariane"><a href="/">Accueil</a> › Guide</nav>\n      <h1>{e(g["h1"])}</h1>', p, count=1)
    if '.bc{' not in p:
        p = p.replace('.lead{font-size:20px;', '.bc{font-size:14px;color:#cfdbe5;margin-bottom:10px}.bc a{color:#7fd3a4}\n.lead{font-size:20px;')
    p = re.sub(r'<p class="lead">.*?</p>', lambda m: f'<p class="lead">{e(g["lead"])} Vous remplacez une chaudière fioul ou gaz ? Testez aussi votre éligibilité à la prime.</p>', p, count=1)
    src = "".join(f'<li><a href="{u}" rel="noopener">{e(t)}</a></li>' for t, u in g["sources"])
    sec = (f'<section class="guide" id="guide">\n  <div class="w">{g["body"]}'
           f'<div class="src"><p style="font-size:15px;color:var(--mute);margin:0">Article mis à jour le 28 décembre 2026. Sources :</p><ul>{src}</ul></div>\n  </div>\n</section>\n\n')
    p = p.replace('<section class="brands" id="marques">', sec + '<section class="brands" id="marques">', 1)
    p = p.replace('<h2>Questions fréquentes sur la prime pompe à chaleur</h2>', '<h2>Questions fréquentes sur le bruit des pompes à chaleur</h2>')
    p = p.replace('<script>\n{\nconst $=', '<script>window.FAQ=' + json.dumps(g["faq"], ensure_ascii=False) + ';</script>\n<script>\n{\nconst $=', 1)
    open(g["slug"] + ".html", "w", encoding="utf-8").write(p)

for g in GUIDES:
    build(g)

# Lien « Guides pratiques » sous la liste des régions, sur toutes les pages (maillage interne)
for f in glob.glob("*.html"):
    s = open(f, encoding="utf-8").read()
    s = re.sub(r'\n?<p class="gl">.*?</p>', '', s)
    links = " · ".join(f'<a href="/{g["slug"]}">{e(g["lien"])}</a>' for g in GUIDES if g["slug"] + ".html" != f)
    if links:
        s = re.sub(r'(<div class="rg" id="regList">.*?</div>)', lambda m: m.group(1) + f'\n<p class="gl">Guide pratique : {links}</p>', s, count=1, flags=re.S)
        if '.gl{' not in s:
            s = s.replace('</head>', '<style>.gl{margin:22px 0 0;font-size:16px}.gl a{color:var(--gd);font-weight:600}</style>\n</head>', 1)
    open(f, "w", encoding="utf-8").write(s)

# Hébergeur : Cloudflare (Netlify n'est plus utilisé)
for f in glob.glob("*.html"):
    s = open(f, encoding="utf-8").read()
    s2 = s.replace("Hébergeur : Netlify, Inc., San Francisco, Californie, États-Unis (netlify.com).",
                   "Hébergeur : Cloudflare, Inc., 101 Townsend Street, San Francisco, CA 94107, États-Unis (cloudflare.com).")
    s2 = s2.replace("Le site est hébergé par Netlify et", "Le site est hébergé par Cloudflare et")
    if s2 != s: open(f, "w", encoding="utf-8").write(s2)

# Plan du site
sm = open("sitemap.xml", encoding="utf-8").read()
for g in GUIDES:
    loc = f"<loc>{DOM}{g['slug']}</loc>"
    if loc not in sm:
        sm = sm.replace("</urlset>", f"  <url>{loc}<lastmod>{g['date']}</lastmod></url>\n</urlset>")
open("sitemap.xml", "w", encoding="utf-8").write(sm)
print("ok", len(GUIDES), "guide(s)")
