# État de réalisation — Domaine 1 : processeur

Mis à jour : 2026-12-11

## Autorisation et périmètre

L'utilisateur autorise l'achèvement autonome de **100 hologrammes au total** pour le domaine 1, en lots de 10 à 15, sans validation intermédiaire. Aucun sujet du domaine 2 ne doit être commencé. Lectura reste inchangé.

## État exact

- **Pilote corrigé : 16/16 terminés, testés, fusionnés et publiés.** Les perspectives ont été supprimées; toutes les vues sont isométriques. [PR #8](https://github.com/initDV/atlas/pull/8), fusionnée le 2026-12-11. Les tests et le contrôle Chromium de CI ont réussi. Le premier essai Pages a échoué, le rerun a réussi, puis la galerie a été vérifiée en ligne : https://initdv.github.io/atlas/. Run CI : [48841910465](https://github.com/initDV/atlas/actions/runs/48841910465), publication Pages : [48842310390](https://github.com/initDV/atlas/actions/runs/48842310390).
- **Lot 01 CPU-003 à CPU-012 : 10/10 générés, examinés, testés, fusionnés et publiés.** Recherche dédiée avant dessin dans [`DOMAIN-1-RESEARCH-BATCH-01.md`](DOMAIN-1-RESEARCH-BATCH-01.md). Les 10 PNG d'aperçu statique ont été examinés un par un; 4 sujets ont été corrigés après la première revue : libellés raccourcis pour CPU-008 et CPU-010, retrait de cadres parasites sur CPU-005, mappage des six threads vers trois cœurs clarifié sur CPU-012. [PR #9](https://github.com/initDV/atlas/pull/9) fusionnée le 2026-12-11.
- **Validations du lot 01 :** `python3 tooling/validate_atlas.py` accepte **26 SVG**; `python3 -m unittest discover -s tests -v` réussit avec **10 tests**; CI Chromium réussie au viewport 390×844 ([run 48843464599](https://github.com/initDV/atlas/actions/runs/48843464599)) et Pages publié/vérifié ([run 48843691259](https://github.com/initDV/atlas/actions/runs/48843691259)). La galerie en ligne contient les 26 entrées.
- **Lot 02 CPU-014 à CPU-018, CPU-020 à CPU-024 : 10/10 générés localement.** Recherche dédiée consignée avant dessin dans [`DOMAIN-1-RESEARCH-BATCH-02.md`](DOMAIN-1-RESEARCH-BATCH-02.md). Les 10 PNG Resvg ont été examinés individuellement à 960×600; 0 reprise de contenu requise après revue. Les contraintes de libellés et de zone sûre ont été prises en compte à la génération.
- **Validations locales lot 02 :** `python3 tooling/validate_atlas.py` accepte **36 SVG**; `python3 -m unittest discover -s tests -v` réussit avec **10 tests**; galerie locale générée pour 36 actifs. Chromium CI, PR et Pages restent à faire pour ce lot.
- **Tailles lot 02 :** 3 938 à 8 166 octets, total 55 394 octets. Les 36 SVG cumulés pèsent 350 147 octets (min 3 938, max 20 916); plafond strict de 200 000 octets par fichier respecté.
- **Total de l'objectif : 36/100 actifs produits; 64 actifs restent à produire.** Le pack final, son index complet et la release de test ne sont pas créés.
- **Périmètre du lot 02 :** CPU-019 est sauté car déjà présent dans le pilote; les 10 sujets du lot recherché sont CPU-014 à CPU-018 et CPU-020 à CPU-024.

## Journal des lots

| Lot | Sujets / actifs | Recherche préalable | État des dessins | Validateur / tests | Revue individuelle et navigateur | PR / fusion / Pages |
|---|---|---|---|---|---|---|
| Pilote corrigé | 16 actifs | Recherche du pilote antérieure disponible | 16/16 terminés | Validateur + 10 tests réussis | 16 aperçus statiques examinés; Chromium CI réussi à 390×844 | PR #8 fusionnée; Pages vérifié après rerun |
| 01 | CPU-003 à CPU-012, 10 actifs | Terminée et documentée | 10/10 générés; 4 SVG ayant reçu une reprise après aperçu | Validateur accepte 26 au total; 10 tests passent | 10 aperçus statiques examinés; Chromium CI réussi | PR #9 fusionnée; Pages vérifié |
| 02 | CPU-014 à CPU-018, CPU-020 à CPU-024 | Terminée et documentée avant dessin | 10/10 générés; 0 reprise après revue | Validateur accepte 36 au total; 10 tests passent | 10 aperçus Resvg examinés; Chromium CI à faire | À lancer |
| 03+ | À définir parmi les sujets restants | Pas commencé | 0 | Pas exécuté | Pas exécuté | Pas commencé |

## Reprise

1. Ajouter le lot 02 à une PR dédiée; les 10 dessins sont générés et la revue individuelle statique est faite.
2. Dans la CI de PR, confirmer validateur/tests et Chromium mobile; corriger tout échec avant fusion.
3. Fusionner et vérifier Pages; ensuite rechercher le lot 03 avant d'en dessiner un seul.
4. Continuer par lots de 10 à 15 jusqu'à 100 actifs; assembler pack et index, mesurer la taille réelle, publier la release d'essai et consigner nombres de dessins/refaits, problèmes, tailles et liens.
