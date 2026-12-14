# Préparation des assets Atlas pour Lectura

État : préparation locale terminée; aucun fichier de l’application Lectura n’a été modifié et aucun asset n’a été publié dans une Release stable.

## Contenu préparé

Le catalogue Lectura `catalog/domains.json` contient les cinq domaines sources existants. Le domaine 002 (Matériel électronique, 100 hologrammes), jusque-là hors du catalogue de distribution, a été ajouté à cette préparation avec une icône monochrome.

| Domaine | Hologrammes | Version pack |
|---|---:|---:|
| 001 — Processeur | 100 | 0.7.2 |
| 002 — Matériel électronique | 100 | 0.1.0 |
| 003 — Informatique | 100 | 0.2.0 |
| 004 — Réseaux et télécommunications | 50 | 0.2.0 |
| 005 — Cybersécurité et protection des systèmes | 50 | 0.1.0 |
| **Total** | **400** | |

Pour chacun : archive ZIP SVG+JSON+manifeste, catalogue JSON sans SVG, icône SVG, archive de miniatures PNG transparentes 240×150, empreinte SHA-256 et entrée dans `catalog/packs-index.json`. Les 400 miniatures ont été rendues avec Chromium et optimisées sans perdre leur transparence. Les URLs de l’index sont les chemins stables prévus pour une Release GitHub; elles ne deviennent accessibles qu’après publication des assets.

## Livrables locaux

- `dist/LECTURA-READY-5-DOMAINS.zip` : paquet de transfert avec les cinq packs et tous les assets référencés par l’index.
- `dist/packs/packs-index.json` : index complet généré.
- `catalog/domains.json`, `catalog/*-catalog.json` et `catalog/packs-index.json` : manifestes et index sources destinés au dépôt.
- `dist/thumbnails/` : fichiers PNG rendus par domaine.

Les dossiers `dist/` sont ignorés par Git conformément aux conventions du dépôt; garder la copie ZIP pour le transfert ou la publication. Le ZIP de transfert n’est pas un pack unique de contenu applicatif : il regroupe les packs par domaine, leurs catalogues, icônes et miniatures.

## Vérifications exécutées

- `python tooling/validate_atlas.py` — 400 hologrammes dans cinq domaines.
- `python tooling/build_domain_catalogs.py --check` — cinq catalogues synchronisés.
- `python tooling/audit_visual_quality.py domains/004-reseaux/holograms/*.svg` — contraste et relief vérifiés pour 50 SVG.
- `python tooling/audit_visual_quality.py domains/005-cybersecurite/holograms/*.svg` — contraste et relief vérifiés pour 50 SVG.
- Suite de tests locale — 24 tests réussis (Python avec Pillow 13.0.0 pour le test d’optimisation PNG).
- Vérification d’assemblage avec `tooling/build_domain_assets.py` — cinq domaines, 400 hologrammes; hashes calculés sur les assets construits.

## Étape de publication / intégration (non effectuée)

Avant de faire consommer ces URLs par Lectura, transférer les assets vers la Release stable prévue, vérifier que le SHA-256 de chaque fichier correspond à `catalog/packs-index.json`, puis lancer `tooling/verify_lectura_public_release.py`. Après cela seulement, l’application Lectura pourra récupérer l’index et télécharger les packs. Cette préparation ne modifie ni ne déploie Lectura.
