# Catalogue partagé

- [`domains.json`](domains.json) est la liste de publication : elle décrit chaque domaine publié, son `title_fr`, sa version, son manifeste et son nombre d’hologrammes. Les domaines absents de cette liste ne sont pas empaquetés.
- [`packs-index.json`](packs-index.json) est généré par `tooling/build_packs.py` pour **tous** les domaines publiés. Chaque entrée donne le titre, le ZIP versionné, l’URL stable `<slug>-latest.zip`, la taille et le SHA-256. Le workflow de Release exige que cet index soit identique à celui généré avant de téléverser les assets.
- Régénérer l’index après toute modification de domaine publié avec `python3 tooling/build_packs.py --output dist/packs`, puis copier `dist/packs/packs-index.json` vers `catalog/packs-index.json` dans la même modification.
- Les ZIP ne sont pas ajoutés au dépôt source : le workflow les construit et les téléverse comme assets de Release. Sur une Release stable, il publie aussi un alias ZIP permanent par slug, utilisé par l’adresse `releases/latest/download` inscrite dans l’index.
