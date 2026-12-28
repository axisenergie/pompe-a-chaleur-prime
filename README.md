# pompe-a-chaleur-prime.fr

Site de demande de devis pompe à chaleur (prime CEE 2027).

- `public/` : le site tel qu'il est publié par Cloudflare (seul dossier en ligne).
- `regions.py`, `deps.py` : textes des pages régionales et départementales.
- `build.py`, `build_deps.py`, `finalize.py` : génèrent les pages dans `public/`.
- `build_guides.py` : guides pratiques (ex. bruit d'une pompe à chaleur), lien « Guide pratique » sur toutes les pages et sitemap. À lancer après `finalize.py`.

Chaque envoi sur la branche `main` est publié automatiquement par Cloudflare.
