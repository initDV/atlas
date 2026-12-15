# Domaine 007 — Point d’avancement final

**État : 50/50 sujets recherchés, produits, audités et validés.** Le domaine 007 est ajouté au catalogue général; l’index et les assets versionnés sont recalculés lors de la préparation de publication. Le catalogue et la galerie générale gardent les mêmes structures d’intégration.

| Lot | Sujets | Recherche avant dessin | SVG/JSON | Validation et revue | État |
|---|---|---:|---:|---|---|
| 01 | HIS-001–010 | 10/10 | 10/10 | Atlas, contraste/profondeur à 390 px, flashs, 35 tests, catalogues et rendus individuels | Clos |
| 02 | HIS-011–020 | 10/10 | 10/10 | Atlas, audit visuel, flashs; contrôles globaux relancés à la clôture | Clos |
| 03 | HIS-021–030 | 10/10 | 10/10 | HIS-029 recomposé puis tous les contrôles finaux relancés | Clos |
| 04 | HIS-031–040 | 10/10 | 10/10 | Atlas, visuel, contraste/profondeur, flashs, tests et catalogues; planche relue | Clos |
| 05 | HIS-041–050 | 10/10 | 10/10 | Atlas, visuel, contraste/profondeur, flashs, tests et catalogues; planche relue | Clos |

## Vérifications finales du domaine

Contrôles relancés après génération du lot 05 :

- `python tooling/validate_atlas.py --domains domains` — **500 hologrammes contrôlés dans sept domaines**.
- `python tooling/audit_visual_quality.py` sur HIS-041–050 — **10/10**; quatre faces isométriques, quatre étiquettes, minimum 13,81 px à 390 px; contraste et relief réussis.
- `python tooling/check_flashes.py domains/007-histoire/holograms` — **aucun dépassement de trois flashs/s dans les 50 SVG**.
- `/tmp/atlas-test-venv/bin/python -m unittest discover -s tests -v` — **35 tests réussis**.
- `python tooling/build_domain_catalogs.py --check` — **7 catalogues vérifiés** après l’ajout du domaine 007.
- Manifeste du domaine 007 — **50 entrées ordonnées HIS-001–050**, sans doublon.
- `git diff --check` — réussi.
- Planche revue du lot 05 : `dist/review007/batch05-contact.jpg`.

Le lot 03 avait d’abord échoué au contrôle de similarité HIS-020/HIS-029 (0,953; seuil 0,95). La composition de HIS-029 a été diversifiée; toutes les validations ont ensuite réussi.

## Lots précédents

- HIS-001–010 : validés à la clôture du lot 01; 460 hologrammes valides à ce stade, puis recontrôlés dans les lots ultérieurs.
- HIS-011–020 : rapports de recherche préalables et dix paires validées.
- HIS-021–030 : rapports de recherche préalables; audit visuel à 390 px, relief, flashs, tests, catalogues et manifeste relancés.
- HIS-031–040 : rapport de recherche préalable; planche de revue `dist/review007/batch04-contact.jpg`.

## Fichiers de référence

- Plan des 50 sujets : `DOMAIN-7-TOPICS.md`.
- Recherche préalable : `DOMAIN-7-RESEARCH-BATCH-01.md` à `DOMAIN-7-RESEARCH-BATCH-05.md`.
- Générateurs reproductibles : `tooling/generate_domain_007_batch_01.py` à `tooling/generate_domain_007_batch_05.py`.
- Manifest et hologrammes : `domains/007-histoire/manifest.json`, `domains/007-histoire/icon.svg`, `domains/007-histoire/holograms/`.
- Catalogue et index généraux : `catalog/domains.json`, `catalog/007-histoire-catalog.json`, `catalog/packs-index.json`.

Le lot 05 couvre HIS-041–050 selon le plan confirmé : perspective renaissante; échanges biologiques; traite atlantique et résistances; révolution haïtienne; mécanisation textile; Meiji; logistique de la Première Guerre mondiale; ordre d’après-guerre; décolonisations; archéologie et conservation. Les sources et limites d’interprétation sont consignées dans le rapport du lot 05.
