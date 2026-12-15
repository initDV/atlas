# Domaine 007 — Point d’avancement

**État : en cours — lot 01 clos; 10/50 sujets.** Le catalogue de publication et la galerie générale restent inchangés pendant la réalisation des lots.

| Lot | Sujets | Recherche avant dessin | SVG/JSON | Validation et revue | État |
|---|---|---:|---:|---|---|
| 01 | HIS-001–010 | 10/10 | 10/10 | Validateur Atlas, contraste/profondeur à 390 px, contrôle flashs, 35 tests, aperçu vectoriel revu individuellement | Clos |
| 02 | HIS-011–020 | 0/10 | 0/10 | Non commencé | À faire |
| 03 | HIS-021–030 | 0/10 | 0/10 | Non commencé | À faire |
| 04 | HIS-031–040 | 0/10 | 0/10 | Non commencé | À faire |
| 05 | HIS-041–050 | 0/10 | 0/10 | Non commencé | À faire |

## Contrôles du lot 01

- `python tooling/validate_atlas.py --domains domains` — **460 hologrammes valides dans sept domaines**.
- `python tooling/audit_visual_quality.py domains/007-histoire/holograms/his-*.svg` — **10/10** passés; labels 13,81 px minimum dans le viewport de contrôle de 390 px.
- `python tooling/check_flashes.py domains/007-histoire/holograms` — **0 dépassement** du seuil de trois flashs par seconde.
- `/tmp/atlas-test-venv/bin/python -m unittest discover -s tests -v` — **35 tests réussis**.
- `python tooling/build_domain_catalogs.py --check` et `git diff --check` — réussis.
- Les 10 rendus ont été inspectés individuellement à 480 × 300 et audités à 390 px. Contraste, profondeur, axes, zones sûres et descriptions d’animation ont été corrigés avant clôture du lot.

## Fichiers de référence

- Liste provisoire des sujets : `DOMAIN-7-TOPICS.md`.
- Recherche factuelle/visuelle préalable du lot 01 : `DOMAIN-7-RESEARCH-BATCH-01.md`.
- Source reproductible : `tooling/generate_domain_007_batch_01.py` et `tooling/requirements-domain007.txt`.
- Hologrammes créés : `domains/007-histoire/manifest.json` et `domains/007-histoire/holograms/`.

Le rapport de chaque lot suivant devra être écrit avant ses images. Les intitulés provisoires pourront être ajustés uniquement après recherche, avec l’écart documenté. La clôture finale exigera 50/50 sources, dessins, validations et revue visuelle, puis intégration cohérente au catalogue et à la galerie.
