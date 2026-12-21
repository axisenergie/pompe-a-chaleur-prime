import os; os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), "public")); import sys; sys.path.insert(0, os.path.dirname(os.getcwd()))
import json, re, html, datetime
from regions import R
from deps import D

DOM = "https://pompe-a-chaleur-prime.fr/"
TODAY = datetime.date.today().isoformat()
base = open("index.html", encoding="utf-8").read()
e = html.escape

REG = {r["s"]: r for r in R}
def reg_url(r): return f"pompe-a-chaleur-{r['s']}.html"
def dep_url(d): return f"pompe-a-chaleur-{d['s']}-{d['c'].lower()}.html"
DEP_BY_CODE = {d["c"]: d for d in D}

ZONE_TXT = {
 "H1": "la zone climatique H1, la plus froide des trois zones réglementaires françaises. C'est dans cette zone que les besoins de chauffage sont les plus importants : une pompe à chaleur bien dimensionnée y apporte donc les économies les plus visibles sur la facture",
 "H2": "la zone climatique H2, zone intermédiaire entre le nord et le pourtour méditerranéen. Les besoins de chauffage y sont réels mais les hivers moins longs, un contexte favorable au rendement d'une pompe à chaleur air/eau",
 "H3": "la zone climatique H3, la plus douce de France. Les hivers courts et doux y offrent d'excellentes conditions de fonctionnement à une pompe à chaleur air/eau",
}

CSS = """<style>
.reg2 .w{display:grid;grid-template-columns:minmax(0,1.2fr) minmax(0,.8fr);gap:40px}
.reg2 h3{margin-top:22px}
.reg2 p{color:var(--mute)}
.dep{background:var(--soft);border-radius:10px;padding:22px}
.dep ul{list-style:none;margin:10px 0 0;padding:0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:6px 14px;font-size:15.5px}
.dep li b{color:var(--gd);margin-right:6px}
.dep a:not(.btn){color:var(--ink)}
.zone{display:flex;gap:14px;align-items:center;margin:0 0 16px}
.zone b{flex:none;font:700 26px/1 'Public Sans',sans-serif;color:#fff;background:var(--navy);border-radius:8px;padding:12px 14px}
.zone span{font-size:15px;color:var(--mute)}
@media(max-width:860px){.reg2 .w{grid-template-columns:minmax(0,1fr)}}
</style>"""

