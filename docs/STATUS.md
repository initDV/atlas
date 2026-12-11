# État d'avancement

Dernière mise à jour : 2026-12-11

## Position sur la feuille de route

- **Phase 0 — installation : terminée.** La page d'attente est publiée et vérifiée.
- **Phase 1 — méthode : format et règles validés.** Le pilote utilise un viewBox 16:10 (480 × 300), une marge sûre de 8 % et une limite stricte de 15 360 octets; le style sera évalué sur les dessins.
- **Phase 2 — outils : terminée et fusionnée dans `main` via la PR 2.** Les tests et la publication Pages ont réussi.
- **Phase 3 — processeur : revue finale terminée, validateur en vérification Actions/PR.** Les 100 sujets sont distincts et représentables; le pilote comprend 10 sujets ordinaires et 6 comparaisons de projection. Aucun dessin de pilote n'est encore produit.
- **Phases 4 à 6 :** non commencées.

## Galerie, PR et Actions

- Galerie publiée : [https://initdv.github.io/atlas/](https://initdv.github.io/atlas/). Aucun hologramme de production n'est encore publié.
- [PR 1, phase 0 fusionnée](https://github.com/initDV/atlas/pull/1).
- [PR 2, phase 2 fusionnée](https://github.com/initDV/atlas/pull/2).
- [Publication Pages de la phase 2 réussie](https://github.com/initDV/atlas/actions/runs/48789830665).
- [Vérifications de la phase 2 réussies](https://github.com/initDV/atlas/actions/runs/48789830800).

## Inventaire

- Hologrammes de production créés : **0**.
- Sujets processeur approuvés après revue finale : **100**, répartis en 10 familles de 10.
- Comparaisons de projection approuvées : **3 sujets × 2 projections = 6 dessins supplémentaires** au pilote; en attente de création.
- Packs de production publiés : **0**.
- Dessins de production refaits : **0**.

## Étude de la zone Lectura

Le dépôt public Lectura a été lu en lecture seule au commit `04abfea49305c4681ddae8ca8f82fbfa5c595e88`. Les résultats, calculs et liens précis figurent dans [`PHASE-3-PROPOSAL.md`](reports/PHASE-3-PROPOSAL.md). Aucun fichier de Lectura n'a été modifié.

## Revue finale de la liste et pilote

Rak a validé `viewBox="0 0 480 300"`, le ratio 16:10, la marge de sécurité de 8 % et les comparaisons CPU-002, CPU-025 et CPU-035 en isométrie et en perspective à point de fuite léger. La liste des 100 sujets a été approuvée; la revue finale est terminée.

La revue a repéré des thèmes voisins mais aucun doublon exact : chaque sujet garde une question pédagogique et un dessin dédiés. Les distinctions relevées sont documentées dans le rapport de phase 3. Les 10 sujets ordinaires retenus pour le pilote sont CPU-001, CPU-013, CPU-019, CPU-029, CPU-032, CPU-039, CPU-042, CPU-064, CPU-073 et CPU-087. Les six comparaisons sont CPU-002, CPU-025 et CPU-035, chacune dans les deux projections. Le détail des distinctions entre sujets voisins est dans [`PHASE-3-REVIEW.md`](reports/PHASE-3-REVIEW.md).

Le prochain livrable est le validateur adapté et fusionné dans `main` par PR après Actions. Les dessins démarrent ensuite; Lectura reste intact et son cadrage n'est pas modifié.
