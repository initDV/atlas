# Rapport final — domaine 1 : processeur

**Date :** 2026-12-12  
**Périmètre :** achever les 100 hologrammes du domaine 1, les 39 reprises approuvées, l’audit et l’harmonisation de cohérence, puis construire le pack autonome, son index et une Release de test. Domaine 2 et toute modification de Lectura restent hors périmètre.

## Résultat exécutif

- **100 hologrammes SVG/JSON publiés dans le manifeste** `domains/001-processeur/manifest.json` (version `0.7.0`), couvrant les identifiants de sujet CPU-001 à CPU-100, avec les variantes déjà documentées dans l’historique du projet.
- **39/39 reprises approuvées terminées et fusionnées** par les PR #31–38. Les 61 autres dessins ont été conservés.
- L’examen de cohérence des 39 reprises a désigné **35 dessins supplémentaires**. Les sept lots de cinq (A–G, CPU-037, 056, 061–063, 065–072, 074–086, 088–096) ont tous été harmonisés et fusionnés via les PR #39–45. CPU-097–100 étaient conformes et n’ont pas été modifiés dans cette passe.
- Les rendus des lots de cohérence ont été examinés à 390 px; palette harmonisée autour du cyan pétrole, avec traits fins et accents ambre/rose. Les objets matériels utilisent des silhouettes reconnaissables plutôt que des cubes génériques. Détails, liste par lot et commits : [audit de cohérence](DOMAIN-1-VISUAL-COHERENCE-REVIEW.md).
- **Pack reproductible et hors ligne généré** : `001-processeur-v0.7.0.zip`, 243 519 octets, 100 SVG, manifeste et 100 fiches JSON. SHA-256 : `bc8f897a764d7a84b0a4f68c0bac88f8b65d1f8359d75f49396ff0b5a2eb546a`.
- Index du pack : [`catalog/packs-index.json`](../../catalog/packs-index.json); inventaire des domaines : [`catalog/domains.json`](../../catalog/domains.json). Le ZIP et l’index seront publiés comme pièces jointes de la Release de test **v0.7.0-rc.1** après création du tag sur cette version du rapport.

## Contrôles de sortie

- `python tooling/validate_atlas.py` : **100 hologrammes contrôlés**, sans erreur.
- `python -m unittest discover -s tests -v` : **13/13 tests réussis** (incluant répétabilité, intégrité et empreinte du pack).
- `python tooling/build_packs.py --output dist/packs` : réussite; le ZIP est lisible (`ZipFile.testzip() = None`), avec exactement **201 entrées** (100 SVG, 100 fiches JSON et le manifeste).
- `python tooling/build_gallery.py --output dist/gallery` : **100** entrées générées.
- `git diff --check` : propre.
- Les validations Chromium mobiles 390×844 des PR de dessin et d’harmonisation ont réussi; les dernières reprises d’harmonisation sont les PR #39–45.

## Journal de livraison

| Étape | Résultat |
|---|---|
| Reprises approuvées | 39 scènes, PR #31–38, fusionnées |
| Audit de cohérence | 35 scènes à harmoniser identifiées sur les 39 reprises |
| Harmonisation A–G | 35/35, lots de cinq, PR #39–45 fusionnées |
| Validation du corpus | 100/100 SVG acceptés |
| Tests outillage | 13/13 réussis |
| Pack et index | Pack v0.7.0 reproductible; SHA-256 ci-dessus; index commité |
| Release de test | [v0.7.0-rc.1](https://github.com/initDV/atlas/releases/tag/v0.7.0-rc.1), ZIP et index attachés et retéléchargés identiques (workflow [run #48975146060](https://github.com/initDV/atlas/actions/runs/48975146060)) |
| Domaine 2 / Lectura | Non touchés |

## Limites et suites

Cette Release est une **préversion de test**, pas une validation de l’intégration à Lectura. Le test vérifie la construction, la cohérence de l’index, le contenu hors ligne, l’empreinte et les contrôles actuels; aucune intégration cliente n’a été effectuée. Le manifeste contient 100 enregistrements actifs; les notes de réalisation historiques détaillent les trois sujets qui ont eu des variantes d’illustration dans les premières étapes.

Les sources restent dans le dépôt; les artefacts de construction temporaires demeurent ignorés sous `dist/`. Les téléchargements versionnés sont distribués par la Release et ne sont pas ajoutés comme binaires au dépôt Git.
