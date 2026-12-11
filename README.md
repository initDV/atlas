# Atlas de Lectura

Projet indépendant de Lectura, destiné à fournir des hologrammes SVG animés, pédagogiques et téléchargeables par domaine.

> **État actuel : phase 3, liste de sujets proposée.** La liste processeur attend la validation de Rak avant tout dessin. Les outils de phase 2 sont fusionnés dans `main`. Aucun hologramme de production n'a été créé et aucun code de l'application Lectura n'a été modifié.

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

Le format et la méthode de contrôle ont été validés. La projection isométrique à angle fixe est une proposition, pas encore un style approuvé. La première liste détaillée de 100 sujets pour « Processeur » sera présentée en phase 3, avant le pilote.

## Feuille de route et état

Voir [la feuille de route](docs/ROADMAP.md), [l'état d'avancement](docs/STATUS.md), [la proposition de conception](docs/PHASE-1-PROPOSAL.md), [le rapport de phase 2](docs/reports/PHASE-2.md), [la proposition de sujets processeur](domains/001-processeur/sujets.md) et [le rapport de phase 3](docs/reports/PHASE-3-PROPOSAL.md).

## Galerie

[Ouvrir la galerie publiée](https://initdv.github.io/atlas/). Elle affiche actuellement une page d'attente; aucun hologramme de production n'est encore disponible.
