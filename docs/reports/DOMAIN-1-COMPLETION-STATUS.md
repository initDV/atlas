# État de réalisation — Domaine 1 : processeur

Mis à jour : 2026-12-11

## Autorisation et périmètre

L'utilisateur autorise l'achèvement autonome de **100 hologrammes au total** pour le domaine 1, en lots de 10 à 15, sans validation intermédiaire. Aucun sujet du domaine 2 ne doit être commencé. Lectura reste inchangé.

## État exact

- **Pilote corrigé : 16/16 terminés, testés, fusionnés et publiés.** Les perspectives ont été supprimées; toutes les vues sont isométriques. [PR #8](https://github.com/initDV/atlas/pull/8), fusionnée le 2026-12-11. Les tests et le contrôle Chromium de CI ont réussi. Le premier essai Pages a échoué, le rerun a réussi, puis la galerie a été vérifiée en ligne : https://initdv.github.io/atlas/. Run CI : [48841910465](https://github.com/initDV/atlas/actions/runs/48841910465), publication Pages : [48842310390](https://github.com/initDV/atlas/actions/runs/48842310390).
- **Lot 01 CPU-003 à CPU-012 : 10/10 générés localement, pas encore fusionnés.** Recherche dédiée avant dessin dans [`DOMAIN-1-RESEARCH-BATCH-01.md`](DOMAIN-1-RESEARCH-BATCH-01.md). Les 10 PNG d'aperçu statique ont été examinés un par un; 4 sujets ont été corrigés après la première revue : libellés raccourcis pour CPU-008 et CPU-010, retrait de cadres parasites sur CPU-005, mappage des six threads vers trois cœurs clarifié sur CPU-012. Les autres dessins n'ont pas demandé de reprise.
- **Validations du lot 01 :** `python3 tooling/validate_atlas.py` accepte **26 SVG**; `python3 -m unittest discover -s tests -v` réussit avec **10 tests**; galerie locale générée pour 26 actifs. Le navigateur local n'a pas les bibliothèques Chromium requises; le contrôle CI Chromium du lot 01 reste à exécuter.
- **Tailles courantes des 10 SVG du lot 01 :** 6 056 à 15 511 octets, total 101 246 octets. Les 26 SVG cumulés pèsent 294 753 octets (min 6 056, max 20 916); plafond strict de 200 000 octets par fichier respecté.
- **Total de l'objectif : 26/100 actifs produits; 74 actifs restent à produire.** Le pack final, son index complet et la release de test ne sont pas créés.
- **Recherche après CPU-012 :** non commencée; aucun dessin ultérieur commencé.

## Journal des lots

| Lot | Sujets / actifs | Recherche préalable | État des dessins | Validateur / tests | Revue individuelle et navigateur | PR / fusion / Pages |
|---|---|---|---|---|---|---|
| Pilote corrigé | 16 actifs | Recherche du pilote antérieure disponible | 16/16 terminés | Validateur + 10 tests réussis | 16 aperçus statiques examinés; Chromium CI réussi à 390×844 | PR #8 fusionnée; Pages vérifié après rerun |
| 01 | CPU-003 à CPU-012, 10 actifs | Terminée et documentée | 10/10 générés; 4 SVG ayant reçu une reprise après aperçu | Validateur accepte 26 au total; 10 tests passent | 10 aperçus statiques examinés; Chromium CI à faire | Pas de PR, fusion ni Pages pour l'instant |
| 02+ | À définir parmi les sujets restants | Pas commencé | 0 | Pas exécuté | Pas exécuté | Pas commencé |

## Reprise

1. Créer la galerie de prévisualisation locale pour les 26 actifs et poursuivre la revue des 10 SVG du lot 01; corriger toute anomalie révélée par Chromium CI.
2. Mettre à jour le validateur/test navigateur pour une collection croissante, lancer tests et CI, puis publier le lot 01 via sa propre PR. Fusionner et vérifier Pages avant le lot suivant.
3. Continuer par lots de 10 à 15 : recherche technique/visuelle dédiée d'abord, génération originale, contrôle automatisé, aperçu de chaque SVG, corrections, PR fusionnée, publication vérifiée.
4. À l'atteinte de 100 actifs : vérifier l'inventaire complet, assembler le pack et son index, mesurer l'archive réelle, publier une release à étiquette de test non définitive et consigner le rapport final (refaits, erreurs, tailles, liens).
