import os; os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), "public")); import sys; sys.path.insert(0, os.path.dirname(os.getcwd()))
import json, re, html
from regions import R

DOM = "https://pompe-a-chaleur-prime.fr/"
src = open("index.html", encoding="utf-8").read()

def page_url(r): return f"pompe-a-chaleur-{r['s']}.html"

def links(exclude=None):
    return "".join(f'<a href="{page_url(r)}">Pompe à chaleur {html.escape(r["en"])}</a>' for r in R if r is not exclude)

# --- 1. Accueil : liens régionaux en HTML statique (maillage interne) ---
s = src
s = re.sub(r'<div class="rg" id="regList">.*?</div>', f'<div class="rg" id="regList">{links()}</div>', s, flags=re.S)
s = re.sub(r'const reg=\[.*?\];\n\$\("regList"\)\.innerHTML=.*?;\n', '', s, flags=re.S)
s = s.replace('.rg span{padding:10px 16px;border-radius:6px;', '.rg a{color:var(--ink);text-decoration:none;font-size:15.5px}.rg a:hover{border-color:var(--g)}\n.rg span,.rg a{padding:10px 16px;border-radius:6px;')
s = s.replace('const faq=[', 'const faq=window.FAQ||[')
if 'og:image' not in s:
    s = s.replace('<meta name="theme-color"', f'<meta property="og:image" content="{DOM}img/partage.jpg">\n<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n<meta name="twitter:card" content="summary_large_image">\n<meta name="theme-color"')
open("index.html", "w", encoding="utf-8").write(s)
base = s

