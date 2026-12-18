# Domaine 008 — Géographie et cartographie

**État : 50/50 sujets recherchés, illustrés en SVG, documentés en JSON et validés.** Les cinq lots ont chacun un rapport de recherche préalable enregistré avant la création des dessins.

| Lot | Sujets | Recherche préalable | Paires SVG/JSON | Contrôles | État |
|---|---|---:|---:|---|---|
| 01 | GEO-001–010 | 10/10 | 10/10 | Atlas, revue 390 px, contraste/relief, flashs | Clos |
| 02 | GEO-011–020 | 10/10 | 10/10 | Atlas, revue 390 px, contraste/relief, flashs | Clos |
| 03 | GEO-021–030 | 10/10 | 10/10 | Atlas, revue 390 px, contraste/relief, flashs | Clos |
| 04 | GEO-031–040 | 10/10 | 10/10 | Atlas, revue 390 px, contraste/relief, flashs | Clos |
| 05 | GEO-041–050 | 10/10 | 10/10 | Atlas, revue 390 px, contraste/relief, flashs | Clos |

## Vérifications finales

- `python tooling/validate_atlas.py` — **550 hologrammes valides dans 8 domaines**, sans collision bloquante.
- `python tooling/audit_visual_quality.py` sur GEO-001–050 — **50/50**; contraste à 390 px et relief réussis, trois libellés par scène, taille minimum mesurée 14,62 px.
- `python tooling/check_flashes.py domains/008-geographie/holograms` — **aucune animation au-dessus de 3 flashs/s dans les 50 SVG**.
- `/tmp/atlas-test-venv/bin/python -m unittest discover -s tests -v` — **35 tests réussis**.
- `python tooling/build_domain_catalogs.py --check` — **8 catalogues vérifiés**.
- `python tooling/build_packs.py` — **8 packs** déterministes assemblés; index recalculé avec les hashes des icônes, catalogues et miniatures.
- `tooling/build_domain_assets.py --sync-index` — assets gratuits assemblés pour les 8 domaines; miniatures 240×150 rendues, optimisées avec transparence conservée et archives dans la limite de taille.
- `python tooling/build_split_galleries.py --output /tmp/atlas-site --allow-pending-isometric` — **8 galeries**, dont la nouvelle galerie `008-geographie`.
- `python tooling/build_gallery.py` — galerie hors ligne reconstruite pour **550 hologrammes**.
- `git diff --check` — réussi.

Les planches `dist/review008/batch01-contact.jpg` à `batch05-contact.jpg` ont été rendues à 390 × 244 px et inspectées. Les cartes sont des schémas conceptuels, sans effectifs, frontières litigieuses, températures, flux ou prévisions locales présentés comme des observations.

## Fichiers

- Plan : `domains/008-geographie/sujets.md`.
- Recherches préalables : `docs/reports/DOMAIN-8-RESEARCH-BATCH-01.md` à `DOMAIN-8-RESEARCH-BATCH-05.md`.
- Générateur reproductible : `tooling/generate_domain_008.py --batch 1` à `--batch 5`.
- Manifeste et 50 paires : `domains/008-geographie/manifest.json` et `domains/008-geographie/holograms/`.
- Catalogue, index et icône : `catalog/008-geographie-catalog.json`, `catalog/domains.json`, `catalog/packs-index.json`, `domains/008-geographie/icon.svg`.
