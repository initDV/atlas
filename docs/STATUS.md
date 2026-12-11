# État d'avancement

Dernière mise à jour : 2026-12-11

> Les chiffres d'inventaire et les liens de publication historiques plus bas décrivent le pilote précédent; ils ne sont pas les résultats de la refonte en cours. L'ancienne limite de 15 360 octets a été remplacée par 200 000 octets stricts.

## Position sur la feuille de route

- **Phase 0 — installation : terminée.** La page d'attente est publiée et vérifiée.
- **Phase 1 — méthode : règles de cadrage conservées.** Le pilote utilise `viewBox="0 0 480 300"`, une marge sûre de 8 % et un plafond strict de 200 000 octets par SVG; l'ancienne limite de 15 360 octets est retirée.
- **Phase 2 — outils : terminée et fusionnée dans `main` via la PR 2.** Les tests et la publication Pages ont réussi.
- **Phase 3 — processeur : refonte du pilote de 16 visuels terminée et publiée via la PR 6.** Les 16 SVG sont refaits après recherche préalable. Validateur, 9 tests, contrôle des animations dans Chromium à 390 × 844 et déploiement Pages réussis. Le pack simulé à 100 est documenté comme estimation, pas comme 100 dessins réels. Aucun autre dessin ne commence avant approbation.
- **Phases 4 à 6 :** non commencées; aucun dessin au-delà du pilote n'est commencé sans approbation.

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

## Inventaire

- Dessins de pilote créés : **16** (10 ordinaires et 6 comparaisons).
- Sujets processeur approuvés après revue finale : **100**, répartis en 10 familles de 10.
- Comparaisons de projection : **3 sujets × 2 projections = 6 dessins**.
- Packs de production publiés : **0**.
- Dessins refaits après première prévisualisation : **3 SVG** (CPU-042 et les deux projections de CPU-035).

## Étude de la zone Lectura

Le dépôt public Lectura a été lu en lecture seule au commit `04abfea49305c4681ddae8ca8f82fbfa5c595e88`. Les résultats, calculs et liens précis figurent dans [`PHASE-3-PROPOSAL.md`](reports/PHASE-3-PROPOSAL.md). Aucun fichier de Lectura n'a été modifié.

## Revue finale de la liste et pilote

Rak a validé `viewBox="0 0 480 300"`, le ratio 16:10, la marge de sécurité de 8 % et les comparaisons CPU-002, CPU-025 et CPU-035 en isométrie et en perspective à point de fuite léger. La liste des 100 sujets a été approuvée; la revue finale est terminée.

La revue a repéré des thèmes voisins mais aucun doublon exact : chaque sujet garde une question pédagogique et un dessin dédiés. Les distinctions relevées sont documentées dans le rapport de phase 3. Les 10 sujets ordinaires retenus pour le pilote sont CPU-001, CPU-013, CPU-019, CPU-029, CPU-032, CPU-039, CPU-042, CPU-064, CPU-073 et CPU-087. Les six comparaisons sont CPU-002, CPU-025 et CPU-035, chacune dans les deux projections. Le détail des distinctions entre sujets voisins est dans [`PHASE-3-REVIEW.md`](reports/PHASE-3-REVIEW.md).

Les sources, métadonnées, manifeste et versions animées/fixes sont publiés; les tailles mesurées et la revue individuelle figurent dans [`PHASE-3-PILOT.md`](reports/PHASE-3-PILOT.md). Lectura reste intact et son cadrage n'est pas modifié.
