# Portfolio — Antoine Saint-Amaux

Site statique en une page (`index.html`), déployé automatiquement par Vercel à chaque push sur `main`.

- `src/page.html` : la source à modifier (HTML, CSS, JS, contenus des projets dans `PROJECTS`).
- `src/build.py` : régénère `index.html` en intégrant les polices et les images.
- `src/` n'est pas publié (voir `.vercelignore`).

Après une modification : `python3 src/build.py`, puis commit et push.
