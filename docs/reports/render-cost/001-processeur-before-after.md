# Coût de rendu Chromium — 001-processeur

Mesure à 480 × 300 px en Chromium headless; 3 échauffements puis 10 captures PNG animées par SVG. Le chronométrage comprend capture et composition/rasterisation; il s’agit d’un temps de service d’image, pas d’un profilage isolé du GPU. Le classement « avant » est la moyenne des temps moyens de trois exécutions indépendantes; l’écart type entre ces trois moyennes est indiqué dans le CSV.

Les mesures montrent une variabilité notable selon la charge de la machine. Elles servent à prioriser la complexité et à suivre les tendances, pas à fixer une promesse de latence absolue.

## Dix plus lourds — avant optimisation

| Rang | ID | ms/image (moy. 3 runs) | SD inter-runs | Filtres | Flous σ max | Dégradés | Animés | Ombres |
|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 100 | cpu-039-mesi-coherence — CPU-039 — Cohérence MESI entre caches | 250.63 | 10.32 | 2 | 2 (2.4) | 32 | 6 | 1 |
| 99 | cpu-027-dependances-donnees — CPU-027 — Dépendances de données RAW, WAR et WAW | 235.55 | 36.24 | 2 | 2 (2.4) | 23 | 4 | 1 |
| 98 | cpu-051-isa-microarchitecture — CPU-051 — Jeu d'instructions et microarchitecture | 173.48 | 39.31 | 2 | 2 (2.4) | 17 | 5 | 1 |
| 97 | cpu-064-memory-channels — CPU-064 — Contrôleur mémoire et canaux DDR | 156.48 | 35.87 | 2 | 2 (2.4) | 17 | 3 | 1 |
| 96 | cpu-025-pipeline-isometrique — CPU-025 — Pipeline classique en cinq étapes | 155.92 | 9.59 | 2 | 2 (2.4) | 18 | 6 | 1 |
| 95 | cpu-014-unite-controle — CPU-014 — Unité de contrôle | 155.40 | 3.87 | 2 | 2 (2.4) | 19 | 5 | 1 |
| 94 | cpu-035-cache-miss-isometrique — CPU-035 — Parcours d'un défaut de cache | 152.51 | 10.20 | 2 | 2 (2.4) | 19 | 6 | 1 |
| 93 | cpu-017-compteur-programme — CPU-017 — Compteur ordinal et PC | 151.44 | 7.04 | 2 | 2 (2.4) | 21 | 6 | 1 |
| 92 | cpu-029-branch-prediction — CPU-029 — Prédiction de branchement | 150.48 | 28.86 | 2 | 2 (2.4) | 14 | 4 | 1 |
| 91 | cpu-087-thermal-throttling — CPU-087 — Throttling thermique | 150.25 | 19.02 | 2 | 2 (2.4) | 10 | 7 | 1 |

## Dix plus lourds — état final (une exécution complète)

| Rang | ID | ms/image | Filtres | Flous σ max | Dégradés | Animés | Ombres |
|---:|---|---:|---:|---:|---:|---:|---:|
| 100 | cpu-027-dependances-donnees — CPU-027 — Dépendances de données RAW, WAR et WAW | 259.28 | 2 | 2 (2.4) | 23 | 4 | 1 |
| 99 | cpu-041-travail-parallele-coeurs — CPU-041 — Travail parallèle sur plusieurs cœurs | 246.19 | 2 | 2 (2.4) | 21 | 12 | 1 |
| 98 | cpu-034-cache-l3-llc-partage — CPU-034 — Cache L3 ou LLC partagé | 242.80 | 2 | 2 (2.4) | 21 | 5 | 1 |
| 97 | cpu-039-mesi-coherence — CPU-039 — Cohérence MESI entre caches | 229.75 | 2 | 2 (2.4) | 32 | 6 | 1 |
| 96 | cpu-033-cache-l2 — CPU-033 — Cache L2 | 222.13 | 2 | 2 (2.4) | 13 | 5 | 1 |
| 95 | cpu-038-succes-defaut-latence — CPU-038 — Succès, défaut et latence de cache | 203.29 | 2 | 2 (2.4) | 13 | 3 | 1 |
| 94 | cpu-040-tlb-traduction-adresse — CPU-040 — TLB et traduction d'adresse | 191.15 | 2 | 2 (2.4) | 18 | 5 | 1 |
| 93 | cpu-047-changement-contexte — CPU-047 — Changement de contexte | 179.92 | 2 | 2 (2.4) | 27 | 4 | 1 |
| 92 | cpu-043-coeurs-performance-efficacite — CPU-043 — Cœurs de performance et d'efficacité | 177.91 | 2 | 2 (2.4) | 13 | 4 | 1 |
| 91 | cpu-014-unite-controle — CPU-014 — Unité de contrôle | 156.13 | 2 | 2 (2.4) | 19 | 5 | 1 |

