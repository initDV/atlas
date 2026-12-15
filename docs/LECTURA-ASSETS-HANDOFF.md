# Préparation des assets Atlas pour Lectura

État : assets publiés dans la Release stable [v0.7.2](https://github.com/initDV/atlas/releases/tag/v0.7.2); l’application Lectura n’a pas été modifiée. Le workflow de publication a vérifié les URLs `latest`, tailles, empreintes SHA-256, contenus des ZIP et égalité de l’index avec `main`.

## Contenu préparé

Le catalogue Lectura `catalog/domains.json` contient les cinq domaines sources existants. Le domaine 002 (Matériel électronique, 100 hologrammes), jusque-là hors du catalogue de distribution, a été ajouté avec une icône monochrome. La branche courante ajoute aussi le champ optionnel `weight: 1` à chaque entrée de catalogue, sans changer `schema_version: 1`; la Release stable v0.7.2 reste inchangée jusqu’à une publication ultérieure.

| Domaine | Hologrammes | Version pack |
|---|---:|---:|
| 001 — Processeur | 100 | 0.7.2 |
| 002 — Matériel électronique | 100 | 0.1.0 |
| 003 — Informatique | 100 | 0.2.0 |
| 004 — Réseaux et télécommunications | 50 | 0.2.0 |
| 005 — Cybersécurité et protection des systèmes | 50 | 0.1.0 |
| **Total** | **400** | |

Pour chacun : archive ZIP SVG+JSON+manifeste, catalogue JSON sans SVG, icône SVG, archive de miniatures PNG transparentes 240×150, empreinte SHA-256 et entrée dans `catalog/packs-index.json`. Les 400 miniatures ont été rendues avec Chromium et optimisées sans perdre leur transparence. Les URLs stables de l’index sont publiées et accessibles dans la Release v0.7.2.

## Assets canoniques à utiliser

- Index global : `https://github.com/initDV/atlas/releases/latest/download/packs-index.json`.
- Release stable : [v0.7.2](https://github.com/initDV/atlas/releases/tag/v0.7.2).
- Index et catalogue des domaines dans le dépôt : `catalog/packs-index.json` et `catalog/domains.json`.
- Les URLs de packs, icônes, catalogues et miniatures pour chaque domaine figurent dans l’index global.

Les dossiers `dist/` sont ignorés par Git. Un paquet de transfert local antérieur a été produit avec des miniatures rendues hors de l’environnement Chromium épinglé; il ne faut pas l’utiliser comme source de vérité. Utiliser les assets de la Release v0.7.2, dont les tailles et SHA-256 sont vérifiés par le workflow public.

## Vérifications exécutées

- `python tooling/validate_atlas.py` — 400 hologrammes dans cinq domaines.
- `python tooling/build_domain_catalogs.py --check` — cinq catalogues synchronisés.
- `python tooling/audit_visual_quality.py domains/004-reseaux/holograms/*.svg` — contraste et relief vérifiés pour 50 SVG.
- `python tooling/audit_visual_quality.py domains/005-cybersecurite/holograms/*.svg` — contraste et relief vérifiés pour 50 SVG.
- Suite de tests locale — 24 tests réussis (Python avec Pillow 13.0.0 pour le test d’optimisation PNG).
- Vérification d’assemblage avec `tooling/build_domain_assets.py` — cinq domaines, 400 hologrammes; hashes calculés sur les assets construits.

## Prochaine étape : intégration dans Lectura

Les assets sont publiés et le vérificateur public `tooling/verify_lectura_public_release.py` a été exécuté avec succès dans le workflow de Release. L’agent Lectura peut maintenant vérifier `packs-index.json`, télécharger les assets `latest` et procéder à l’import. Les tests Lectura doivent couvrir tous les domaines énumérés par l’index, pas seulement le processeur. L’application Lectura n’a pas été modifiée par cette publication.
