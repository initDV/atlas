# Atlas de Lectura

Projet indépendant de Lectura, destiné à fournir des hologrammes SVG animés, pédagogiques et téléchargeables par domaine.

> **État actuel :** le pilote de 16 visuels a été corrigé en isométrie et publié via la PR #8; Pages et Chromium CI ont réussi. Le lot 01 (CPU-003 à CPU-012) est maintenant généré localement : 10 nouveaux SVG, soit 26 actifs dans la galerie locale; revue individuelle statique, validateur et 10 tests réussis. Le lot 01 attend sa PR et ses contrôles Chromium/Pages. Le travail autorisé porte sur 100 hologrammes au total dans le seul domaine 1, par lots, sans validation intermédiaire. Lectura reste inchangé.

## Objectifs

- Construire progressivement 100 domaines de 100 hologrammes chacun.
- Distribuer chaque domaine sous forme d'un pack autonome, hors ligne et contrôlé par empreinte.
- Prévisualiser les animations et les images fixes dans une galerie publiée avec GitHub Pages.
- Vérifier automatiquement les fichiers et effectuer une revue visuelle individuelle avant livraison.

## Organisation

- `docs/` : état d'avancement, feuille de route et proposition de conception.
- `catalog/` : index des domaines et des packs.
- `domains/` : sources des domaines et leurs hologrammes.
- `tooling/` : scripts de validation, d'assemblage et de génération.
- `gallery/` : page source de la galerie; la version complète est générée automatiquement.
- `.github/workflows/` : vérifications et publication automatisées.

Le format, la liste des 100 sujets après revue finale et les projections comparées du pilote sont approuvés. La revue manuelle des visuels et les contrôles automatiques restent nécessaires avant publication.

## Feuille de route et état

Voir [la feuille de route](docs/ROADMAP.md), [l'état d'avancement](docs/STATUS.md), [la proposition de conception](docs/PHASE-1-PROPOSAL.md), [le rapport de phase 2](docs/reports/PHASE-2.md), [la proposition de sujets processeur](domains/001-processeur/sujets.md) et [le rapport de proposition phase 3](docs/reports/PHASE-3-PROPOSAL.md), [la revue finale des 100 sujets](docs/reports/PHASE-3-REVIEW.md), [le rapport historique du pilote](docs/reports/PHASE-3-PILOT.md), la [recherche préalable de refonte](docs/reports/PHASE-3-REDESIGN-RESEARCH.md) et ses [résultats](docs/reports/PHASE-3-REDESIGN-RESULTS.md).

## Galerie

[Ouvrir la galerie publiée](https://initdv.github.io/atlas/). Elle contient les 16 animations et leurs images fixes.