# --- 2. Pages régionales ---
for r in R:
    p = base
    url = DOM + page_url(r)
    title = f"Pompe à chaleur {r['en']} : prime CEE 2027 et installateurs RGE"
    desc = f"Remplacez votre chaudière fioul ou gaz par une pompe à chaleur {r['en']} avec la prime CEE 2027. Installateurs RGE dans les {len(r['d'])} départements. Test d'éligibilité gratuit."
    deps = ", ".join(f"{n} ({c})" for c, n in r["d"])
    faq = [
        [f"Une pompe à chaleur est-elle efficace en hiver {r['en']} ?", r["hiver"]],
        [f"Dans quels départements intervenez-vous {r['en']} ?", f"Nos installateurs partenaires certifiés RGE interviennent dans tous les départements de la région : {deps}."],
        [f"Comment obtenir la prime pompe à chaleur {r['en']} ?", "Faites le test d'éligibilité en ligne. Un conseiller vous rappelle, puis un installateur RGE de votre secteur réalise la visite technique et vous remet un devis sur lequel figure la prime. La demande de prime est faite avant la signature du devis."],
        ["Combien coûte une pompe à chaleur avec la prime 2027 ?", "Le reste à charge dépend de vos revenus, de votre logement et du montant de prime proposé par le financeur. Pour les ménages éligibles qui remplacent une chaudière fioul ou gaz, il peut être très faible, voire nul. Le montant exact figure sur le devis."],
        ["Qui réalise l'installation ?", "Un installateur partenaire certifié RGE, condition obligatoire pour la prime. Il réalise la visite technique, le devis, la pose et la mise en service."],
    ]
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Accueil", "item": DOM},
            {"@type": "ListItem", "position": 2, "name": f"Pompe à chaleur {r['en']}", "item": url}]},
        {"@type": "Service", "serviceType": "Installation de pompe à chaleur air/eau avec prime CEE",
         "areaServed": {"@type": "AdministrativeArea", "name": r["n"]},
         "provider": {"@type": "Organization", "name": "Axis Énergie", "url": DOM}},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}]}
    p = re.sub(r'<title>.*?</title>', f'<title>{html.escape(title)}</title>', p)
    p = re.sub(r'<meta name="claude:search" content=".*?">', f'<meta name="claude:search" content="Page régionale d\'un site de demande de devis pour pompe à chaleur, consacrée à la région {html.escape(r["n"])}. Le visiteur fait un test d\'éligibilité à la prime CEE et lit les informations sur le climat, les logements et les départements couverts. Design sobre bleu marine et vert avec photo d\'éoliennes.">', p)
    p = re.sub(r'<meta name="description" content=".*?">', f'<meta name="description" content="{html.escape(desc)}">', p)
    p = p.replace(f'<link rel="canonical" href="{DOM}">', f'<link rel="canonical" href="{url}">')
    p = p.replace(f'<meta property="og:url" content="{DOM}">', f'<meta property="og:url" content="{url}">')
    p = re.sub(r'<meta property="og:title" content=".*?">', f'<meta property="og:title" content="{html.escape(title)}">', p)
    p = re.sub(r'<meta property="og:description" content=".*?">', f'<meta property="og:description" content="{html.escape(desc)}">', p)
    p = re.sub(r'<script type="application/ld\+json">.*?</script>', '<script type="application/ld+json">\n' + json.dumps(ld, ensure_ascii=False) + '\n</script>', p, flags=re.S)
    p = p.replace('<a class="logo" href="#top"', '<a class="logo" href="index.html"')
    p = re.sub(r'<h1>.*?</h1>', f'<nav class="bc" aria-label="Fil d\'Ariane"><a href="index.html">Accueil</a> › Pompe à chaleur {html.escape(r["en"])}</nav>\n      <h1>Pompe à chaleur {html.escape(r["en"])} : remplacez votre chaudière fioul ou gaz avec la prime 2027</h1>', p, count=1)
    p = p.replace('.lead{font-size:20px;', '.bc{font-size:14px;color:#cfdbe5;margin-bottom:10px}.bc a{color:#7fd3a4}\n.lead{font-size:20px;')
    # section régionale unique, juste après le bandeau d'engagements
    sec = f'''<style>
.reg2 .w{{display:grid;grid-template-columns:minmax(0,1.2fr) minmax(0,.8fr);gap:40px}}
.reg2 h3{{margin-top:22px}}
.reg2 p{{color:var(--mute)}}
.dep{{background:var(--soft);border-radius:10px;padding:22px}}
.dep ul{{list-style:none;margin:10px 0 0;padding:0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:6px 14px;font-size:15.5px}}
.dep li b{{color:var(--gd);margin-right:6px}}
@media(max-width:860px){{.reg2 .w{{grid-template-columns:minmax(0,1fr)}}}}
</style>
<section class="reg2" id="region">
  <div class="w">
    <div>
      <h2>Remplacer sa chaudière par une pompe à chaleur {html.escape(r["en"])}</h2>
      <p>{html.escape(r["intro"])}</p>
      <h3>Climat : une pompe à chaleur adaptée à votre secteur</h3>
      <p>{html.escape(r["climat"])}</p>
      <h3>Votre logement étudié lors de la visite technique</h3>
      <p>{html.escape(r["logement"])}</p>
      <p>Nous intervenons notamment à {html.escape(r["villes"])} et dans les communes alentour.</p>
    </div>
    <div class="dep">
      <h3 style="margin:0">Départements couverts</h3>
      <ul>{"".join(f"<li><b>{c}</b>{html.escape(n)}</li>" for c, n in r["d"])}</ul>
      <p style="margin:16px 0 0"><a class="btn" href="#test">Tester mon éligibilité</a></p>
    </div>
  </div>
</section>

<section class="brands" id="marques">'''
    p = p.replace('<section class="brands" id="marques">', sec, 1)
    # autres régions
    p = p.replace('<h2>Installation de pompe à chaleur partout en France</h2>', '<h2>Nos autres régions d\'intervention</h2>')
    p = re.sub(r'<div class="rg" id="regList">.*?</div>', f'<div class="rg" id="regList">{links(r)}</div>', p, flags=re.S)
    p = p.replace('<h2>Questions fréquentes sur la prime pompe à chaleur</h2>', f'<h2>Questions fréquentes : pompe à chaleur {html.escape(r["en"])}</h2>')
    p = p.replace('<script>\n{\nconst $=', '<script>window.FAQ=' + json.dumps(faq, ensure_ascii=False) + ';</script>\n<script>\n{\nconst $=', 1)
    open(page_url(r), "w", encoding="utf-8").write(p)
    print("ok", page_url(r))