## Classement complet avant / après

Le rang « après » provient d’une seule exécution de 10 captures; les changements d’ordre sont donc indicatifs et ne sont pas interprétables comme un gain/perte fiable pour les SVG non modifiés. Les mêmes 100 identifiants figurent dans les deux colonnes. Pour chaque ligne, voir aussi `001-processeur-before-after.csv` qui donne les caractéristiques structurelles avant et après.

| Rang avant | ID | Avant ms (3 runs) | SD inter-runs | Rang après | Après ms (1 run) |
|---:|---|---:|---:|---:|---:|
| 1 | cpu-023-format-instruction-binaire | 50.47 | 1.15 | 2 | 50.28 |
| 2 | cpu-036-ligne-cache-localite | 52.83 | 1.07 | 3 | 53.24 |
| 3 | cpu-024-cycle-instruction | 53.06 | 2.66 | 1 | 49.97 |
| 4 | cpu-068-socket-chipset-bios | 55.96 | 8.82 | 7 | 66.72 |
| 5 | cpu-049-atomiques-barrieres-memoire | 61.88 | 0.17 | 4 | 61.66 |
| 6 | cpu-058-apple-silicon-soc | 65.33 | 1.90 | 9 | 77.00 |
| 7 | cpu-079-tdp-package-power | 65.90 | 1.00 | 31 | 92.93 |
| 8 | cpu-083-heatpipes-heatsink | 66.04 | 0.82 | 39 | 99.52 |
| 9 | cpu-069-vrm-eps-power | 66.08 | 1.19 | 5 | 66.35 |
| 10 | cpu-037-ensembles-voies-tags | 66.50 | 0.25 | 41 | 99.82 |
| 11 | cpu-076-benchmark-reproducible | 66.61 | 0.07 | 35 | 94.75 |
| 12 | cpu-072-frequency-ghz | 66.68 | 0.20 | 36 | 95.10 |
| 13 | cpu-048-interruptions-exceptions-traps | 66.71 | 0.30 | 15 | 83.16 |
| 14 | cpu-066-integrated-discrete-gpu | 66.75 | 0.09 | 6 | 66.61 |
| 15 | cpu-078-resource-bottleneck | 66.78 | 0.34 | 33 | 93.55 |
| 16 | cpu-086-thermal-sensor-limit | 66.79 | 0.21 | 19 | 83.58 |
| 17 | cpu-092-choose-by-workload | 66.81 | 0.14 | 17 | 83.30 |
| 18 | cpu-091-read-cpu-name-specs | 66.93 | 0.14 | 30 | 92.64 |
| 19 | cpu-082-thermal-paste-contact | 66.97 | 0.26 | 63 | 113.57 |
| 20 | cpu-093-identify-linux-cpu | 69.38 | 4.82 | 37 | 96.57 |
| 21 | cpu-046-affinite-cpu-cpuset | 70.02 | 2.93 | 72 | 120.66 |
| 22 | cpu-097-bent-pins-socket-damage | 72.34 | 5.39 | 11 | 82.67 |
| 23 | cpu-067-nvme-dma | 72.97 | 12.70 | 48 | 101.02 |
| 24 | cpu-090-install-remove-socket | 74.97 | 14.43 | 55 | 103.19 |
| 25 | cpu-081-die-ihs-heatsink-path | 79.52 | 10.99 | 21 | 83.87 |
| 26 | cpu-089-undervolting-stability | 81.66 | 24.28 | 27 | 87.53 |
| 27 | cpu-099-meltdown-privilege-check | 81.69 | 15.91 | 59 | 106.81 |
| 28 | cpu-056-extensions-vectorielles | 81.81 | 11.86 | 8 | 67.88 |
| 29 | cpu-080-dvfs-cstates | 82.99 | 0.32 | 65 | 115.01 |
| 30 | cpu-070-reset-vector-post | 83.15 | 0.80 | 10 | 82.64 |
| 31 | cpu-005-contacts-pga-lga | 83.46 | 0.29 | 18 | 83.33 |
| 32 | cpu-061-bus-address-data-control | 83.73 | 0.90 | 67 | 116.28 |
| 33 | cpu-044-topologie-coeurs-clusters | 83.92 | 1.08 | 83 | 139.26 |
| 34 | cpu-063-pcie-cpu-lanes | 84.24 | 2.13 | 20 | 83.80 |
| 35 | cpu-062-ring-mesh-fabric | 84.92 | 4.73 | 29 | 91.31 |
| 36 | cpu-010-histoire-moore | 85.13 | 3.00 | 26 | 86.67 |
| 37 | cpu-059-snapdragon-soc-mobile | 85.81 | 4.79 | 12 | 82.83 |
| 38 | cpu-095-cpu-100-percent | 85.86 | 4.84 | 32 | 93.18 |
| 39 | cpu-075-latency-throughput | 85.97 | 8.76 | 74 | 126.28 |
| 40 | cpu-077-amdahl-parallel-speedup | 86.49 | 8.15 | 78 | 132.50 |
| 41 | cpu-057-intel-core-amd-ryzen | 86.60 | 5.78 | 14 | 82.95 |
| 42 | cpu-055-risc-cisc | 86.82 | 6.65 | 49 | 102.14 |
| 43 | cpu-052-modes-x86 | 88.49 | 9.28 | 22 | 83.88 |
| 44 | cpu-085-aio-liquid-loop | 89.65 | 5.84 | 38 | 99.34 |
| 45 | cpu-043-coeurs-performance-efficacite | 90.52 | 6.08 | 92 | 177.91 |
| 46 | cpu-007-wafer-dies-rendement | 92.56 | 7.89 | 34 | 94.63 |
| 47 | cpu-045-ordonnanceur-migration-thread | 93.18 | 9.40 | 90 | 155.77 |
| 48 | cpu-096-no-post-diagnostic | 93.29 | 17.36 | 25 | 86.12 |
| 49 | cpu-094-linux-monitoring | 93.42 | 9.27 | 24 | 85.24 |
| 50 | cpu-074-ipc | 94.53 | 21.79 | 40 | 99.53 |
| 51 | cpu-100-classical-quantum-processor | 96.05 | 9.18 | 88 | 147.47 |
| 52 | cpu-011-cmos-porte-logique | 100.38 | 0.26 | 51 | 102.71 |
| 53 | cpu-060-extensions-virtualisation | 100.61 | 0.63 | 53 | 102.94 |
| 54 | cpu-047-changement-contexte | 100.98 | 1.22 | 93 | 179.92 |
| 55 | cpu-006-socket-detrompeur | 101.10 | 0.84 | 42 | 100.07 |
| 56 | cpu-028-forwarding-bulle | 101.12 | 3.12 | 56 | 103.48 |
| 57 | cpu-026-conflit-structurel | 101.26 | 0.62 | 46 | 100.44 |
| 58 | cpu-008-noeud-procede | 102.41 | 3.43 | 44 | 100.22 |
| 59 | cpu-002-package-isometrique | 103.03 | 17.16 | 13 | 82.91 |
| 60 | cpu-065-cpu-chipset-link | 103.55 | 5.94 | 52 | 102.83 |
| 61 | cpu-050-numa-sockets-memoire | 103.63 | 2.55 | 47 | 100.75 |
| 62 | cpu-098-spectre-speculative-execution | 103.95 | 15.97 | 58 | 106.25 |
| 63 | cpu-004-monolithique-chiplets | 104.91 | 18.04 | 16 | 83.23 |
| 64 | cpu-031-cache-l1-instructions | 105.55 | 9.37 | 89 | 154.06 |
| 65 | cpu-088-overclock-stability | 106.31 | 11.83 | 85 | 140.07 |
| 66 | cpu-013-alu-addition | 107.35 | 16.25 | 28 | 90.18 |
| 67 | cpu-015-registres-generaux | 107.54 | 4.26 | 62 | 112.28 |
| 68 | cpu-084-case-airflow-noise | 109.87 | 9.47 | 73 | 121.88 |
| 69 | cpu-071-quartz-clock-pll | 111.47 | 10.85 | 87 | 145.37 |
| 70 | cpu-003-substrat-interposeur | 112.44 | 10.50 | 23 | 84.53 |
| 71 | cpu-009-binning | 112.49 | 10.70 | 61 | 110.62 |
| 72 | cpu-053-arm-aarch64 | 112.52 | 11.75 | 57 | 105.53 |
| 73 | cpu-016-registre-etat-drapeaux | 112.97 | 11.91 | 54 | 103.02 |
| 74 | cpu-012-topologie-package-coeurs | 117.06 | 3.57 | 60 | 108.75 |
| 75 | cpu-032-l1-data-cache | 117.22 | 27.80 | 45 | 100.39 |
| 76 | cpu-001-system-overview | 117.59 | 2.11 | 64 | 114.03 |
| 77 | cpu-022-decodage-microcode | 119.14 | 4.82 | 66 | 115.67 |
| 78 | cpu-073-turbo-boost | 120.68 | 27.18 | 43 | 100.17 |
| 79 | cpu-033-cache-l2 | 125.31 | 11.64 | 96 | 222.13 |
| 80 | cpu-021-recuperation-instruction | 125.37 | 12.11 | 70 | 119.56 |
| 81 | cpu-040-tlb-traduction-adresse | 127.10 | 8.67 | 94 | 191.15 |
| 82 | cpu-042-smt-threads | 128.07 | 20.73 | 50 | 102.31 |
| 83 | cpu-018-unite-flottante | 128.24 | 10.22 | 75 | 127.32 |
| 84 | cpu-020-unite-load-store | 128.71 | 11.15 | 71 | 120.37 |
| 85 | cpu-030-speculation-retour-arriere | 129.91 | 10.70 | 82 | 137.21 |
| 86 | cpu-041-travail-parallele-coeurs | 130.19 | 4.31 | 99 | 246.19 |
| 87 | cpu-038-succes-defaut-latence | 130.26 | 8.93 | 95 | 203.29 |
| 88 | cpu-054-riscv-base-extensions | 130.46 | 7.58 | 80 | 134.71 |
| 89 | cpu-019-simd-lanes | 132.24 | 4.03 | 76 | 128.82 |
| 90 | cpu-034-cache-l3-llc-partage | 148.01 | 14.50 | 98 | 242.80 |
| 91 | cpu-087-thermal-throttling | 150.25 | 19.02 | 77 | 129.69 |
| 92 | cpu-029-branch-prediction | 150.48 | 28.86 | 86 | 142.38 |
| 93 | cpu-017-compteur-programme | 151.44 | 7.04 | 84 | 140.06 |
| 94 | cpu-035-cache-miss-isometrique | 152.51 | 10.20 | 68 | 116.38 |
| 95 | cpu-014-unite-controle | 155.40 | 3.87 | 91 | 156.13 |
| 96 | cpu-025-pipeline-isometrique | 155.92 | 9.59 | 69 | 119.05 |
| 97 | cpu-064-memory-channels | 156.48 | 35.87 | 79 | 132.89 |
| 98 | cpu-051-isa-microarchitecture | 173.48 | 39.31 | 81 | 136.28 |
| 99 | cpu-027-dependances-donnees | 235.55 | 36.24 | 100 | 259.28 |
| 100 | cpu-039-mesi-coherence | 250.63 | 10.32 | 97 | 229.75 |

