# Préparation des assets Atlas pour Lectura

**État :** Release stable [v0.7.5](https://github.com/initDV/atlas/releases/tag/v0.7.5); sept domaines et 500 hologrammes publiés. Le domaine 008, 50 hologrammes, est préparé et validé sur la branche de travail, avec catalogues et assets locaux; il n’est pas encore publié dans une Release. Les catalogues contiennent le champ optionnel `weight: 1` (`schema_version: 1`). L’application Lectura n’a pas été modifiée.

## Domaines publiés

| Domaine | Hologrammes | Version pack |
|---|---:|---:|
| 001 — Processeur | 100 | 0.7.2 |
| 002 — Matériel électronique | 100 | 0.1.0 |
| 003 — Informatique | 100 | 0.2.0 |
| 004 — Réseaux et télécommunications | 50 | 0.2.0 |
| 005 — Cybersécurité et protection des systèmes | 50 | 0.1.0 |
| 006 — Santé et corps humain | 50 | 0.1.0 |
| 007 — Histoire et civilisations | 50 | 0.1.0 |
| **008 — Géographie et cartographie (branche, non publié)** | **50** | **0.1.0** |
| **Total publié** | **500** | |
| **Total prêt sur la branche** | **550** | |

Pour chaque domaine sont publiés un pack ZIP de SVG+JSON+manifeste, un catalogue JSON sans SVG, une icône, une archive de miniatures PNG transparentes de 240×150 et des empreintes SHA-256/taille inscrites dans l’index global. Les URL d’assets stables sont les `releases/latest/download` indiquées par `catalog/packs-index.json`.

## Assets canoniques

- Index global : `https://github.com/initDV/atlas/releases/latest/download/packs-index.json`.
- Release stable : [v0.7.5](https://github.com/initDV/atlas/releases/tag/v0.7.5).
- Catalogue des domaines : `catalog/domains.json`.
- Catalogues de chaque domaine : `catalog/<slug>-catalog.json`.

Les dossiers `dist/` sont ignorés par Git; les ZIP et miniatures sont attachés aux releases GitHub. En cas de génération locale antérieure aux contrôles finaux du workflow, utiliser exclusivement les assets vérifiés de la Release stable.

## Vérifications

- Validateur Atlas, sur la branche : 550 hologrammes, huit domaines.
- Contrôles du domaine 008 : recherches documentées avant dessin pour les cinq lots; 50 SVG audités à 390 px; contraste/profondeur et flashs conformes; 35 tests unitaires réussis.
- Génération locale des miniatures par Chromium; PNG optimisés avec transparence; archives et index assemblés par les outils Atlas. Le workflow de publication après fusion doit générer les assets canoniques sur `main`.
- Le workflow de publication vérifie les contenus des ZIP, les tailles et SHA-256 de tous les assets, les alias `latest`, et l’égalité de l’index public avec `main`.

## Prochaine étape d’intégration

Le transfert vers l’application Lectura peut utiliser les URL et hashes publiés dans l’index `latest`. Les tests d’import Lectura doivent parcourir tous les domaines de l’index, pas seulement le processeur. Atlas n’a pas modifié cette application.
