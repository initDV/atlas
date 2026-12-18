# Atlas de Lectura

Projet indépendant de Lectura, destiné à fournir des hologrammes SVG animés, pédagogiques et téléchargeables par domaine.

> **État actuel :** sept domaines et 500 hologrammes sont publiés dans la Release stable [v0.7.5](https://github.com/initDV/atlas/releases/tag/v0.7.5) pour Lectura. Le domaine 008 (Géographie et cartographie) vient d’être ajouté à la branche de travail : 50 hologrammes validés et assets construits localement; ils ne seront publics dans une Release qu’après fusion et publication. L’intégration à l’application Lectura reste à effectuer; Atlas n’a pas modifié cette application. Voir le [rapport d’avancement du domaine 8](docs/reports/DOMAIN-8-PROGRESS.md), le [dossier de transfert Lectura](docs/LECTURA-ASSETS-HANDOFF.md) et le [rapport final du domaine 1](docs/reports/DOMAIN-1-FINAL-REPORT.md).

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

[Ouvrir la galerie publiée](https://initdv.github.io/atlas/). La prochaine publication ajoutera les 50 visuels du domaine Géographie.
