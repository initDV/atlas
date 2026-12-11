# État de réalisation — Domaine 1 : processeur

Mis à jour : 2026-12-11

## Autorisation et périmètre

L'utilisateur autorise l'achèvement autonome de **100 hologrammes au total** pour le domaine 1, en lots de 10 à 15, sans validation intermédiaire. Aucun sujet du domaine 2 ne doit être commencé. Lectura reste inchangé.

## État exact

- **Pilote corrigé : 16/16 terminés, testés, fusionnés et publiés.** Les perspectives ont été supprimées; toutes les vues sont isométriques. [PR #8](https://github.com/initDV/atlas/pull/8), fusionnée le 2026-12-11. Les tests et le contrôle Chromium de CI ont réussi. Le premier essai Pages a échoué, le rerun a réussi, puis la galerie a été vérifiée en ligne : https://initdv.github.io/atlas/. Run CI : [48841910465](https://github.com/initDV/atlas/actions/runs/48841910465), publication Pages : [48842310390](https://github.com/initDV/atlas/actions/runs/48842310390).
- **Lot 01 CPU-003 à CPU-012 : 10/10 générés, examinés, testés, fusionnés et publiés.** Recherche dédiée avant dessin dans [`DOMAIN-1-RESEARCH-BATCH-01.md`](DOMAIN-1-RESEARCH-BATCH-01.md). Les 10 PNG d'aperçu statique ont été examinés un par un; 4 sujets ont été corrigés après la première revue : libellés raccourcis pour CPU-008 et CPU-010, retrait de cadres parasites sur CPU-005, mappage des six threads vers trois cœurs clarifié sur CPU-012. [PR #9](https://github.com/initDV/atlas/pull/9) fusionnée le 2026-12-11.
- **Validations du lot 01 :** `python3 tooling/validate_atlas.py` accepte **26 SVG**; `python3 -m unittest discover -s tests -v` réussit avec **10 tests**; CI Chromium réussie au viewport 390×844 ([run 48843464599](https://github.com/initDV/atlas/actions/runs/48843464599)) et Pages publié/vérifié ([run 48843691259](https://github.com/initDV/atlas/actions/runs/48843691259)). La galerie en ligne contient les 26 entrées.
- **Lot 02 CPU-014 à CPU-018, CPU-020 à CPU-024 : 10/10 générés, examinés, testés, fusionnés et publiés.** Recherche dédiée avant dessin dans [`DOMAIN-1-RESEARCH-BATCH-02.md`](DOMAIN-1-RESEARCH-BATCH-02.md). Les 10 PNG Resvg finaux ont été examinés individuellement à 960×600; aucune reprise de contenu n'a été nécessaire après revue.
- **Validations du lot 02 :** validateur accepte **36 SVG**; suite locale de **10 tests** réussie; Chromium mobile CI réussi ([PR run 48844834477](https://github.com/initDV/atlas/actions/runs/48844834477), [main run 48845047786](https://github.com/initDV/atlas/actions/runs/48845047786)). [PR #10](https://github.com/initDV/atlas/pull/10) fusionnée le 2026-12-11; Pages déployé ([run 48845047678](https://github.com/initDV/atlas/actions/runs/48845047678)). La galerie vérifiée avec cache busting affiche CPU-014 à CPU-024, en omettant CPU-019 déjà présent.
- **Lot 03 CPU-026 à CPU-038 (hors CPU-029, CPU-032 et CPU-035 déjà pilotes) : 10/10 générés localement.** Recherche dédiée avant dessin dans [`DOMAIN-1-RESEARCH-BATCH-03.md`](DOMAIN-1-RESEARCH-BATCH-03.md). Les 10 aperçus Resvg finaux ont été examinés individuellement à 960×600; aucune reprise de contenu n'a été requise après revue.
- **Validations locales lot 03 :** validateur accepte **46 SVG**; galerie locale générée pour 46 actifs; 10 tests réussis. Chromium CI, PR et Pages restent à faire.
- **Tailles lot 02 :** 3 938 à 8 166 octets, total 55 394 octets. **Tailles lot 03 :** 5 476 à 8 081 octets, total 65 887 octets. Les 46 SVG cumulés pèsent 416 036 octets (min 3 940, max 20 916); plafond strict de 200 000 octets par fichier respecté.
- **Total de l'objectif : 46/100 actifs produits; 54 actifs restent à produire.** Le pack final, son index complet et la release de test ne sont pas créés.
- **Périmètre du lot 02 :** CPU-019 est sauté car déjà présent dans le pilote; les 10 sujets du lot recherché sont CPU-014 à CPU-018 et CPU-020 à CPU-024.

## Journal des lots

| Lot | Sujets / actifs | Recherche préalable | État des dessins | Validateur / tests | Revue individuelle et navigateur | PR / fusion / Pages |
|---|---|---|---|---|---|---|
| Pilote corrigé | 16 actifs | Recherche du pilote antérieure disponible | 16/16 terminés | Validateur + 10 tests réussis | 16 aperçus statiques examinés; Chromium CI réussi à 390×844 | PR #8 fusionnée; Pages vérifié après rerun |
| 01 | CPU-003 à CPU-012, 10 actifs | Terminée et documentée | 10/10 générés; 4 SVG ayant reçu une reprise après aperçu | Validateur accepte 26 au total; 10 tests passent | 10 aperçus statiques examinés; Chromium CI réussi | PR #9 fusionnée; Pages vérifié |
| 02 | CPU-014 à CPU-018, CPU-020 à CPU-024 | Terminée et documentée avant dessin | 10/10 générés; 0 reprise après revue | Validateur accepte 36 au total; 10 tests passent | 10 aperçus Resvg examinés; Chromium CI réussi | PR #10 fusionnée; Pages vérifié |
| 03 | CPU-026–028, 030–031, 033–034, 036–038 | Terminée et documentée avant dessin | 10/10 générés; 0 reprise après revue | Validateur accepte 46 au total; 10 tests passent | 10 aperçus Resvg examinés; Chromium CI à faire | À lancer |
| 04+ | À définir parmi les sujets restants | Pas commencé | 0 | Pas exécuté | Pas exécuté | Pas commencé |

## Reprise

1. Publier le lot 03 via une PR dédiée; les 10 dessins sont générés, validés localement et examinés un par un.
2. Confirmer la CI Chromium mobile; corriger tout échec avant fusion.
3. Fusionner et vérifier Pages avant de commencer la recherche du lot 04.
4. Continuer jusqu'à 100 actifs; assembler pack et index, mesurer la taille réelle, publier la release d'essai et consigner nombres de dessins/refaits, problèmes, tailles et liens.
