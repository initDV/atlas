# État d'avancement

Dernière mise à jour : 2026-12-11

> Note de mesure : les sections d'inventaire historique ci-dessous sont conservées pour contexte; l'inventaire courant est actualisé dans « Inventaire courant ». Le plafond actif est de 200 000 octets stricts par SVG.

## Position sur la feuille de route

- **Phase 0 — installation : terminée.** La page d'attente est publiée et vérifiée.
- **Phase 1 — méthode : règles de cadrage conservées.** Le pilote utilise `viewBox="0 0 480 300"`, une marge sûre de 8 % et un plafond strict de 200 000 octets par SVG; l'ancienne limite de 15 360 octets est retirée.
- **Phase 2 — outils : terminée et fusionnée dans `main` via la PR 2.** Les tests et la publication Pages ont réussi.
- **Pilote : correction fusionnée et publiée.** La PR [#8](https://github.com/initDV/atlas/pull/8) est fusionnée; Chromium CI et les tests ont réussi. Le premier déploiement Pages a échoué, puis le nouvel essai a réussi; la galerie en ligne affiche les 16 visuels isométriques corrigés ([run Pages 48842310390](https://github.com/initDV/atlas/actions/runs/48842310390)).
- **Lot 01 CPU-003 à CPU-012 :** recherche préalable documentée, 10 SVG originaux générés et examinés un par un. Quatre visuels ont été repris après aperçu. PR #9 fusionnée; validateur, 10 tests et Chromium CI réussis; Pages déployé et galerie vérifiée. Les 26 actifs sont dans le manifeste.
- **Lot 02 CPU-014 à CPU-018, CPU-020 à CPU-024 :** recherche dédiée, 10 SVG générés et examinés individuellement en aperçu Resvg. Validateur (36 actifs), 10 tests et Chromium CI réussis; PR #10 fusionnée, Pages déployé et vérifié.
- **Lot 03 CPU-026–028, CPU-030–031, CPU-033–034 et CPU-036–038 :** recherche, dessins et revue terminés; publié via PR #12, CI Chromium et Pages réussis.
- **Lot 04 CPU-040, CPU-041 et CPU-043–050 :** recherche préalable et 10 SVG originaux; CPU-042 déjà dans le pilote. Validateur (56 actifs), 10 tests et revue Resvg réussis. PR #13 fusionnée; Chromium CI et Pages réussis.
- **Reprise qualité visuelle :** 30 SVG des lots 02–04 redessinés en scènes isométriques spécifiques et publiés via PR #15. CI Chromium mobile réussie (run `48854765432`); Pages a réussi après rerun (`48854765419`). Galerie en ligne consultée. Détails : [`DOMAIN-1-VISUAL-QUALITY-REVIEW.md`](reports/DOMAIN-1-VISUAL-QUALITY-REVIEW.md).
- **Lot 05 CPU-051–060 :** recherche préalable documentée; 10/10 scènes originales générées et revues à 960×600 avec les critères visuels corrigés. PR #16 fusionnée; validateur 66 SVG, 10 tests, Chromium CI (run `48855944145`) et Pages (run `48855944061`) réussis. Galerie des 66 entrées consultée.
- **Domaine 1 terminé :** 100 hologrammes validés; 39 reprises et 35 harmonisations visuelles fusionnées. Pack/index v0.7.0 prêts et Release de test v0.7.0-rc.1 publiée avec ZIP et index après workflow manuel vérifié; détails dans [`DOMAIN-1-FINAL-REPORT.md`](reports/DOMAIN-1-FINAL-REPORT.md). Domaine 2 hors périmètre.

## Galerie, PR et Actions

- Galerie republiée : [https://initdv.github.io/atlas/](https://initdv.github.io/atlas/). Les 16 aperçus animés individuels et leurs vues fixes sont en ligne.
- [PR 6 — refonte détaillée du pilote, fusionnée](https://github.com/initDV/atlas/pull/6).
- [Validation Chromium et tests après fusion](https://github.com/initDV/atlas/actions/runs/48836497764); [publication Pages réussie](https://github.com/initDV/atlas/actions/runs/48836497733).
- [Résultats et mesures de la refonte](reports/PHASE-3-REDESIGN-RESULTS.md); [recherche préalable](reports/PHASE-3-REDESIGN-RESEARCH.md).
- [PR 1, phase 0 fusionnée](https://github.com/initDV/atlas/pull/1).
- [PR 2, phase 2 fusionnée](https://github.com/initDV/atlas/pull/2).
- [PR 3, validateur 16:10 fusionnée](https://github.com/initDV/atlas/pull/3).
- [Vérifications de la PR 3 réussies](https://github.com/initDV/atlas/actions/runs/48798561773); [contrôle après fusion réussi](https://github.com/initDV/atlas/actions/runs/48798624824).
- [PR 4, pilote de 16 visuels fusionnée](https://github.com/initDV/atlas/pull/4); [vérifications de la PR réussies](https://github.com/initDV/atlas/actions/runs/48800030591).
- [Validation post-fusion](https://github.com/initDV/atlas/actions/runs/48800135181) et [publication Pages réussie](https://github.com/initDV/atlas/actions/runs/48800134987).

### Reprise de la correction du pilote (non publiée)

- Validation locale : **16 SVG**; suite `python3 -m unittest discover -s tests -v` : **10 tests réussis**.
- Tailles mesurées : **6 381 à 20 916 octets**, total **193 507 octets** pour les 16 SVG; plafond inchangé à 200 000 octets stricts.
- Revue des 16 aperçus PNG à 960 × 600 : faite un par un. Le rendu statique a été utilisé faute de bibliothèques système requises pour Chromium (`libnspr4.so`, `libnss3.so`). La revue navigateur animée à 390 × 844 reste à faire via CI.
- PR de correction du pilote : [#8](https://github.com/initDV/atlas/pull/8), fusionnée; Chromium CI et Pages réussis. Lot 01 : [PR #9](https://github.com/initDV/atlas/pull/9), fusionnée le 2026-12-11; Chromium CI [run 48843464599](https://github.com/initDV/atlas/actions/runs/48843464599) et déploiement Pages [run 48843691259](https://github.com/initDV/atlas/actions/runs/48843691259) réussis. Galerie vérifiée sur https://initdv.github.io/atlas/.
- Recherche préalable de CPU-003 à CPU-012 : [`DOMAIN-1-RESEARCH-BATCH-01.md`](reports/DOMAIN-1-RESEARCH-BATCH-01.md). État complet : [`DOMAIN-1-COMPLETION-STATUS.md`](reports/DOMAIN-1-COMPLETION-STATUS.md).

## Inventaire de la publication historique (non courant)

- L'ancienne publication comptait **16** visuels (10 sujets et 6 variantes comparatives), dont plusieurs en perspective. Ces variantes de perspective sont supprimées dans le travail local actuel.
- Catalogue approuvé : **100 sujets** répartis en 10 familles de 10.
- Les chiffres de refonte, poids et publications historiques des sections ci-dessous ne décrivent pas l'état local courant.

## Inventaire courant

- Pilote publié : **16 SVG isométriques**, validateur, tests et contrôles Chromium réussis.
- Lot 01 CPU-003 à CPU-012 : **10/10 SVG générés, revus, fusionnés et publiés** via PR #9; CI Chromium et Pages réussis.
- Lot 02 CPU-014 à CPU-018, CPU-020 à CPU-024 : **10/10 SVG générés, revus, fusionnés et publiés** via PR #10; CI Chromium et Pages réussis.
- Lot 03 CPU-026–028, CPU-030–031, CPU-033–034 et CPU-036–038 : **10/10 SVG générés et revus localement**; validateur et 10 tests réussis. PR, Chromium CI et Pages en attente.
- Domaine 1 : **46/100 actifs**, donc 54 restent à produire; les vues détaillées de CPU-002, CPU-025 et CPU-035 comptent parmi les 16 actifs du pilote.
- Pack final de 100 et index créés; détails et empreinte dans [`DOMAIN-1-FINAL-REPORT.md`](reports/DOMAIN-1-FINAL-REPORT.md).

## Étude de la zone Lectura

Le dépôt public Lectura a été lu en lecture seule au commit `04abfea49305c4681ddae8ca8f82fbfa5c595e88`. Les résultats, calculs et liens précis figurent dans [`PHASE-3-PROPOSAL.md`](reports/PHASE-3-PROPOSAL.md). Aucun fichier de Lectura n'a été modifié.

## Revue finale de la liste et pilote

Rak a validé `viewBox="0 0 480 300"`, le ratio 16:10, la marge de sécurité de 8 % et les comparaisons CPU-002, CPU-025 et CPU-035 en isométrie et en perspective à point de fuite léger. La liste des 100 sujets a été approuvée; la revue finale est terminée.

La revue a repéré des thèmes voisins mais aucun doublon exact : chaque sujet garde une question pédagogique et un dessin dédiés. Les distinctions relevées sont documentées dans le rapport de phase 3. Les 10 sujets ordinaires retenus pour le pilote sont CPU-001, CPU-013, CPU-019, CPU-029, CPU-032, CPU-039, CPU-042, CPU-064, CPU-073 et CPU-087. Les six comparaisons sont CPU-002, CPU-025 et CPU-035, chacune dans les deux projections. Le détail des distinctions entre sujets voisins est dans [`PHASE-3-REVIEW.md`](reports/PHASE-3-REVIEW.md).

Les sources, métadonnées, manifeste et versions animées/fixes sont publiés; les tailles mesurées et la revue individuelle figurent dans [`PHASE-3-PILOT.md`](reports/PHASE-3-PILOT.md). Lectura reste intact et son cadrage n'est pas modifié.
