import os; os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), "public")); import sys; sys.path.insert(0, os.path.dirname(os.getcwd()))
# URLs propres (sans .html), comme les sert Netlify : liens, canonical, og:url, JSON-LD et sitemap cohérents
import re, glob
for f in glob.glob("*.html") + ["sitemap.xml"]:
    s = open(f, encoding="utf-8").read()
    s = re.sub(r'(pompe-a-chaleur-[a-z0-9-]+)\.html', r'\1', s)
    s = s.replace('href="index.html"', 'href="/"')
    s = re.sub(r'href="(pompe-a-chaleur-[a-z0-9-]+)"', r'href="/\1"', s)
    open(f, "w", encoding="utf-8").write(s)
print("ok")