## Lecture de la variabilité

- Dans les trois exécutions initiales, la corrélation de rang de Spearman entre paires vaut 0,935 / 0,880 / 0,849; les dix premiers partagent 9 puis 7 éléments avec le premier essai. Le classement des structures lourdes est assez persistant mais l’ordre fin varie.
- CPU-020 est passé de 138,63 / 130,85 / 116,64 ms à 120,37 ms dans une exécution finale; la référence CPU-062 est passée de 83,31 / 81,21 / 90,25 à 91,31 ms. Ces dispersions confirment qu’on ne peut pas attribuer la variation de temps à la seule modification de CPU-020.
- L’ordre des mesures est séquentiel et la capture PNG comprend les coûts Chromium de capture/composition. Les classements par exécution et les 10 mesures brutes par fichier sont conservés en JSON (`all-domains-before.json`, `all-domains-before-run2.json`, `all-domains-before-run3.json`, `all-domains-final.json`). Le workflow CI publie désormais le classement courant en résumé et comme artefact.

## Budget de complexité retenu pour les prochains domaines

| Contrôle | Limite | Calibration / application |
|---|---:|---|
| Éléments `<filter>` par SVG | 2 | Maximum observé sur les 100 dessins processeur.
| Primitives `<feGaussianBlur>` | 2 | Maximum observé; compté séparément du nombre de filtres.
| `stdDeviation` maximal | 2,4 | Rayon σ maximum observé sur les 100 SVG.
| Zone de filtre | ancrée à `objectBoundingBox`; x/y ≥ −50 %, extrémité ≤ 160 %, largeur/hauteur ≤ 210 % | Maintient une région locale à l’objet; unités `userSpaceOnUse` et régions non exprimées en pourcentage rejetées.
| Dégradés linéaires + radiaux | 32 | Maximum observé (CPU-039); limite empêche de dépasser l’enveloppe mesurée.
| Éléments `.atlas-motion` | 14 | Maximum observé (CPU-019); nombre par nœud animé.

