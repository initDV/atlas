# Rapport — pilote processeur, 16 visuels

Date : 2026-12-11

## Résultat

Le pilote comprend **10 dessins ordinaires et 6 variantes comparatives**, soit 16 visuels. Chacun possède un SVG animé, une métadonnée JSON et une version fixe générée pour la galerie. Les 16 sources respectent `viewBox="0 0 480 300"`, `data-safe-margin="8%"` et la limite stricte de 15 360 octets.

La validation automatique a contrôlé XML, zone sûre, métadonnées, déclencheurs uniques, animation pilotable et taille. Le site local généré contient 16 animations, 16 copies fixes et 16 fiches; un aperçu statique individuel de chaque composition a été examiné. Les copies fixes passent aussi sous 15 360 octets.

## Mesure des SVG

Octets mesurés sur les fichiers réels (pas une estimation). « Fixe » est la copie que le générateur de galerie produit avec l'animation arrêtée.

| ID | Sujet / projection | SVG animé (octets) | SVG fixe (octets) | Revue individuelle |
|---|---|---:|---:|---|
| `cpu-001-system-overview` | CPU-001, vue d'ensemble | 11 675 | 11 809 | Conforme : carte et liens vers mémoire, GPU et stockage distincts. |
| `cpu-013-alu-addition` | CPU-013, addition entière | 7 866 | 7 981 | Conforme : deux entrées, ALU, retenues et résultat lisibles. |
| `cpu-019-simd-lanes` | CPU-019, voies SIMD | 12 539 | 12 659 | Conforme : quatre voies en parallèle; simplification des petits volumes pour respecter la limite. |
| `cpu-029-branch-prediction` | CPU-029, prédiction de branchement | 6 368 | 6 470 | Conforme : chemin anticipé lumineux et chemin alternatif atténué. |
| `cpu-032-l1-data-cache` | CPU-032, cache L1 | 6 740 | 6 848 | Conforme : grille de lignes et échange court avec le cœur. |
| `cpu-039-mesi-coherence` | CPU-039, cohérence MESI | 8 539 | 8 655 | Conforme : caches séparés et liens d'état vers le bloc partagé. |
| `cpu-042-smt-threads` | CPU-042, SMT | 6 219 | 6 317 | Conforme après reprise : les deux lignes de contexte sont maintenant dans le cœur partagé, sans éléments flottants. |
| `cpu-064-memory-channels` | CPU-064, canaux DDR | 14 774 | 14 927 | Conforme : deux canaux et six barrettes visibles; marge restante de 586 octets sur la source. |
| `cpu-073-turbo-boost` | CPU-073, boost par cœur | 8 858 | 8 980 | Conforme : un cœur accéléré est distinct des cœurs voisins. |
| `cpu-087-thermal-throttling` | CPU-087, limitation thermique | 5 736 | 5 834 | Conforme : chaleur, seuil et débit réduit représentés. |
| `cpu-002-package-isometrique` | CPU-002, isométrie | 7 813 | 7 933 | Conforme : couvercle, die, substrat et contacts en couches. |
| `cpu-002-package-perspective` | CPU-002, perspective | 7 842 | 7 962 | Conforme : mêmes couches et palette; arêtes de profondeur convergentes. |
| `cpu-025-pipeline-isometrique` | CPU-025, isométrie | 9 081 | 9 203 | Conforme : cinq étages, travail simultané et profondeur isométrique. |
| `cpu-025-pipeline-perspective` | CPU-025, perspective | 9 420 | 9 542 | Conforme : mêmes cinq étages; les éléments éloignés sont plus petits. |
| `cpu-035-cache-miss-isometrique` | CPU-035, isométrie | 7 859 | 7 973 | Conforme après reprise : parcours cœur–L1–L2–L3/RAM et réponse de retour. |
| `cpu-035-cache-miss-perspective` | CPU-035, perspective | 8 179 | 8 293 | Conforme après reprise : mêmes éléments; échelle décroissante avec la profondeur. |

**Bilan de poids :** source la plus légère, 5 736 octets; source la plus lourde, 14 774 octets; version fixe la plus lourde, 14 927 octets; aucune dépasse la limite de 15 360 octets. La limite est conservée sans demande d'augmentation.

## Animation et revue visuelle

Les mouvements sont intégrés dans les SVG : circulation de signaux, étapes simultanées, chemin de branche anticipé, partage des ressources, mise en avant du cœur boosté ou modulation du débit. Chaque SVG définit une animation active et accepte l'arrêt par `.atlas-motion-off .atlas-motion`. La copie fixe est générée en ajoutant cette classe à la racine.

La revue individuelle a entraîné **3 dessins refaits après la première prévisualisation** : CPU-042, CPU-035 isométrique et CPU-035 perspective. Les marqueurs de threads ont été replacés dans le cœur; les volumes CPU-035 ont été réordonnés et redimensionnés pour que l'échelle diminue clairement avec la profondeur. Deux dessins supplémentaires (CPU-019 et CPU-064) ont été simplifiés pendant la mise au point pour respecter le plafond de poids; ils sont inclus dans les mesures finales.

Les 16 visuels finaux ont ensuite été revus individuellement à partir d'aperçus statiques de leur géométrie. Tous gardent leurs formes importantes dans la zone sûre x=38,4–441,6 et y=24–276; le validateur le vérifie. L'animation a été contrôlée dans les sources (classes, règle active, mouvement de tirets et arrêt pilotable), mais n'a pas été lue dans un navigateur ni dans Lectura, qui reste hors périmètre. La vérification automatique ne remplace pas l'examen visuel.

## Publication et fichiers

- Sources SVG, JSON et manifeste : [`domains/001-processeur/holograms/`](../../domains/001-processeur/holograms/) et [`manifest.json`](../../domains/001-processeur/manifest.json).
- Générateur déterministe : [`tooling/generate_pilot.py`](../../tooling/generate_pilot.py).
- Galerie en ligne : [initdv.github.io/atlas](https://initdv.github.io/atlas/). [`tooling/build_gallery.py`](../../tooling/build_gallery.py) génère `animated/`, `static/` et l'index.
- PR pilote fusionnée : [PR 4](https://github.com/initDV/atlas/pull/4); [contrôles Actions de PR réussis](https://github.com/initDV/atlas/actions/runs/48800030591).
- [Validation après fusion réussie](https://github.com/initDV/atlas/actions/runs/48800135181); [déploiement Pages réussi](https://github.com/initDV/atlas/actions/runs/48800134987).
- Revue des sujets : [`PHASE-3-REVIEW.md`](PHASE-3-REVIEW.md); aucun sujet retiré ou renommé.
- Lectura n'a pas été modifié; aucune mise en page n'a été adaptée. Il faudra évaluer son rapport d'affichage au moment d'une intégration autorisée.

## Contrôles et état final

- Validateur phase 3 : [PR 3 fusionnée](https://github.com/initDV/atlas/pull/3); [Actions après fusion réussie](https://github.com/initDV/atlas/actions/runs/48798624824).
- Pilote : 16/16 métadonnées et SVG validés; [8 tests Actions réussis](https://github.com/initDV/atlas/actions/runs/48800030591).
- Publication Pages des 16 animations et images fixes : [réussie](https://github.com/initDV/atlas/actions/runs/48800134987); galerie accessible à [initdv.github.io/atlas](https://initdv.github.io/atlas/).
- Erreurs de validation : **0**. GitHub Actions a émis un avertissement de dépréciation Node.js 20 pour des actions Pages; le déploiement a réussi.
- Dessins refaits après première prévisualisation : **3**; aucun nouvel échec de contrôle après reprise.
