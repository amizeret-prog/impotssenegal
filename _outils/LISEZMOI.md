# Générateur de impotssenegal.com

HTML statique généré par `build.py` (Python 3, aucune dépendance) :

    cd _outils && python3 build.py      # régénère toutes les pages
    python3 images.py                   # régénère icônes et images de partage (Pillow)

- `fiches_a.py`, `fiches_b.py` : contenu des fiches ; `outils_quiz.py` : calculateurs et quiz ; `assets/app.js` : calculs.
- `sources_def.py` : sources et niveaux de vérification. `../sources/registre.md` : chaque chiffre publié et son article.
- `projet45.py` : tout ce qui vient du projet de loi n° 45/2026 (encadrés, fiches réécrites, page « Nouveau CGI »). Il s'applique par-dessus les fiches et reste séparé du droit en vigueur.
- Dans `projet45.py`, `{141}` s'affiche « (projet, article 141) » : la numérotation du projet diffère de celle du Code en vigueur, et ces références ne doivent jamais être liées au CGI publié sur le site.
- Après le vote : reprendre `projet45.py` avec les amendements, puis `ETAPES` et `VEILLE` dans `build.py`, et `MAJ` / `MAJ_ISO` dans `gabarit.py`.
- Règles de rédaction : pas de tiret cadratin, aucune phrase commençant par « Et » ou « Mais », chaque règle reliée à son article.
