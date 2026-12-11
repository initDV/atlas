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
- **Lot 03 CPU-026 à CPU-038 (hors CPU-029, CPU-032 et CPU-035 déjà pilotes) : 10/10 générés, examinés, fusionnés et publiés.** Recherche dédiée avant dessin dans [`DOMAIN-1-RESEARCH-BATCH-03.md`](DOMAIN-1-RESEARCH-BATCH-03.md). PR #12; Chromium mobile CI, CI `main` et Pages réussis.
- **Lot 04 CPU-040, CPU-041 et CPU-043 à CPU-050 (CPU-042 déjà pilote) : 10/10 générés, examinés, fusionnés et publiés.** Recherche dédiée consignée avant dessin dans [`DOMAIN-1-RESEARCH-BATCH-04.md`](DOMAIN-1-RESEARCH-BATCH-04.md). [PR #13](https://github.com/initDV/atlas/pull/13) fusionnée le 2026-12-11; Chromium CI, CI `main` et Pages réussis ([run 48847364565](https://github.com/initDV/atlas/actions/runs/48847364565), [run 48847364594](https://github.com/initDV/atlas/actions/runs/48847364594)). Dix rendus Resvg revus individuellement à 960×600.
- **Validations locales lot 04 :** validateur accepte **56 SVG**; galerie locale générée pour 56 actifs; 10 tests réussis; `git diff --check` propre. Galerie publiée vérifiée à https://initdv.github.io/atlas/?v=56.
- **Tailles lot 02 :** 3 938 à 8 166 octets, total 55 394 octets. **Tailles lot 03 :** 5 476 à 8 081 octets, total 65 887 octets. Le lot 04 et le cumul des 56 SVG sont suivis par le manifeste et les fichiers générés; plafond strict de 200 000 octets par fichier respecté.
- **Total de l'objectif : 66/100 actifs publiés; 34 restent à produire.** Le pack final, son index complet et la release de test ne sont pas créés.
- **Périmètre du lot 02 :** CPU-019 est sauté car déjà présent dans le pilote; les 10 sujets du lot recherché sont CPU-014 à CPU-018 et CPU-020 à CPU-024.

## Journal des lots

| Lot | Sujets / actifs | Recherche préalable | État des dessins | Validateur / tests | Revue individuelle et navigateur | PR / fusion / Pages |
|---|---|---|---|---|---|---|
| Pilote corrigé | 16 actifs | Recherche du pilote antérieure disponible | 16/16 terminés | Validateur + 10 tests réussis | 16 aperçus statiques examinés; Chromium CI réussi à 390×844 | PR #8 fusionnée; Pages vérifié après rerun |
| 01 | CPU-003 à CPU-012, 10 actifs | Terminée et documentée | 10/10 générés; 4 SVG ayant reçu une reprise après aperçu | Validateur accepte 26 au total; 10 tests passent | 10 aperçus statiques examinés; Chromium CI réussi | PR #9 fusionnée; Pages vérifié |
| 02 | CPU-014 à CPU-018, CPU-020 à CPU-024 | Terminée et documentée avant dessin | 10/10 générés; 0 reprise après revue | Validateur accepte 36 au total; 10 tests passent | 10 aperçus Resvg examinés; Chromium CI réussi | PR #10 fusionnée; Pages vérifié |
| 03 | CPU-026–028, 030–031, 033–034, 036–038 | Terminée et documentée avant dessin | 10/10 générés; 0 reprise après revue | Validateur accepte 46 au total; 10 tests passent | 10 aperçus Resvg examinés; Chromium mobile CI réussi | PR #12 fusionnée; CI `main` et Pages réussis |
| 04 | CPU-040, 041, 043–050 (CPU-042 déjà pilote) | Terminée et documentée avant dessin | 10/10 générés; aucune reprise après revue | Validateur accepte 56 au total; 10 tests passent | 10 aperçus Resvg examinés à 960×600; Chromium mobile CI réussi | PR #13 fusionnée; CI `main`, Pages et galerie vérifiés |
| 05 | CPU-051–060 | Recherche documentée avant dessin dans [`DOMAIN-1-RESEARCH-BATCH-05.md`](DOMAIN-1-RESEARCH-BATCH-05.md) | 10/10 générés | Validateur 66 actifs; 10 tests passent | 10 rendus 960×600 examinés; Chromium mobile CI réussi | PR #16 fusionnée; CI `main`, Pages et galerie vérifiés |
| 06+ | À définir parmi les sujets restants | Pas commencé | 0 | Pas exécuté | Pas exécuté | Pas commencé |

## Revue corrective déclenchée par le retour utilisateur

Le 2026-12-11, l'utilisateur a signalé que beaucoup de visuels publiés paraissaient vides et ne répondaient pas à la demande. Le retour a identifié un vrai écart : plusieurs SVG des lots 02–04 étaient des schémas de boîtes et flèches, sans profondeur isométrique suffisante. La reprise corrective a redessiné 30 actifs; voir [`DOMAIN-1-VISUAL-QUALITY-REVIEW.md`](DOMAIN-1-VISUAL-QUALITY-REVIEW.md). Les autres 26 actifs restent inchangés.

Après la reprise visuelle de 30 SVG, le lot 05 a ajouté dix sujets. Le total **66/100 est publié**. La PR [#16](https://github.com/initDV/atlas/pull/16) est fusionnée; validation 66 SVG et 10 tests réussis, Chromium mobile `48855944145` et Pages `48855944061` réussis. Galerie publiée consultée à https://initdv.github.io/atlas/?v=66-batch05.

## Reprise

1. Consigner la recherche préalable du lot 06 (CPU-061–070) avant tout dessin, en excluant les sujets déjà actifs.
2. Générer les dix scènes avec la direction artistique corrigée, revoir chaque aperçu, puis valider, fusionner, publier et vérifier la galerie.
3. Continuer jusqu'à 100 actifs. Lectura et le domaine 2 restent hors périmètre.