CPU-062, référence légère, part à 2 filtres / 2 flous (σ max 2,4), 9 dégradés, 6 éléments animés et 1 ombre. Après optimisation, CPU-020 est à 1 filtre / 1 flou, σ max 2,4, 10 dégradés, 5 éléments animés et 1 ombre.

## CPU-020 — Load/store : intervention et qualité

- Déduplication des définitions de dégradé identiques : 20 → 10 (9 copies et le dégradé inutilisé `die` supprimés; références restantes redirigées vers les définitions équivalentes).
- Suppression du filtre de lueur à flou σ=0,48 et de ses 18 usages. Le flou d’ombre du sol (σ=2,4) est conservé; la scène, les 5 nœuds animés et l’ombre restent en place.
- Vérification de rendu Chromium figé à 480 × 300, fond sombre : la déduplication est pixel-identique; la suppression du halo ne change que le rendu des contours (14,1 % des pixels ont au moins un canal modifié, MAE RGB = 0,985/255). L’image côte à côte reste pratiquement identique à l’œil; l’effet est un contour un peu plus net, sans élément perdu ni changement de géométrie/texte.
- Les captures avant/après sont hors dépôt (`/tmp/cpu020-edge-on.png`, `/tmp/cpu020-final-frozen.png`). Les durées de capture observées s’inscrivent dans la variabilité des mesures; aucune accélération absolue robuste n’est revendiquée.

## Pack

Le ZIP source passe de 305 108 octets (`0.7.1`) à 304 970 octets (`0.7.2`), soit −138 octets sur le ZIP compressé. Le changement visuel modifie bien l’empreinte SHA-256 des SVG; le contrôle de version peut donc accepter ce bump. La taille du SVG CPU-020 passe de 17 430 à 13 768 octets.