for d in D:
    r = REG[d["reg"]]
    siblings = [x for x in D if x["reg"] == d["reg"] and x is not d]
    url = DOM + dep_url(d)
    lab = f"{d['dans']} ({d['c']})"
    title = f"Pompe à chaleur {lab} : prime CEE 2027 et installateurs RGE"
    desc = d.get("desc") or f"Remplacez votre chaudière fioul ou gaz par une pompe à chaleur {d['dans']} avec la prime CEE 2027 : {d['villes'].split(', ')[0]}, {d['villes'].split(', ')[1]} et tout le département. Installateurs RGE, test gratuit."
    faq = [
        [f"Une pompe à chaleur est-elle adaptée au climat {d['de']} ?", d["faq_climat"]],
        [f"Dans quelles communes {d['de']} intervenez-vous ?", d.get("communes") or f"Nos installateurs partenaires certifiés RGE interviennent dans tout le département {d['de']} ({d['c']}), notamment à {d['villes']}, ainsi que dans les communes rurales."],
        [f"Quelle est la zone climatique {d['de']} ?", f"Le département {d['de']} est classé en zone climatique {d['zone']}. Cette classification officielle sert notamment au calcul des certificats d'économies d'énergie et au dimensionnement du chauffage. L'installateur tient aussi compte de l'altitude exacte de votre commune."],
        [f"Comment obtenir la prime pompe à chaleur {d['dans']} ?", "Faites le test d'éligibilité en ligne. Un conseiller vous rappelle, puis un installateur RGE de votre secteur réalise la visite technique et vous remet un devis sur lequel figure la prime. La demande de prime est faite avant la signature du devis."],
        ["Combien coûte une pompe à chaleur avec la prime 2027 ?", "Le reste à charge dépend de vos revenus, de votre logement et du montant de prime proposé par le financeur. Pour les ménages éligibles qui remplacent une chaudière fioul ou gaz, il peut être très faible, voire nul. Le montant exact figure sur le devis."],
    ]
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Accueil", "item": DOM},
            {"@type": "ListItem", "position": 2, "name": f"Pompe à chaleur {r['en']}", "item": DOM + reg_url(r)},
            {"@type": "ListItem", "position": 3, "name": f"Pompe à chaleur {lab}", "item": url}]},
        {"@type": "Service", "serviceType": "Installation de pompe à chaleur air/eau avec prime CEE",
         "areaServed": {"@type": "AdministrativeArea", "name": f"{d['n']} ({d['c']})"},
         "provider": {"@type": "Organization", "name": "Axis Énergie", "url": DOM}},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}]}
    p = base
    p = re.sub(r'<title>.*?</title>', f'<title>{e(title)}</title>', p)
    p = re.sub(r'<meta name="claude:search" content=".*?">', f'<meta name="claude:search" content="Page départementale ({e(d["n"])}) d\'un site de demande de devis pour pompe à chaleur. Le visiteur fait un test d\'éligibilité à la prime CEE et lit les informations locales sur le climat, les logements et les communes couvertes.">', p)
    p = re.sub(r'<meta name="description" content=".*?">', f'<meta name="description" content="{e(desc)}">', p)
    p = p.replace(f'<link rel="canonical" href="{DOM}">', f'<link rel="canonical" href="{url}">')
    p = p.replace(f'<meta property="og:url" content="{DOM}">', f'<meta property="og:url" content="{url}">')
    p = re.sub(r'<meta property="og:title" content=".*?">', f'<meta property="og:title" content="{e(title)}">', p)
    p = re.sub(r'<meta property="og:description" content=".*?">', f'<meta property="og:description" content="{e(desc)}">', p)
    p = re.sub(r'<script type="application/ld\+json">.*?</script>', '<script type="application/ld+json">\n' + json.dumps(ld, ensure_ascii=False) + '\n</script>', p, flags=re.S)
    p = p.replace('<a class="logo" href="#top"', '<a class="logo" href="index.html"')
    p = re.sub(r'<h1>.*?</h1>', f'<nav class="bc" aria-label="Fil d\'Ariane"><a href="index.html">Accueil</a> › <a href="{reg_url(r)}">{e(r["n"])}</a> › {e(d["n"])} ({d["c"]})</nav>\n      <h1>Pompe à chaleur {e(lab)} : remplacez votre chaudière fioul ou gaz avec la prime 2027</h1>', p, count=1)
    p = p.replace('.lead{font-size:20px;', '.bc{font-size:14px;color:#cfdbe5;margin-bottom:10px}.bc a{color:#7fd3a4}\n.lead{font-size:20px;')
    sib = "".join(f'<li><b>{x["c"]}</b><a href="{dep_url(x)}">{e(x["n"])}</a></li>' for x in siblings)
    sec = f'''{CSS}
<section class="reg2" id="departement">
  <div class="w">
    <div>
      <h2>Remplacer sa chaudière par une pompe à chaleur {e(d["dans"])}</h2>
      <p>{e(d["intro"])}</p>
      <h3>Le climat {e(d["de"])} et votre pompe à chaleur</h3>
      <p>{e(d["climat"])}</p>
      <h3>Votre logement étudié lors de la visite technique</h3>
      <p>{e(d["logement"])}</p>
      <h3>Communes desservies</h3>
      <p>{e(d.get("communes") or f"Nos installateurs partenaires certifiés RGE interviennent dans tout le département, de {d['pref']} aux communes rurales, notamment à {d['villes']}.")}</p>
    </div>
    <div class="dep">
      <div class="zone"><b>{d["zone"]}</b><span>Zone climatique {e(d["de"])}</span></div>
      <p style="margin:0 0 18px;font-size:15.5px">Le département {e(d["de"])} se situe dans {ZONE_TXT[d["zone"]]}.</p>
      <h3 style="margin:0">Autres départements en {e(r["n"])}</h3>
      <ul>{sib}</ul>
      <p style="margin:16px 0 0;font-size:15.5px"><a href="{reg_url(r)}">Pompe à chaleur {e(r["en"])}</a></p>
      <p style="margin:16px 0 0"><a class="btn" href="#test">Tester mon éligibilité</a></p>
    </div>
  </div>
</section>

<section class="brands" id="marques">'''
    p = p.replace('<section class="brands" id="marques">', sec, 1)
    p = p.replace('<h2>Installation de pompe à chaleur partout en France</h2>', '<h2>Nos régions d\'intervention</h2>')
    p = p.replace('<h2>Questions fréquentes sur la prime pompe à chaleur</h2>', f'<h2>Questions fréquentes : pompe à chaleur {e(d["dans"])}</h2>')
    p = p.replace('<script>\n{\nconst $=', '<script>window.FAQ=' + json.dumps(faq, ensure_ascii=False) + ';</script>\n<script>\n{\nconst $=', 1)
    assert 'id="departement"' in p and "window.FAQ=" in p and f'href="{url}"' in p
    open(dep_url(d), "w", encoding="utf-8").write(p)
    print("ok", dep_url(d))

# --- liens depuis les pages régionales vers les départements ---
for r in R:
    f = reg_url(r)
    s = open(f, encoding="utf-8").read()
    for d in D:
        if d["reg"] != r["s"]:
            continue
        s = s.replace(f'<li><b>{d["c"]}</b>{e(d["n"])}</li>', f'<li><b>{d["c"]}</b><a href="{dep_url(d)}">{e(d["n"])}</a></li>')
    if '.dep a{' not in s:
        s = s.replace('.dep li b{color:var(--gd);margin-right:6px}', '.dep li b{color:var(--gd);margin-right:6px}\n.dep a:not(.btn){color:var(--ink)}')
    open(f, "w", encoding="utf-8").write(s)

# --- sitemap ---
urls = [DOM] + [DOM + reg_url(r) for r in R] + [DOM + dep_url(d) for d in D]
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{u}</loc><lastmod>{TODAY}</lastmod></url>\n" for u in urls) + "</urlset>\n"
open("sitemap.xml", "w", encoding="utf-8").write(sm)
print(len(urls), "URLs dans le sitemap")
