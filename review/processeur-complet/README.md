# Processeur — revue des 100 fiches

Pack Atlas **0.7.3** · IDs conservés · Les dix fiches pilotes sont les dix premières. Chaque miniature PNG est cliquable pour ouvrir son SVG.

> **Champs de proposition v1 :** `id` Atlas → `hologram_id`, `title_fr` → `name`, `image.asset_id`/`mime_type`, `what_is_it`, `when_to_use`. Le `rank` est calculé par proposition pour chaque requête et n’est pas un rang fixe de fiche. Les champs **Pièges** et **Mots de recherche** sont les compléments facultatifs demandés. Le contrat demeure une proposition préparatoire, pas une validation d’implémentation Lectura.

## Sommaire

1. [cpu-001-system-overview — Les composants d’un ordinateur](#cpu-001-system-overview)
2. [cpu-002-package-isometrique — Les couches d’un processeur](#cpu-002-package-isometrique)
3. [cpu-003-substrat-interposeur — Comment les puces sont reliées](#cpu-003-substrat-interposeur)
4. [cpu-004-monolithique-chiplets — Une seule puce ou plusieurs](#cpu-004-monolithique-chiplets)
5. [cpu-005-contacts-pga-lga — Les contacts du processeur](#cpu-005-contacts-pga-lga)
6. [cpu-006-socket-detrompeur — Installer un processeur](#cpu-006-socket-detrompeur)
7. [cpu-007-wafer-dies-rendement — Fabriquer et tester les puces](#cpu-007-wafer-dies-rendement)
8. [cpu-008-noeud-procede — La taille de fabrication des puces](#cpu-008-noeud-procede)
9. [cpu-009-binning — Classer les puces après les tests](#cpu-009-binning)
10. [cpu-010-histoire-moore — L’évolution des composants dans les puces](#cpu-010-histoire-moore)
11. [cpu-011-cmos-porte-logique — Les transistors CMOS](#cpu-011-cmos-porte-logique)
12. [cpu-012-topologie-package-coeurs — Cœurs et fils matériels](#cpu-012-topologie-package-coeurs)
13. [cpu-013-alu-addition — Additionner dans le processeur](#cpu-013-alu-addition)
14. [cpu-014-unite-controle — Commander les opérations](#cpu-014-unite-controle)
15. [cpu-015-registres-generaux — Les registres du processeur](#cpu-015-registres-generaux)
16. [cpu-016-registre-etat-drapeaux — Les indicateurs de résultat](#cpu-016-registre-etat-drapeaux)
17. [cpu-017-compteur-programme — L’adresse de la prochaine instruction](#cpu-017-compteur-programme)
18. [cpu-018-unite-flottante — Calculer avec des nombres décimaux](#cpu-018-unite-flottante)
19. [cpu-019-simd-lanes — Calculer sur plusieurs valeurs](#cpu-019-simd-lanes)
20. [cpu-020-unite-load-store — Lire et écrire en mémoire](#cpu-020-unite-load-store)
21. [cpu-021-recuperation-instruction — Lire une instruction](#cpu-021-recuperation-instruction)
22. [cpu-022-decodage-microcode — Décoder les instructions](#cpu-022-decodage-microcode)
23. [cpu-023-format-instruction-binaire — Les parties d’une instruction](#cpu-023-format-instruction-binaire)
24. [cpu-024-cycle-instruction — Les étapes d’une instruction](#cpu-024-cycle-instruction)
25. [cpu-025-pipeline-isometrique — Le travail en pipeline](#cpu-025-pipeline-isometrique)
26. [cpu-026-conflit-structurel — Une ressource déjà occupée](#cpu-026-conflit-structurel)
27. [cpu-027-dependances-donnees — Les liens entre instructions](#cpu-027-dependances-donnees)
28. [cpu-028-forwarding-bulle — Transmettre un résultat plus vite](#cpu-028-forwarding-bulle)
29. [cpu-029-branch-prediction — Prévoir un branchement](#cpu-029-branch-prediction)
30. [cpu-030-speculation-retour-arriere — Annuler une mauvaise prédiction](#cpu-030-speculation-retour-arriere)
31. [cpu-031-cache-l1-instructions — Le cache des instructions](#cpu-031-cache-l1-instructions)
32. [cpu-032-l1-data-cache — Le cache des données](#cpu-032-l1-data-cache)
33. [cpu-033-cache-l2 — Le cache L2](#cpu-033-cache-l2)
34. [cpu-034-cache-l3-llc-partage — Le cache partagé L3](#cpu-034-cache-l3-llc-partage)
35. [cpu-035-cache-miss-isometrique — Chercher une donnée absente du cache](#cpu-035-cache-miss-isometrique)
36. [cpu-036-ligne-cache-localite — Les blocs du cache](#cpu-036-ligne-cache-localite)
37. [cpu-037-ensembles-voies-tags — Organiser un cache en ensembles](#cpu-037-ensembles-voies-tags)
38. [cpu-038-succes-defaut-latence — Cache rapide ou recherche longue](#cpu-038-succes-defaut-latence)
39. [cpu-039-mesi-coherence — Garder les caches cohérents](#cpu-039-mesi-coherence)
40. [cpu-040-tlb-traduction-adresse — Traduire les adresses avec le TLB](#cpu-040-tlb-traduction-adresse)
41. [cpu-041-travail-parallele-coeurs — Partager le travail entre cœurs](#cpu-041-travail-parallele-coeurs)
42. [cpu-042-smt-threads — Plusieurs fils sur un cœur](#cpu-042-smt-threads)
43. [cpu-043-coeurs-performance-efficacite — Cœurs rapides et cœurs économes](#cpu-043-coeurs-performance-efficacite)
44. [cpu-044-topologie-coeurs-clusters — Regrouper les cœurs](#cpu-044-topologie-coeurs-clusters)
45. [cpu-045-ordonnanceur-migration-thread — Choisir quel fil exécuter](#cpu-045-ordonnanceur-migration-thread)
46. [cpu-046-affinite-cpu-cpuset — Limiter les cœurs autorisés](#cpu-046-affinite-cpu-cpuset)
47. [cpu-047-changement-contexte — Passer d’un fil à un autre](#cpu-047-changement-contexte)
48. [cpu-048-interruptions-exceptions-traps — Réagir aux interruptions et exceptions](#cpu-048-interruptions-exceptions-traps)
49. [cpu-049-atomiques-barrieres-memoire — Mise à jour atomique et ordre mémoire](#cpu-049-atomiques-barrieres-memoire)
50. [cpu-050-numa-sockets-memoire — Processeurs et mémoire éloignée](#cpu-050-numa-sockets-memoire)
51. [cpu-051-isa-microarchitecture — Instructions et organisation interne](#cpu-051-isa-microarchitecture)
52. [cpu-052-modes-x86 — Les modes des processeurs x86](#cpu-052-modes-x86)
53. [cpu-053-arm-aarch64 — Les états des processeurs Arm](#cpu-053-arm-aarch64)
54. [cpu-054-riscv-base-extensions — La base et les options RISC-V](#cpu-054-riscv-base-extensions)
55. [cpu-055-risc-cisc — RISC et CISC : quelles différences ?](#cpu-055-risc-cisc)
56. [cpu-056-extensions-vectorielles — Les extensions vectorielles](#cpu-056-extensions-vectorielles)
57. [cpu-057-intel-core-amd-ryzen — Les familles Intel Core et AMD Ryzen](#cpu-057-intel-core-amd-ryzen)
58. [cpu-058-apple-silicon-soc — Les puces Apple Silicon](#cpu-058-apple-silicon-soc)
59. [cpu-059-snapdragon-soc-mobile — Les puces Snapdragon](#cpu-059-snapdragon-soc-mobile)
60. [cpu-060-extensions-virtualisation — Faire tourner des machines virtuelles](#cpu-060-extensions-virtualisation)
61. [cpu-061-bus-address-data-control — Les chemins des données et des commandes](#cpu-061-bus-address-data-control)
62. [cpu-062-ring-mesh-fabric — Relier les blocs du processeur](#cpu-062-ring-mesh-fabric)
63. [cpu-063-pcie-cpu-lanes — Relier les cartes en PCIe](#cpu-063-pcie-cpu-lanes)
64. [cpu-064-memory-channels — Relier le processeur à la mémoire](#cpu-064-memory-channels)
65. [cpu-065-cpu-chipset-link — Relier le processeur au chipset](#cpu-065-cpu-chipset-link)
66. [cpu-066-integrated-discrete-gpu — GPU intégré ou carte graphique](#cpu-066-integrated-discrete-gpu)
67. [cpu-067-nvme-dma — Transférer les données d’un SSD](#cpu-067-nvme-dma)
68. [cpu-068-socket-chipset-bios — Vérifier la compatibilité du processeur](#cpu-068-socket-chipset-bios)
69. [cpu-069-vrm-eps-power — Alimenter le processeur](#cpu-069-vrm-eps-power)
70. [cpu-070-reset-vector-post — Les premières étapes du démarrage](#cpu-070-reset-vector-post)
71. [cpu-071-quartz-clock-pll — Créer et régler l’horloge](#cpu-071-quartz-clock-pll)
72. [cpu-072-frequency-ghz — Comprendre les GHz](#cpu-072-frequency-ghz)
73. [cpu-073-turbo-boost — La fréquence turbo](#cpu-073-turbo-boost)
74. [cpu-074-ipc — Les instructions par cycle](#cpu-074-ipc)
75. [cpu-075-latency-throughput — Délai ou quantité de résultats](#cpu-075-latency-throughput)
76. [cpu-076-benchmark-reproducible — Comparer des processeurs équitablement](#cpu-076-benchmark-reproducible)
77. [cpu-077-amdahl-parallel-speedup — La limite du calcul parallèle](#cpu-077-amdahl-parallel-speedup)
78. [cpu-078-resource-bottleneck — Trouver ce qui ralentit un ordinateur](#cpu-078-resource-bottleneck)
79. [cpu-079-tdp-package-power — TDP et consommation réelle](#cpu-079-tdp-package-power)
80. [cpu-080-dvfs-cstates — Adapter vitesse et consommation](#cpu-080-dvfs-cstates)
81. [cpu-081-die-ihs-heatsink-path — Le trajet de la chaleur](#cpu-081-die-ihs-heatsink-path)
82. [cpu-082-thermal-paste-contact — Améliorer le contact thermique](#cpu-082-thermal-paste-contact)
83. [cpu-083-heatpipes-heatsink — Dissiper la chaleur](#cpu-083-heatpipes-heatsink)
84. [cpu-084-case-airflow-noise — Ventilation et bruit du boîtier](#cpu-084-case-airflow-noise)
85. [cpu-085-aio-liquid-loop — Le refroidissement liquide AIO](#cpu-085-aio-liquid-loop)
86. [cpu-086-thermal-sensor-limit — Surveiller la limite thermique](#cpu-086-thermal-sensor-limit)
87. [cpu-087-thermal-throttling — Protéger le processeur de la chaleur](#cpu-087-thermal-throttling)
88. [cpu-088-overclock-stability — Augmenter la fréquence du processeur](#cpu-088-overclock-stability)
89. [cpu-089-undervolting-stability — Réduire la tension du processeur](#cpu-089-undervolting-stability)
90. [cpu-090-install-remove-socket — Installer ou retirer un processeur](#cpu-090-install-remove-socket)
91. [cpu-091-read-cpu-name-specs — Lire la référence d’un processeur](#cpu-091-read-cpu-name-specs)
92. [cpu-092-choose-by-workload — Choisir un processeur selon ses besoins](#cpu-092-choose-by-workload)
93. [cpu-093-identify-linux-cpu — Identifier le processeur sous Linux](#cpu-093-identify-linux-cpu)
94. [cpu-094-linux-monitoring — Surveiller le processeur sous Linux](#cpu-094-linux-monitoring)
95. [cpu-095-cpu-100-percent — Comprendre une utilisation CPU à 100 %](#cpu-095-cpu-100-percent)
96. [cpu-096-no-post-diagnostic — Diagnostiquer un PC qui ne démarre pas](#cpu-096-no-post-diagnostic)
97. [cpu-097-bent-pins-socket-damage — Repérer des contacts abîmés](#cpu-097-bent-pins-socket-damage)
98. [cpu-098-spectre-speculative-execution — Spectre et exécution spéculative](#cpu-098-spectre-speculative-execution)
99. [cpu-099-meltdown-privilege-check — Meltdown et accès mémoire](#cpu-099-meltdown-privilege-check)
100. [cpu-100-classical-quantum-processor — Processeur classique et quantique](#cpu-100-classical-quantum-processor)

<a id="cpu-001-system-overview"></a>
## 001. Les composants d’un ordinateur

<a href="../../domains/001-processeur/holograms/cpu-001-system-overview.svg"><img src="thumbs/cpu-001-system-overview.png" alt="Miniature — Les composants d’un ordinateur" width="360"></a>

**ID :** `cpu-001-system-overview`  
**C’est quoi :** Un ordinateur rassemble un processeur, de la mémoire, une carte graphique et un disque qui échangent des informations.  
**Quand l’utiliser :** « Comment les composants d’un ordinateur travaillent-ils ensemble ? »  
**Pièges :** Ne pas l’utiliser si le texte ne parle que d’un composant isolé, comme le disque ou la carte graphique.  
**Mots de recherche :** ordinateur, processeur, mémoire, carte graphique, disque, carte mère, composants  

<a id="cpu-002-package-isometrique"></a>
## 002. Les couches d’un processeur

<a href="../../domains/001-processeur/holograms/cpu-002-package-isometrique.svg"><img src="thumbs/cpu-002-package-isometrique.png" alt="Miniature — Les couches d’un processeur" width="360"></a>

**ID :** `cpu-002-package-isometrique`  
**C’est quoi :** Un processeur réunit une puce de calcul, un support et une plaque qui aide à évacuer la chaleur.  
**Quand l’utiliser :** « Qu’y a-t-il sous la plaque métallique d’un processeur ? »  
**Pièges :** Ne pas l’utiliser pour les couches d’un logiciel ou le boîtier d’un appareil sans lien avec un processeur.  
**Mots de recherche :** processeur, puce, support, couches, plaque métallique, dissipateur, chaleur  

<a id="cpu-003-substrat-interposeur"></a>
## 003. Comment les puces sont reliées

<a href="../../domains/001-processeur/holograms/cpu-003-substrat-interposeur.svg"><img src="thumbs/cpu-003-substrat-interposeur.png" alt="Miniature — Comment les puces sont reliées" width="360"></a>

**ID :** `cpu-003-substrat-interposeur`  
**C’est quoi :** Plusieurs petites puces peuvent être posées sur un même support et reliées pour fonctionner ensemble.  
**Quand l’utiliser :** « Comment plusieurs puces communiquent-elles à l’intérieur d’un processeur ? »  
**Pièges :** Ne pas l’utiliser pour des connexions entre ordinateurs ou des fils sur une carte qui ne relient pas des puces d’un même processeur.  
**Mots de recherche :** puces reliées, petites puces, support de puces, liaison entre puces, pont local, interposeur  

<a id="cpu-004-monolithique-chiplets"></a>
## 004. Une seule puce ou plusieurs

<a href="../../domains/001-processeur/holograms/cpu-004-monolithique-chiplets.svg"><img src="thumbs/cpu-004-monolithique-chiplets.png" alt="Miniature — Une seule puce ou plusieurs" width="360"></a>

**ID :** `cpu-004-monolithique-chiplets`  
**C’est quoi :** Un processeur peut contenir une seule grande puce ou plusieurs petites puces spécialisées.  
**Quand l’utiliser :** « Compare un processeur construit sur une seule puce à un modèle qui en réunit plusieurs. »  
**Pièges :** Ne pas l’utiliser pour comparer des processeurs complets entre eux; ici, on compare leur organisation interne.  
**Mots de recherche :** une puce, plusieurs puces, puce unique, petites puces, chiplets, processeur modulaire  

<a id="cpu-005-contacts-pga-lga"></a>
## 005. Les contacts du processeur

<a href="../../domains/001-processeur/holograms/cpu-005-contacts-pga-lga.svg"><img src="thumbs/cpu-005-contacts-pga-lga.png" alt="Miniature — Les contacts du processeur" width="360"></a>

**ID :** `cpu-005-contacts-pga-lga`  
**C’est quoi :** Des contacts relient le processeur à son support; ils peuvent être des broches ou des surfaces plates.  
**Quand l’utiliser :** « Comment les contacts d’un processeur le relient-ils à la carte mère ? »  
**Pièges :** Ne pas l’utiliser pour les contacts d’une prise électrique ou d’un câble sans lien avec un processeur.  
**Mots de recherche :** contacts du processeur, broches, petites pastilles, connexion, support du processeur, PGA, LGA  

<a id="cpu-006-socket-detrompeur"></a>
## 006. Installer un processeur

<a href="../../domains/001-processeur/holograms/cpu-006-socket-detrompeur.svg"><img src="thumbs/cpu-006-socket-detrompeur.png" alt="Miniature — Installer un processeur" width="360"></a>

**ID :** `cpu-006-socket-detrompeur`  
**C’est quoi :** Le processeur s’aligne sur son support, puis un mécanisme le maintient en place.  
**Quand l’utiliser :** « Comment placer et verrouiller un processeur sur sa carte mère ? »  
**Pièges :** Ne pas l’utiliser pour installer une barrette mémoire, une carte graphique ou un autre composant.  
**Mots de recherche :** installer un processeur, placer le processeur, support, levier, verrouillage, repère d’angle, socket  

<a id="cpu-007-wafer-dies-rendement"></a>
## 007. Fabriquer et tester les puces

<a href="../../domains/001-processeur/holograms/cpu-007-wafer-dies-rendement.svg"><img src="thumbs/cpu-007-wafer-dies-rendement.png" alt="Miniature — Fabriquer et tester les puces" width="360"></a>

**ID :** `cpu-007-wafer-dies-rendement`  
**C’est quoi :** Une plaque de silicium est découpée en puces; chaque puce est ensuite testée et classée.  
**Quand l’utiliser :** « Comment les petites puces sont-elles découpées puis testées en usine ? »  
**Pièges :** Ne pas l’utiliser pour la fabrication d’un appareil complet ou le test d’un processeur déjà assemblé.  
**Mots de recherche :** fabrication de puces, plaque de silicium, découpe, test des puces, rendement, wafer, tri  

<a id="cpu-008-noeud-procede"></a>
## 008. La taille de fabrication des puces

<a href="../../domains/001-processeur/holograms/cpu-008-noeud-procede.svg"><img src="thumbs/cpu-008-noeud-procede.png" alt="Miniature — La taille de fabrication des puces" width="360"></a>

**ID :** `cpu-008-noeud-procede`  
**C’est quoi :** Le nombre de nanomètres désigne une génération de fabrication; il ne mesure pas une seule partie de la puce.  
**Quand l’utiliser :** « Que signifie la mention “3 nanomètres” dans le nom d’un processeur ? »  
**Pièges :** Ne pas l’utiliser pour une longueur ordinaire en nanomètres ou la taille physique du processeur.  
**Mots de recherche :** nanomètres, taille de fabrication, génération de puce, procédé de fabrication, nœud technologique, 3 nm  

<a id="cpu-009-binning"></a>
## 009. Classer les puces après les tests

<a href="../../domains/001-processeur/holograms/cpu-009-binning.svg"><img src="thumbs/cpu-009-binning.png" alt="Miniature — Classer les puces après les tests" width="360"></a>

**ID :** `cpu-009-binning`  
**C’est quoi :** Après fabrication, les puces sont testées et regroupées selon leur vitesse et les fonctions disponibles.  
**Quand l’utiliser :** « Pourquoi deux puces d’une même famille ne sont-elles pas toujours vendues à la même vitesse ? »  
**Pièges :** Ne pas l’utiliser pour comparer des processeurs avec un test de performance ordinaire, sans parler de leur tri après fabrication.  
**Mots de recherche :** tri des puces, classement, vitesse, fréquence, test en usine, binning, cœurs actifs  

<a id="cpu-010-histoire-moore"></a>
## 010. L’évolution des composants dans les puces

<a href="../../domains/001-processeur/holograms/cpu-010-histoire-moore.svg"><img src="thumbs/cpu-010-histoire-moore.png" alt="Miniature — L’évolution des composants dans les puces" width="360"></a>

**ID :** `cpu-010-histoire-moore`  
**C’est quoi :** Cette tendance historique décrit l’augmentation du nombre de minuscules éléments de calcul dans les puces.  
**Quand l’utiliser :** « Comment le nombre de composants dans les puces a-t-il évolué au fil du temps ? »  
**Pièges :** Ne pas l’utiliser pour toute croissance informatique ni présenter cette tendance passée comme une loi garantie pour l’avenir.  
**Mots de recherche :** loi de Moore, évolution des puces, transistors, nombre de composants, miniaturisation, histoire des processeurs  

<a id="cpu-011-cmos-porte-logique"></a>
## 011. Les transistors CMOS

<a href="../../domains/001-processeur/holograms/cpu-011-cmos-porte-logique.svg"><img src="thumbs/cpu-011-cmos-porte-logique.png" alt="Miniature — Les transistors CMOS" width="360"></a>

**ID :** `cpu-011-cmos-porte-logique`  
**C’est quoi :** Un transistor CMOS agit comme un interrupteur; deux transistors peuvent former une porte logique.  
**Quand l’utiliser :** « Pourquoi deux transistors peuvent-ils former un interrupteur logique ? »  
**Pièges :** Le schéma est un modèle simplifié : les détails varient selon l’architecture et le processeur.  
**Mots de recherche :** Les transistors CMOS, transistor CMOS inverseur pMOS nMOS logique  

<a id="cpu-012-topologie-package-coeurs"></a>
## 012. Cœurs et fils matériels

<a href="../../domains/001-processeur/holograms/cpu-012-topologie-package-coeurs.svg"><img src="thumbs/cpu-012-topologie-package-coeurs.png" alt="Miniature — Cœurs et fils matériels" width="360"></a>

**ID :** `cpu-012-topologie-package-coeurs`  
**C’est quoi :** Un processeur contient des cœurs physiques; chaque cœur peut exposer plusieurs threads matériels.  
**Quand l’utiliser :** « Que signifie avoir plusieurs cœurs et plusieurs processeurs logiques ? »  
**Pièges :** Le schéma est un modèle simplifié : les détails varient selon l’architecture et le processeur.  
**Mots de recherche :** Cœurs et fils matériels, package coeur physique thread SMT processeur logique  

<a id="cpu-013-alu-addition"></a>
## 013. Additionner dans le processeur

<a href="../../domains/001-processeur/holograms/cpu-013-alu-addition.svg"><img src="thumbs/cpu-013-alu-addition.png" alt="Miniature — Additionner dans le processeur" width="360"></a>

**ID :** `cpu-013-alu-addition`  
**C’est quoi :** L’ALU effectue des calculs entiers, comme une addition binaire.  
**Quand l’utiliser :** « Comment le processeur additionne-t-il deux nombres binaires ? »  
**Pièges :** Le schéma est un modèle simplifié : les détails varient selon l’architecture et le processeur.  
**Mots de recherche :** Additionner dans le processeur, ALU addition bits retenue resultat  

<a id="cpu-014-unite-controle"></a>
## 014. Commander les opérations

<a href="../../domains/001-processeur/holograms/cpu-014-unite-controle.svg"><img src="thumbs/cpu-014-unite-controle.png" alt="Miniature — Commander les opérations" width="360"></a>

**ID :** `cpu-014-unite-controle`  
**C’est quoi :** L’unité de contrôle lit une instruction et commande les opérations du cœur.  
**Quand l’utiliser :** « Comment une instruction commande-t-elle les autres blocs du processeur ? »  
**Pièges :** Le schéma est un modèle simplifié : les détails varient selon l’architecture et le processeur.  
**Mots de recherche :** Commander les opérations, unité contrôle decoder signaux chemin données RISC-V  

<a id="cpu-015-registres-generaux"></a>
## 015. Les registres du processeur

<a href="../../domains/001-processeur/holograms/cpu-015-registres-generaux.svg"><img src="thumbs/cpu-015-registres-generaux.png" alt="Miniature — Les registres du processeur" width="360"></a>

**ID :** `cpu-015-registres-generaux`  
**C’est quoi :** Les registres généraux gardent temporairement les valeurs utilisées par les instructions.  
**Quand l’utiliser :** « Où le processeur garde-t-il temporairement les valeurs qu’il utilise ? »  
**Pièges :** Le schéma est un modèle simplifié : les détails varient selon l’architecture et le processeur.  
**Mots de recherche :** Les registres du processeur, RISC-V registres généraux x0 x31 fichier registres  

<a id="cpu-016-registre-etat-drapeaux"></a>
## 016. Les indicateurs de résultat

<a href="../../domains/001-processeur/holograms/cpu-016-registre-etat-drapeaux.svg"><img src="thumbs/cpu-016-registre-etat-drapeaux.png" alt="Miniature — Les indicateurs de résultat" width="360"></a>

**ID :** `cpu-016-registre-etat-drapeaux`  
**C’est quoi :** Les drapeaux résument certains résultats d’opérations, par exemple zéro ou retenue.  
**Quand l’utiliser :** « À quoi servent les indicateurs zéro, retenue et signe ? »  
**Pièges :** Le schéma est un modèle simplifié : les détails varient selon l’architecture et le processeur.  
**Mots de recherche :** Les indicateurs de résultat, drapeaux x86, indicateurs du processeur, résultat signé  

<a id="cpu-017-compteur-programme"></a>
## 017. L’adresse de la prochaine instruction

<a href="../../domains/001-processeur/holograms/cpu-017-compteur-programme.svg"><img src="thumbs/cpu-017-compteur-programme.png" alt="Miniature — L’adresse de la prochaine instruction" width="360"></a>

**ID :** `cpu-017-compteur-programme`  
**C’est quoi :** Le compteur de programme indique l’adresse de la prochaine instruction à lire.  
**Quand l’utiliser :** « Comment le processeur sait-il quelle instruction lire ensuite ? »  
**Pièges :** Le schéma est un modèle simplifié : les détails varient selon l’architecture et le processeur.  
**Mots de recherche :** L’adresse de la prochaine instruction, program counter PC RISC-V fetch branchement saut  

<a id="cpu-018-unite-flottante"></a>
## 018. Calculer avec des nombres décimaux

<a href="../../domains/001-processeur/holograms/cpu-018-unite-flottante.svg"><img src="thumbs/cpu-018-unite-flottante.png" alt="Miniature — Calculer avec des nombres décimaux" width="360"></a>

**ID :** `cpu-018-unite-flottante`  
**C’est quoi :** Une unité flottante exécute des calculs sur des nombres décimaux codés en binaire.  
**Quand l’utiliser :** « Comment un processeur effectue-t-il des calculs sur des nombres décimaux ? »  
**Pièges :** Le schéma est un modèle simplifié : les détails varient selon l’architecture et le processeur.  
**Mots de recherche :** Calculer avec des nombres décimaux, FPU RISC-V extension F flottant IEEE 754 fcsr  

<a id="cpu-019-simd-lanes"></a>
## 019. Calculer sur plusieurs valeurs

<a href="../../domains/001-processeur/holograms/cpu-019-simd-lanes.svg"><img src="thumbs/cpu-019-simd-lanes.png" alt="Miniature — Calculer sur plusieurs valeurs" width="360"></a>

**ID :** `cpu-019-simd-lanes`  
**C’est quoi :** Le SIMD applique une même instruction à plusieurs valeurs en parallèle.  
**Quand l’utiliser :** « Comment une instruction peut-elle traiter plusieurs valeurs à la fois ? »  
**Pièges :** Le schéma est un modèle simplifié : les détails varient selon l’architecture et le processeur.  
**Mots de recherche :** Calculer sur plusieurs valeurs, SIMD instruction voies vectorielles  

<a id="cpu-020-unite-load-store"></a>
## 020. Lire et écrire en mémoire

<a href="../../domains/001-processeur/holograms/cpu-020-unite-load-store.svg"><img src="thumbs/cpu-020-unite-load-store.png" alt="Miniature — Lire et écrire en mémoire" width="360"></a>

**ID :** `cpu-020-unite-load-store`  
**C’est quoi :** L’unité load/store prépare les adresses et les échanges de données avec la mémoire.  
**Quand l’utiliser :** « Comment le processeur lit-il et écrit-il des données en mémoire ? »  
**Pièges :** Le schéma est un modèle simplifié : les détails varient selon l’architecture et le processeur.  
**Mots de recherche :** Lire et écrire en mémoire, LSU load store unité mémoire ports exécution  

<a id="cpu-021-recuperation-instruction"></a>
## 021. Lire une instruction

<a href="../../domains/001-processeur/holograms/cpu-021-recuperation-instruction.svg"><img src="thumbs/cpu-021-recuperation-instruction.png" alt="Miniature — Lire une instruction" width="360"></a>

**ID :** `cpu-021-recuperation-instruction`  
**C’est quoi :** Le processeur va chercher l’instruction située à l’adresse indiquée par le PC.  
**Quand l’utiliser :** « Que se passe-t-il quand le processeur va chercher une instruction ? »  
**Pièges :** Le schéma est un modèle simplifié : les détails varient selon l’architecture et le processeur.  
**Mots de recherche :** Lire une instruction, instruction fetch PC mémoire cache réponse  

<a id="cpu-022-decodage-microcode"></a>
## 022. Décoder les instructions

<a href="../../domains/001-processeur/holograms/cpu-022-decodage-microcode.svg"><img src="thumbs/cpu-022-decodage-microcode.png" alt="Miniature — Décoder les instructions" width="360"></a>

**ID :** `cpu-022-decodage-microcode`  
**C’est quoi :** Le décodeur interprète une instruction; certaines puces la transforment en petites opérations internes.  
**Quand l’utiliser :** « Comment le processeur interprète-t-il une instruction machine ? »  
**Pièges :** Le schéma est un modèle simplifié : les détails varient selon l’architecture et le processeur.  
**Mots de recherche :** Décoder les instructions, microcode décodeur instruction micro opérations uops x86  

<a id="cpu-023-format-instruction-binaire"></a>
## 023. Les parties d’une instruction

<a href="../../domains/001-processeur/holograms/cpu-023-format-instruction-binaire.svg"><img src="thumbs/cpu-023-format-instruction-binaire.png" alt="Miniature — Les parties d’une instruction" width="360"></a>

**ID :** `cpu-023-format-instruction-binaire`  
**C’est quoi :** Une instruction binaire est composée de champs qui indiquent l’opération et les registres concernés.  
**Quand l’utiliser :** « Quelles informations sont encodées dans une instruction ? »  
**Pièges :** Le schéma est un modèle simplifié : les détails varient selon l’architecture et le processeur.  
**Mots de recherche :** Les parties d’une instruction, champs d'instruction, format RISC-V R-type, opcode et registres  

<a id="cpu-024-cycle-instruction"></a>
## 024. Les étapes d’une instruction

<a href="../../domains/001-processeur/holograms/cpu-024-cycle-instruction.svg"><img src="thumbs/cpu-024-cycle-instruction.png" alt="Miniature — Les étapes d’une instruction" width="360"></a>

**ID :** `cpu-024-cycle-instruction`  
**C’est quoi :** Le processeur répète des étapes pour lire, interpréter et exécuter les instructions.  
**Quand l’utiliser :** « Quelles étapes une instruction traverse-t-elle dans le processeur ? »  
**Pièges :** Le schéma est un modèle simplifié : les détails varient selon l’architecture et le processeur.  
**Mots de recherche :** Les étapes d’une instruction, cycle d'instruction, boucle de traitement d'une instruction, fetch et exécution  

<a id="cpu-025-pipeline-isometrique"></a>
## 025. Le travail en pipeline

<a href="../../domains/001-processeur/holograms/cpu-025-pipeline-isometrique.svg"><img src="thumbs/cpu-025-pipeline-isometrique.png" alt="Miniature — Le travail en pipeline" width="360"></a>

**ID :** `cpu-025-pipeline-isometrique`  
**C’est quoi :** Un pipeline répartit le traitement des instructions en étapes qui peuvent se chevaucher.  
**Quand l’utiliser :** « Comment plusieurs instructions avancent-elles en même temps dans un pipeline ? »  
**Pièges :** Le schéma est un modèle simplifié : les détails varient selon l’architecture et le processeur.  
**Mots de recherche :** Le travail en pipeline, étapes du processeur, instructions en chaîne, travail du pipeline  

<a id="cpu-026-conflit-structurel"></a>
## 026. Une ressource déjà occupée

<a href="../../domains/001-processeur/holograms/cpu-026-conflit-structurel.svg"><img src="thumbs/cpu-026-conflit-structurel.png" alt="Miniature — Une ressource déjà occupée" width="360"></a>

**ID :** `cpu-026-conflit-structurel`  
**C’est quoi :** Un conflit survient lorsque plusieurs opérations demandent la même ressource au même moment.  
**Quand l’utiliser :** « Pourquoi une opération doit-elle parfois attendre une ressource occupée ? »  
**Pièges :** Le schéma est un modèle simplifié : les détails varient selon l’architecture et le processeur.  
**Mots de recherche :** Une ressource déjà occupée, ressource processeur occupée, deux requêtes simultanées, attente du pipeline  

<a id="cpu-027-dependances-donnees"></a>
## 027. Les liens entre instructions

<a href="../../domains/001-processeur/holograms/cpu-027-dependances-donnees.svg"><img src="thumbs/cpu-027-dependances-donnees.png" alt="Miniature — Les liens entre instructions" width="360"></a>

**ID :** `cpu-027-dependances-donnees`  
**C’est quoi :** Les dépendances décrivent les relations entre les valeurs lues et écrites par des instructions.  
**Quand l’utiliser :** « Pourquoi une instruction doit-elle attendre le résultat d’une autre ? »  
**Pièges :** Le schéma est un modèle simplifié : les détails varient selon l’architecture et le processeur.  
**Mots de recherche :** Les liens entre instructions, RAW WAR WAW dépendance données registre pipeline  

<a id="cpu-028-forwarding-bulle"></a>
## 028. Transmettre un résultat plus vite

<a href="../../domains/001-processeur/holograms/cpu-028-forwarding-bulle.svg"><img src="thumbs/cpu-028-forwarding-bulle.png" alt="Miniature — Transmettre un résultat plus vite" width="360"></a>

**ID :** `cpu-028-forwarding-bulle`  
**C’est quoi :** Le transfert direct envoie un résultat vers l’opération suivante sans attendre son retour au registre.  
**Quand l’utiliser :** « Comment le processeur évite-t-il d’attendre un résultat déjà calculé ? »  
**Pièges :** Le schéma est un modèle simplifié : les détails varient selon l’architecture et le processeur.  
**Mots de recherche :** Transmettre un résultat plus vite, forwarding bypass pipeline bulle load-use hazard  

<a id="cpu-029-branch-prediction"></a>
## 029. Prévoir un branchement

<a href="../../domains/001-processeur/holograms/cpu-029-branch-prediction.svg"><img src="thumbs/cpu-029-branch-prediction.png" alt="Miniature — Prévoir un branchement" width="360"></a>

**ID :** `cpu-029-branch-prediction`  
**C’est quoi :** Le processeur prédit le chemin d’un branchement pour continuer à travailler sans attendre.  
**Quand l’utiliser :** « Pourquoi le processeur prédit-il le résultat d’un branchement ? »  
**Pièges :** Le schéma est un modèle simplifié : les détails varient selon l’architecture et le processeur.  
**Mots de recherche :** Prévoir un branchement, prediction branchement BTB  

<a id="cpu-030-speculation-retour-arriere"></a>
## 030. Annuler une mauvaise prédiction

<a href="../../domains/001-processeur/holograms/cpu-030-speculation-retour-arriere.svg"><img src="thumbs/cpu-030-speculation-retour-arriere.png" alt="Miniature — Annuler une mauvaise prédiction" width="360"></a>

**ID :** `cpu-030-speculation-retour-arriere`  
**C’est quoi :** Le processeur avance sur une voie probable puis annule les opérations provisoires si la prédiction est fausse.  
**Quand l’utiliser :** « Que fait le processeur après une mauvaise prédiction ? »  
**Pièges :** Le schéma est un modèle simplifié : les détails varient selon l’architecture et le processeur.  
**Mots de recherche :** Annuler une mauvaise prédiction, spéculation branchement mauvaise prédiction squash rollback retirement  

<a id="cpu-031-cache-l1-instructions"></a>
## 031. Le cache des instructions

<a href="../../domains/001-processeur/holograms/cpu-031-cache-l1-instructions.svg"><img src="thumbs/cpu-031-cache-l1-instructions.png" alt="Miniature — Le cache des instructions" width="360"></a>

**ID :** `cpu-031-cache-l1-instructions`  
**C’est quoi :** Le cache d’instructions garde près du cœur des instructions récemment utilisées.  
**Quand l’utiliser :** « À quoi sert un cache d’instructions ? »  
**Pièges :** Le schéma est un modèle simplifié : les détails varient selon l’architecture et le processeur.  
**Mots de recherche :** Le cache des instructions, instruction cache L1 I-cache fetch hit miss instructions  

<a id="cpu-032-l1-data-cache"></a>
## 032. Le cache des données

<a href="../../domains/001-processeur/holograms/cpu-032-l1-data-cache.svg"><img src="thumbs/cpu-032-l1-data-cache.png" alt="Miniature — Le cache des données" width="360"></a>

**ID :** `cpu-032-l1-data-cache`  
**C’est quoi :** Le cache L1 de données garde près du cœur des valeurs récemment lues ou écrites.  
**Quand l’utiliser :** « Comment le processeur retrouve-t-il rapidement une donnée récente ? »  
**Pièges :** Le schéma est un modèle simplifié : les détails varient selon l’architecture et le processeur.  
**Mots de recherche :** Le cache des données, cache L1 donnees hit ligne  

<a id="cpu-033-cache-l2"></a>
## 033. Le cache L2

<a href="../../domains/001-processeur/holograms/cpu-033-cache-l2.svg"><img src="thumbs/cpu-033-cache-l2.png" alt="Miniature — Le cache L2" width="360"></a>

**ID :** `cpu-033-cache-l2`  
**C’est quoi :** Le cache L2 sert de mémoire intermédiaire entre le cache L1 et les niveaux plus éloignés.  
**Quand l’utiliser :** « Que se passe-t-il quand une donnée manque dans le cache L1 ? »  
**Pièges :** Le schéma est un modèle simplifié : les détails varient selon l’architecture et le processeur.  
**Mots de recherche :** Le cache L2, cache L2 niveau intermédiaire miss hiérarchie mémoire  

<a id="cpu-034-cache-l3-llc-partage"></a>
## 034. Le cache partagé L3

<a href="../../domains/001-processeur/holograms/cpu-034-cache-l3-llc-partage.svg"><img src="thumbs/cpu-034-cache-l3-llc-partage.png" alt="Miniature — Le cache partagé L3" width="360"></a>

**ID :** `cpu-034-cache-l3-llc-partage`  
**C’est quoi :** Le cache L3, souvent partagé, conserve des données à proximité de plusieurs cœurs.  
**Quand l’utiliser :** « Comment un cache partagé peut-il servir plusieurs cœurs ? »  
**Pièges :** Le schéma est un modèle simplifié : les détails varient selon l’architecture et le processeur.  
**Mots de recherche :** Le cache partagé L3, cache L3 LLC partagé cœurs mémoire hiérarchie  

<a id="cpu-035-cache-miss-isometrique"></a>
## 035. Chercher une donnée absente du cache

<a href="../../domains/001-processeur/holograms/cpu-035-cache-miss-isometrique.svg"><img src="thumbs/cpu-035-cache-miss-isometrique.png" alt="Miniature — Chercher une donnée absente du cache" width="360"></a>

**ID :** `cpu-035-cache-miss-isometrique`  
**C’est quoi :** Lors d’un défaut de cache, le processeur cherche la donnée dans des niveaux de mémoire plus éloignés.  
**Quand l’utiliser :** « Où le processeur cherche-t-il une donnée absente du cache ? »  
**Pièges :** Le schéma est un modèle simplifié : les détails varient selon l’architecture et le processeur.  
**Mots de recherche :** Chercher une donnée absente du cache, donnée absente du cache, recherche dans la mémoire, cache introuvable  

<a id="cpu-036-ligne-cache-localite"></a>
## 036. Les blocs du cache

<a href="../../domains/001-processeur/holograms/cpu-036-ligne-cache-localite.svg"><img src="thumbs/cpu-036-ligne-cache-localite.png" alt="Miniature — Les blocs du cache" width="360"></a>

**ID :** `cpu-036-ligne-cache-localite`  
**C’est quoi :** Une ligne de cache est un bloc de données transféré ensemble depuis la mémoire.  
**Quand l’utiliser :** « Pourquoi les caches transfèrent-ils des blocs de données voisins ? »  
**Pièges :** Le schéma est un modèle simplifié : les détails varient selon l’architecture et le processeur.  
**Mots de recherche :** Les blocs du cache, ligne de cache, mots voisins en mémoire, localité des données  

<a id="cpu-037-ensembles-voies-tags"></a>
## 037. Organiser un cache en ensembles

<a href="../../domains/001-processeur/holograms/cpu-037-ensembles-voies-tags.svg"><img src="thumbs/cpu-037-ensembles-voies-tags.png" alt="Miniature — Organiser un cache en ensembles" width="360"></a>

**ID :** `cpu-037-ensembles-voies-tags`  
**C’est quoi :** Un cache associatif répartit les données en ensembles et compare plusieurs étiquettes.  
**Quand l’utiliser :** « Comment un cache choisit-il l’endroit où ranger une donnée ? »  
**Pièges :** Le schéma est un modèle simplifié : les détails varient selon l’architecture et le processeur.  
**Mots de recherche :** Organiser un cache en ensembles, cache set associative ensembles voies tags index offset  

<a id="cpu-038-succes-defaut-latence"></a>
## 038. Cache rapide ou recherche longue

<a href="../../domains/001-processeur/holograms/cpu-038-succes-defaut-latence.svg"><img src="thumbs/cpu-038-succes-defaut-latence.png" alt="Miniature — Cache rapide ou recherche longue" width="360"></a>

**ID :** `cpu-038-succes-defaut-latence`  
**C’est quoi :** Un succès de cache fournit vite la donnée; un défaut oblige à la chercher plus loin.  
**Quand l’utiliser :** « Pourquoi un défaut de cache prend-il plus de temps qu’un succès ? »  
**Pièges :** Le schéma est un modèle simplifié : les détails varient selon l’architecture et le processeur.  
**Mots de recherche :** Cache rapide ou recherche longue, cache hit miss succès défaut latence mémoire  

<a id="cpu-039-mesi-coherence"></a>
## 039. Garder les caches cohérents

<a href="../../domains/001-processeur/holograms/cpu-039-mesi-coherence.svg"><img src="thumbs/cpu-039-mesi-coherence.png" alt="Miniature — Garder les caches cohérents" width="360"></a>

**ID :** `cpu-039-mesi-coherence`  
**C’est quoi :** MESI décrit l’état des copies d’une même ligne de cache entre plusieurs cœurs.  
**Quand l’utiliser :** « Comment plusieurs cœurs gardent-ils leurs copies de données cohérentes ? »  
**Pièges :** Le schéma est un modèle simplifié : les détails varient selon l’architecture et le processeur.  
**Mots de recherche :** Garder les caches cohérents, MESI Modified Exclusive Shared Invalid  

<a id="cpu-040-tlb-traduction-adresse"></a>
## 040. Traduire les adresses avec le TLB

<a href="../../domains/001-processeur/holograms/cpu-040-tlb-traduction-adresse.svg"><img src="thumbs/cpu-040-tlb-traduction-adresse.png" alt="Miniature — Traduire les adresses avec le TLB" width="360"></a>

**ID :** `cpu-040-tlb-traduction-adresse`  
**C’est quoi :** Le TLB garde des traductions récentes entre adresses virtuelles et adresses physiques.  
**Quand l’utiliser :** « Comment le processeur traduit-il une adresse virtuelle ? »  
**Pièges :** Le schéma est un modèle simplifié : les détails varient selon l’architecture et le processeur.  
**Mots de recherche :** Traduire les adresses avec le TLB, TLB · adresse virtuelle · table de pages · cadre physique  

<a id="cpu-041-travail-parallele-coeurs"></a>
## 041. Partager le travail entre cœurs

<a href="../../domains/001-processeur/holograms/cpu-041-travail-parallele-coeurs.svg"><img src="thumbs/cpu-041-travail-parallele-coeurs.png" alt="Miniature — Partager le travail entre cœurs" width="360"></a>

**ID :** `cpu-041-travail-parallele-coeurs`  
**C’est quoi :** Plusieurs cœurs peuvent exécuter différentes parties d’un travail en parallèle.  
**Quand l’utiliser :** « Comment répartir un travail sur plusieurs cœurs ? »  
**Pièges :** Les fonctions et leur disponibilité varient selon le modèle, l’architecture et le système utilisé.  
**Mots de recherche :** Partager le travail entre cœurs, Travail · threads · cœurs · synchronisation  

<a id="cpu-042-smt-threads"></a>
## 042. Plusieurs fils sur un cœur

<a href="../../domains/001-processeur/holograms/cpu-042-smt-threads.svg"><img src="thumbs/cpu-042-smt-threads.png" alt="Miniature — Plusieurs fils sur un cœur" width="360"></a>

**ID :** `cpu-042-smt-threads`  
**C’est quoi :** Le SMT permet à un cœur physique de faire avancer plusieurs fils d’exécution en partageant ses ressources.  
**Quand l’utiliser :** « Comment deux fils peuvent-ils partager un même cœur ? »  
**Pièges :** Les fonctions et leur disponibilité varient selon le modèle, l’architecture et le système utilisé.  
**Mots de recherche :** Plusieurs fils sur un cœur, SMT threads coeur ressources partagees  

<a id="cpu-043-coeurs-performance-efficacite"></a>
## 043. Cœurs rapides et cœurs économes

<a href="../../domains/001-processeur/holograms/cpu-043-coeurs-performance-efficacite.svg"><img src="thumbs/cpu-043-coeurs-performance-efficacite.png" alt="Miniature — Cœurs rapides et cœurs économes" width="360"></a>

**ID :** `cpu-043-coeurs-performance-efficacite`  
**C’est quoi :** Certains processeurs combinent des cœurs rapides et des cœurs plus économes en énergie.  
**Quand l’utiliser :** « Pourquoi certains processeurs combinent-ils des cœurs rapides et économes ? »  
**Pièges :** Les fonctions et leur disponibilité varient selon le modèle, l’architecture et le système utilisé.  
**Mots de recherche :** Cœurs rapides et cœurs économes, cœur rapide, cœur économe, charge du processeur  

<a id="cpu-044-topologie-coeurs-clusters"></a>
## 044. Regrouper les cœurs

<a href="../../domains/001-processeur/holograms/cpu-044-topologie-coeurs-clusters.svg"><img src="thumbs/cpu-044-topologie-coeurs-clusters.png" alt="Miniature — Regrouper les cœurs" width="360"></a>

**ID :** `cpu-044-topologie-coeurs-clusters`  
**C’est quoi :** Les cœurs peuvent être regroupés en clusters qui partagent certaines connexions ou mémoires.  
**Quand l’utiliser :** « Comment les cœurs sont-ils regroupés dans une puce ? »  
**Pièges :** Les fonctions et leur disponibilité varient selon le modèle, l’architecture et le système utilisé.  
**Mots de recherche :** Regrouper les cœurs, Cœurs · clusters · interconnexion · partage  

<a id="cpu-045-ordonnanceur-migration-thread"></a>
## 045. Choisir quel fil exécuter

<a href="../../domains/001-processeur/holograms/cpu-045-ordonnanceur-migration-thread.svg"><img src="thumbs/cpu-045-ordonnanceur-migration-thread.png" alt="Miniature — Choisir quel fil exécuter" width="360"></a>

**ID :** `cpu-045-ordonnanceur-migration-thread`  
**C’est quoi :** L’ordonnanceur choisit quel fil exécuter et peut le déplacer vers un autre processeur.  
**Quand l’utiliser :** « Comment le système choisit-il quel fil exécuter ? »  
**Pièges :** Les fonctions et leur disponibilité varient selon le modèle, l’architecture et le système utilisé.  
**Mots de recherche :** Choisir quel fil exécuter, File · choix · migration · CPU autorisé  

<a id="cpu-046-affinite-cpu-cpuset"></a>
## 046. Limiter les cœurs autorisés

<a href="../../domains/001-processeur/holograms/cpu-046-affinite-cpu-cpuset.svg"><img src="thumbs/cpu-046-affinite-cpu-cpuset.png" alt="Miniature — Limiter les cœurs autorisés" width="360"></a>

**ID :** `cpu-046-affinite-cpu-cpuset`  
**C’est quoi :** L’affinité limite les cœurs sur lesquels un fil est autorisé à s’exécuter.  
**Quand l’utiliser :** « Comment limiter un fil à certains cœurs ? »  
**Pièges :** Les fonctions et leur disponibilité varient selon le modèle, l’architecture et le système utilisé.  
**Mots de recherche :** Limiter les cœurs autorisés, thread autorisé, masque processeur, cœurs disponibles  

<a id="cpu-047-changement-contexte"></a>
## 047. Passer d’un fil à un autre

<a href="../../domains/001-processeur/holograms/cpu-047-changement-contexte.svg"><img src="thumbs/cpu-047-changement-contexte.png" alt="Miniature — Passer d’un fil à un autre" width="360"></a>

**ID :** `cpu-047-changement-contexte`  
**C’est quoi :** Un changement de contexte suspend un fil et restaure l’état d’un autre.  
**Quand l’utiliser :** « Que doit sauvegarder le système quand il change de fil ? »  
**Pièges :** Les fonctions et leur disponibilité varient selon le modèle, l’architecture et le système utilisé.  
**Mots de recherche :** Passer d’un fil à un autre, Sauvegarder · choisir · restaurer · reprendre  

<a id="cpu-048-interruptions-exceptions-traps"></a>
## 048. Réagir aux interruptions et exceptions

<a href="../../domains/001-processeur/holograms/cpu-048-interruptions-exceptions-traps.svg"><img src="thumbs/cpu-048-interruptions-exceptions-traps.png" alt="Miniature — Réagir aux interruptions et exceptions" width="360"></a>

**ID :** `cpu-048-interruptions-exceptions-traps`  
**C’est quoi :** Une interruption ou une exception détourne le processeur vers un gestionnaire adapté.  
**Quand l’utiliser :** « Quelle différence entre une interruption et une exception ? »  
**Pièges :** Les fonctions et leur disponibilité varient selon le modèle, l’architecture et le système utilisé.  
**Mots de recherche :** Réagir aux interruptions et exceptions, interruption processeur, exception synchrone, gestionnaire de traps  

<a id="cpu-049-atomiques-barrieres-memoire"></a>
## 049. Mise à jour atomique et ordre mémoire

<a href="../../domains/001-processeur/holograms/cpu-049-atomiques-barrieres-memoire.svg"><img src="thumbs/cpu-049-atomiques-barrieres-memoire.png" alt="Miniature — Mise à jour atomique et ordre mémoire" width="360"></a>

**ID :** `cpu-049-atomiques-barrieres-memoire`  
**C’est quoi :** Une opération atomique évite une mise à jour partielle; une barrière règle l’ordre des accès mémoire.  
**Quand l’utiliser :** « Quelle différence entre une opération atomique et une barrière mémoire ? »  
**Pièges :** Les fonctions et leur disponibilité varient selon le modèle, l’architecture et le système utilisé.  
**Mots de recherche :** Mise à jour atomique et ordre mémoire, opération atomique, barrière mémoire, ordre des accès mémoire  

<a id="cpu-050-numa-sockets-memoire"></a>
## 050. Processeurs et mémoire éloignée

<a href="../../domains/001-processeur/holograms/cpu-050-numa-sockets-memoire.svg"><img src="thumbs/cpu-050-numa-sockets-memoire.png" alt="Miniature — Processeurs et mémoire éloignée" width="360"></a>

**ID :** `cpu-050-numa-sockets-memoire`  
**C’est quoi :** Dans un système NUMA, le temps d’accès dépend notamment de la proximité entre processeur et mémoire.  
**Quand l’utiliser :** « Pourquoi la mémoire proche d’un processeur est-elle parfois plus rapide ? »  
**Pièges :** Les fonctions et leur disponibilité varient selon le modèle, l’architecture et le système utilisé.  
**Mots de recherche :** Processeurs et mémoire éloignée, Nœud local · lien distant · mémoire  

<a id="cpu-051-isa-microarchitecture"></a>
## 051. Instructions et organisation interne

<a href="../../domains/001-processeur/holograms/cpu-051-isa-microarchitecture.svg"><img src="thumbs/cpu-051-isa-microarchitecture.png" alt="Miniature — Instructions et organisation interne" width="360"></a>

**ID :** `cpu-051-isa-microarchitecture`  
**C’est quoi :** L’ISA décrit les instructions visibles par les logiciels; la microarchitecture explique comment la puce les réalise.  
**Quand l’utiliser :** « Quelle différence entre les instructions d’un processeur et sa conception interne ? »  
**Pièges :** Les fonctions et leur disponibilité varient selon le modèle, l’architecture et le système utilisé.  
**Mots de recherche :** Instructions et organisation interne, ISA · registres · décodage · unités d'exécution  

<a id="cpu-052-modes-x86"></a>
## 052. Les modes des processeurs x86

<a href="../../domains/001-processeur/holograms/cpu-052-modes-x86.svg"><img src="thumbs/cpu-052-modes-x86.png" alt="Miniature — Les modes des processeurs x86" width="360"></a>

**ID :** `cpu-052-modes-x86`  
**C’est quoi :** Les modes x86 déterminent le contexte d’exécution et les instructions disponibles.  
**Quand l’utiliser :** « Que signifient les modes 32 bits et 64 bits sur x86 ? »  
**Pièges :** Les fonctions et leur disponibilité varient selon le modèle, l’architecture et le système utilisé.  
**Mots de recherche :** Les modes des processeurs x86, mode x86 64 bits, compatibilité 32 bits, mode legacy  

<a id="cpu-053-arm-aarch64"></a>
## 053. Les états des processeurs Arm

<a href="../../domains/001-processeur/holograms/cpu-053-arm-aarch64.svg"><img src="thumbs/cpu-053-arm-aarch64.png" alt="Miniature — Les états des processeurs Arm" width="360"></a>

**ID :** `cpu-053-arm-aarch64`  
**C’est quoi :** Arm utilise différents états et jeux d’instructions, dont AArch64 et AArch32.  
**Quand l’utiliser :** « Quelle différence entre AArch64 et AArch32 ? »  
**Pièges :** Les fonctions et leur disponibilité varient selon le modèle, l’architecture et le système utilisé.  
**Mots de recherche :** Les états des processeurs Arm, état AArch64, jeu A64, état AArch32  

<a id="cpu-054-riscv-base-extensions"></a>
## 054. La base et les options RISC-V

<a href="../../domains/001-processeur/holograms/cpu-054-riscv-base-extensions.svg"><img src="thumbs/cpu-054-riscv-base-extensions.png" alt="Miniature — La base et les options RISC-V" width="360"></a>

**ID :** `cpu-054-riscv-base-extensions`  
**C’est quoi :** RISC-V associe une base d’instructions à des extensions optionnelles.  
**Quand l’utiliser :** « Comment les extensions s’ajoutent-elles à une base RISC-V ? »  
**Pièges :** Les fonctions et leur disponibilité varient selon le modèle, l’architecture et le système utilisé.  
**Mots de recherche :** La base et les options RISC-V, RISC-V · base entière · M · A · F · D · V  

<a id="cpu-055-risc-cisc"></a>
## 055. RISC et CISC : quelles différences ?

<a href="../../domains/001-processeur/holograms/cpu-055-risc-cisc.svg"><img src="thumbs/cpu-055-risc-cisc.png" alt="Miniature — RISC et CISC : quelles différences ?" width="360"></a>

**ID :** `cpu-055-risc-cisc`  
**C’est quoi :** RISC et CISC désignent des styles d’instructions; ces étiquettes ne suffisent pas à comparer la vitesse.  
**Quand l’utiliser :** « RISC est-il toujours plus rapide que CISC ? »  
**Pièges :** Les fonctions et leur disponibilité varient selon le modèle, l’architecture et le système utilisé.  
**Mots de recherche :** RISC et CISC : quelles différences ?, RISC · CISC · encodage · décodage · nuance  

<a id="cpu-056-extensions-vectorielles"></a>
## 056. Les extensions vectorielles

<a href="../../domains/001-processeur/holograms/cpu-056-extensions-vectorielles.svg"><img src="thumbs/cpu-056-extensions-vectorielles.png" alt="Miniature — Les extensions vectorielles" width="360"></a>

**ID :** `cpu-056-extensions-vectorielles`  
**C’est quoi :** AVX, NEON et SVE sont des extensions qui traitent plusieurs valeurs à la fois.  
**Quand l’utiliser :** « Que changent les extensions AVX, NEON et SVE ? »  
**Pièges :** Les fonctions et leur disponibilité varient selon le modèle, l’architecture et le système utilisé.  
**Mots de recherche :** Les extensions vectorielles, AVX · NEON · SVE · SIMD · voies  

<a id="cpu-057-intel-core-amd-ryzen"></a>
## 057. Les familles Intel Core et AMD Ryzen

<a href="../../domains/001-processeur/holograms/cpu-057-intel-core-amd-ryzen.svg"><img src="thumbs/cpu-057-intel-core-amd-ryzen.png" alt="Miniature — Les familles Intel Core et AMD Ryzen" width="360"></a>

**ID :** `cpu-057-intel-core-amd-ryzen`  
**C’est quoi :** Intel Core et AMD Ryzen sont des familles de processeurs déclinées en plusieurs modèles.  
**Quand l’utiliser :** « Comment comparer les familles Intel Core et AMD Ryzen ? »  
**Pièges :** Les fonctions et leur disponibilité varient selon le modèle, l’architecture et le système utilisé.  
**Mots de recherche :** Les familles Intel Core et AMD Ryzen, processeur Intel Core, processeur AMD Ryzen, familles x86  

<a id="cpu-058-apple-silicon-soc"></a>
## 058. Les puces Apple Silicon

<a href="../../domains/001-processeur/holograms/cpu-058-apple-silicon-soc.svg"><img src="thumbs/cpu-058-apple-silicon-soc.png" alt="Miniature — Les puces Apple Silicon" width="360"></a>

**ID :** `cpu-058-apple-silicon-soc`  
**C’est quoi :** Apple Silicon désigne des puces qui réunissent le processeur et d’autres blocs dans un même système sur puce.  
**Quand l’utiliser :** « Quels blocs peut réunir une puce Apple Silicon ? »  
**Pièges :** Les fonctions et leur disponibilité varient selon le modèle, l’architecture et le système utilisé.  
**Mots de recherche :** Les puces Apple Silicon, Apple silicon · SoC · performance · efficacité · mémoire  

<a id="cpu-059-snapdragon-soc-mobile"></a>
## 059. Les puces Snapdragon

<a href="../../domains/001-processeur/holograms/cpu-059-snapdragon-soc-mobile.svg"><img src="thumbs/cpu-059-snapdragon-soc-mobile.png" alt="Miniature — Les puces Snapdragon" width="360"></a>

**ID :** `cpu-059-snapdragon-soc-mobile`  
**C’est quoi :** Un SoC mobile peut intégrer le CPU, le GPU et des blocs spécialisés dans une seule puce.  
**Quand l’utiliser :** « Quels composants peut réunir un SoC Snapdragon ? »  
**Pièges :** Les fonctions et leur disponibilité varient selon le modèle, l’architecture et le système utilisé.  
**Mots de recherche :** Les puces Snapdragon, Snapdragon · CPU · GPU · DSP · ISP · modem  

<a id="cpu-060-extensions-virtualisation"></a>
## 060. Faire tourner des machines virtuelles

<a href="../../domains/001-processeur/holograms/cpu-060-extensions-virtualisation.svg"><img src="thumbs/cpu-060-extensions-virtualisation.png" alt="Miniature — Faire tourner des machines virtuelles" width="360"></a>

**ID :** `cpu-060-extensions-virtualisation`  
**C’est quoi :** Les extensions de virtualisation aident un hyperviseur à faire fonctionner des machines virtuelles.  
**Quand l’utiliser :** « Comment un processeur aide-t-il à exécuter une machine virtuelle ? »  
**Pièges :** Les fonctions et leur disponibilité varient selon le modèle, l’architecture et le système utilisé.  
**Mots de recherche :** Faire tourner des machines virtuelles, VMX · SVM · EL2 · invité · hyperviseur  

<a id="cpu-061-bus-address-data-control"></a>
## 061. Les chemins des données et des commandes

<a href="../../domains/001-processeur/holograms/cpu-061-bus-address-data-control.svg"><img src="thumbs/cpu-061-bus-address-data-control.png" alt="Miniature — Les chemins des données et des commandes" width="360"></a>

**ID :** `cpu-061-bus-address-data-control`  
**C’est quoi :** Les bus transportent les données, les adresses ou les signaux de commande entre composants.  
**Quand l’utiliser :** « Que transportent les bus de données, d’adresses et de contrôle ? »  
**Pièges :** La connexion ou la compatibilité dépend de la plateforme et du modèle exact des composants.  
**Mots de recherche :** Les chemins des données et des commandes, bus de données adresse contrôle lecture écriture  

<a id="cpu-062-ring-mesh-fabric"></a>
## 062. Relier les blocs du processeur

<a href="../../domains/001-processeur/holograms/cpu-062-ring-mesh-fabric.svg"><img src="thumbs/cpu-062-ring-mesh-fabric.png" alt="Miniature — Relier les blocs du processeur" width="360"></a>

**ID :** `cpu-062-ring-mesh-fabric`  
**C’est quoi :** Un anneau, un maillage ou un fabric relie les cœurs et les blocs d’un processeur.  
**Quand l’utiliser :** « Comment les cœurs communiquent-ils dans un processeur ? »  
**Pièges :** La connexion ou la compatibilité dépend de la plateforme et du modèle exact des composants.  
**Mots de recherche :** Relier les blocs du processeur, interconnexion anneau mesh réseau sur puce  

<a id="cpu-063-pcie-cpu-lanes"></a>
## 063. Relier les cartes en PCIe

<a href="../../domains/001-processeur/holograms/cpu-063-pcie-cpu-lanes.svg"><img src="thumbs/cpu-063-pcie-cpu-lanes.png" alt="Miniature — Relier les cartes en PCIe" width="360"></a>

**ID :** `cpu-063-pcie-cpu-lanes`  
**C’est quoi :** Les lignes PCIe relient le processeur à des périphériques comme un GPU ou un SSD.  
**Quand l’utiliser :** « Comment une carte graphique se relie-t-elle au processeur ? »  
**Pièges :** La connexion ou la compatibilité dépend de la plateforme et du modèle exact des composants.  
**Mots de recherche :** Relier les cartes en PCIe, lignes PCIe processeur GPU SSD NVMe  

<a id="cpu-064-memory-channels"></a>
## 064. Relier le processeur à la mémoire

<a href="../../domains/001-processeur/holograms/cpu-064-memory-channels.svg"><img src="thumbs/cpu-064-memory-channels.png" alt="Miniature — Relier le processeur à la mémoire" width="360"></a>

**ID :** `cpu-064-memory-channels`  
**C’est quoi :** Le contrôleur mémoire échange des données avec la mémoire vive par un ou plusieurs canaux.  
**Quand l’utiliser :** « Comment le processeur échange-t-il des données avec la RAM ? »  
**Pièges :** La connexion ou la compatibilité dépend de la plateforme et du modèle exact des composants.  
**Mots de recherche :** Relier le processeur à la mémoire, controleur memoire canaux DDR DIMM  

<a id="cpu-065-cpu-chipset-link"></a>
## 065. Relier le processeur au chipset

<a href="../../domains/001-processeur/holograms/cpu-065-cpu-chipset-link.svg"><img src="thumbs/cpu-065-cpu-chipset-link.png" alt="Miniature — Relier le processeur au chipset" width="360"></a>

**ID :** `cpu-065-cpu-chipset-link`  
**C’est quoi :** Sur certaines cartes, une liaison relie directement le processeur au chipset.  
**Quand l’utiliser :** « À quoi sert la liaison entre processeur et chipset ? »  
**Pièges :** La connexion ou la compatibilité dépend de la plateforme et du modèle exact des composants.  
**Mots de recherche :** Relier le processeur au chipset, liaison CPU chipset DMI PCH  

<a id="cpu-066-integrated-discrete-gpu"></a>
## 066. GPU intégré ou carte graphique

<a href="../../domains/001-processeur/holograms/cpu-066-integrated-discrete-gpu.svg"><img src="thumbs/cpu-066-integrated-discrete-gpu.png" alt="Miniature — GPU intégré ou carte graphique" width="360"></a>

**ID :** `cpu-066-integrated-discrete-gpu`  
**C’est quoi :** Un GPU intégré partage généralement la mémoire du système; une carte graphique séparée a souvent sa propre mémoire.  
**Quand l’utiliser :** « Quelle différence entre un GPU intégré et une carte graphique ? »  
**Pièges :** La connexion ou la compatibilité dépend de la plateforme et du modèle exact des composants.  
**Mots de recherche :** GPU intégré ou carte graphique, GPU intégré carte graphique mémoire partagée VRAM  

<a id="cpu-067-nvme-dma"></a>
## 067. Transférer les données d’un SSD

<a href="../../domains/001-processeur/holograms/cpu-067-nvme-dma.svg"><img src="thumbs/cpu-067-nvme-dma.png" alt="Miniature — Transférer les données d’un SSD" width="360"></a>

**ID :** `cpu-067-nvme-dma`  
**C’est quoi :** Le contrôleur NVMe peut transférer des données entre un SSD et la mémoire sans faire copier chaque octet par le CPU.  
**Quand l’utiliser :** « Comment un SSD NVMe transfère-t-il des données vers la mémoire ? »  
**Pièges :** La connexion ou la compatibilité dépend de la plateforme et du modèle exact des composants.  
**Mots de recherche :** Transférer les données d’un SSD, NVMe SSD DMA transfert direct mémoire commande lecture écriture  

<a id="cpu-068-socket-chipset-bios"></a>
## 068. Vérifier la compatibilité du processeur

<a href="../../domains/001-processeur/holograms/cpu-068-socket-chipset-bios.svg"><img src="thumbs/cpu-068-socket-chipset-bios.png" alt="Miniature — Vérifier la compatibilité du processeur" width="360"></a>

**ID :** `cpu-068-socket-chipset-bios`  
**C’est quoi :** La compatibilité d’un processeur dépend du socket, de la carte mère et de la version du BIOS.  
**Quand l’utiliser :** « Quels éléments vérifier avant d’acheter un processeur pour une carte mère ? »  
**Pièges :** La connexion ou la compatibilité dépend de la plateforme et du modèle exact des composants.  
**Mots de recherche :** Vérifier la compatibilité du processeur, compatibilité processeur carte mère socket chipset BIOS support CPU  

<a id="cpu-069-vrm-eps-power"></a>
## 069. Alimenter le processeur

<a href="../../domains/001-processeur/holograms/cpu-069-vrm-eps-power.svg"><img src="thumbs/cpu-069-vrm-eps-power.png" alt="Miniature — Alimenter le processeur" width="360"></a>

**ID :** `cpu-069-vrm-eps-power`  
**C’est quoi :** Le VRM convertit l’alimentation de la carte mère en tensions adaptées au processeur.  
**Quand l’utiliser :** « Comment la carte mère fournit-elle la bonne tension au processeur ? »  
**Pièges :** La connexion ou la compatibilité dépend de la plateforme et du modèle exact des composants.  
**Mots de recherche :** Alimenter le processeur, alimentation processeur VRM EPS connecteur régulateur tension  

<a id="cpu-070-reset-vector-post"></a>
## 070. Les premières étapes du démarrage

<a href="../../domains/001-processeur/holograms/cpu-070-reset-vector-post.svg"><img src="thumbs/cpu-070-reset-vector-post.png" alt="Miniature — Les premières étapes du démarrage" width="360"></a>

**ID :** `cpu-070-reset-vector-post`  
**C’est quoi :** Au démarrage, le processeur exécute d’abord le firmware avant de lancer le système.  
**Quand l’utiliser :** « Que fait le processeur juste après la mise sous tension ? »  
**Pièges :** La connexion ou la compatibilité dépend de la plateforme et du modèle exact des composants.  
**Mots de recherche :** Les premières étapes du démarrage, démarrage ordinateur reset vector POST firmware BIOS UEFI  

<a id="cpu-071-quartz-clock-pll"></a>
## 071. Créer et régler l’horloge

<a href="../../domains/001-processeur/holograms/cpu-071-quartz-clock-pll.svg"><img src="thumbs/cpu-071-quartz-clock-pll.png" alt="Miniature — Créer et régler l’horloge" width="360"></a>

**ID :** `cpu-071-quartz-clock-pll`  
**C’est quoi :** Un quartz fournit une référence d’horloge qu’une PLL peut multiplier et stabiliser.  
**Quand l’utiliser :** « Comment une horloge de processeur obtient-elle sa fréquence ? »  
**Pièges :** Ne pas comparer une valeur isolée sans tenir compte de la charge, des limites et du modèle testé.  
**Mots de recherche :** Créer et régler l’horloge, quartz oscillateur horloge PLL référence fréquence CPU  

<a id="cpu-072-frequency-ghz"></a>
## 072. Comprendre les GHz

<a href="../../domains/001-processeur/holograms/cpu-072-frequency-ghz.svg"><img src="thumbs/cpu-072-frequency-ghz.png" alt="Miniature — Comprendre les GHz" width="360"></a>

**ID :** `cpu-072-frequency-ghz`  
**C’est quoi :** La fréquence en GHz compte les cycles par seconde; elle ne donne pas directement le nombre d’instructions exécutées.  
**Quand l’utiliser :** « Que mesure la fréquence d’un processeur en GHz ? »  
**Pièges :** Ne pas comparer une valeur isolée sans tenir compte de la charge, des limites et du modèle testé.  
**Mots de recherche :** Comprendre les GHz, frequence processeur base GHz cycles par seconde horloge instructions  

<a id="cpu-073-turbo-boost"></a>
## 073. La fréquence turbo

<a href="../../domains/001-processeur/holograms/cpu-073-turbo-boost.svg"><img src="thumbs/cpu-073-turbo-boost.png" alt="Miniature — La fréquence turbo" width="360"></a>

**ID :** `cpu-073-turbo-boost`  
**C’est quoi :** Le turbo augmente temporairement la fréquence si les limites de puissance et de température le permettent.  
**Quand l’utiliser :** « Qu’est-ce qui permet à un processeur d’augmenter sa fréquence ? »  
**Pièges :** Ne pas comparer une valeur isolée sans tenir compte de la charge, des limites et du modèle testé.  
**Mots de recherche :** La fréquence turbo, turbo boost coeur frequence  

<a id="cpu-074-ipc"></a>
## 074. Les instructions par cycle

<a href="../../domains/001-processeur/holograms/cpu-074-ipc.svg"><img src="thumbs/cpu-074-ipc.png" alt="Miniature — Les instructions par cycle" width="360"></a>

**ID :** `cpu-074-ipc`  
**C’est quoi :** L’IPC indique le nombre moyen d’instructions terminées par cycle pour une charge donnée.  
**Quand l’utiliser :** « Que signifie l’IPC dans une comparaison de processeurs ? »  
**Pièges :** Ne pas comparer une valeur isolée sans tenir compte de la charge, des limites et du modèle testé.  
**Mots de recherche :** Les instructions par cycle, IPC instruction par cycle moyenne processeur travail charge  

<a id="cpu-075-latency-throughput"></a>
## 075. Délai ou quantité de résultats

<a href="../../domains/001-processeur/holograms/cpu-075-latency-throughput.svg"><img src="thumbs/cpu-075-latency-throughput.png" alt="Miniature — Délai ou quantité de résultats" width="360"></a>

**ID :** `cpu-075-latency-throughput`  
**C’est quoi :** La latence mesure le délai d’un résultat; le débit mesure combien de résultats arrivent dans le temps.  
**Quand l’utiliser :** « Quelle différence entre la latence et le débit ? »  
**Pièges :** Ne pas comparer une valeur isolée sans tenir compte de la charge, des limites et du modèle testé.  
**Mots de recherche :** Délai ou quantité de résultats, latence débit temps résultat opérations par seconde  

<a id="cpu-076-benchmark-reproducible"></a>
## 076. Comparer des processeurs équitablement

<a href="../../domains/001-processeur/holograms/cpu-076-benchmark-reproducible.svg"><img src="thumbs/cpu-076-benchmark-reproducible.png" alt="Miniature — Comparer des processeurs équitablement" width="360"></a>

**ID :** `cpu-076-benchmark-reproducible`  
**C’est quoi :** Un benchmark utile compare la même charge dans des conditions décrites et répétables.  
**Quand l’utiliser :** « Comment comparer deux processeurs avec un benchmark fiable ? »  
**Pièges :** Ne pas comparer une valeur isolée sans tenir compte de la charge, des limites et du modèle testé.  
**Mots de recherche :** Comparer des processeurs équitablement, benchmark test reproductible performance comparaison score mesures  

<a id="cpu-077-amdahl-parallel-speedup"></a>
## 077. La limite du calcul parallèle

<a href="../../domains/001-processeur/holograms/cpu-077-amdahl-parallel-speedup.svg"><img src="thumbs/cpu-077-amdahl-parallel-speedup.png" alt="Miniature — La limite du calcul parallèle" width="360"></a>

**ID :** `cpu-077-amdahl-parallel-speedup`  
**C’est quoi :** La loi d’Amdahl rappelle que la partie séquentielle limite le gain d’un calcul parallèle.  
**Quand l’utiliser :** « Pourquoi ajouter des cœurs ne rend-il pas toujours un programme beaucoup plus rapide ? »  
**Pièges :** Ne pas comparer une valeur isolée sans tenir compte de la charge, des limites et du modèle testé.  
**Mots de recherche :** La limite du calcul parallèle, loi Amdahl multicœur gain accélération fraction sérielle parallèle  

<a id="cpu-078-resource-bottleneck"></a>
## 078. Trouver ce qui ralentit un ordinateur

<a href="../../domains/001-processeur/holograms/cpu-078-resource-bottleneck.svg"><img src="thumbs/cpu-078-resource-bottleneck.png" alt="Miniature — Trouver ce qui ralentit un ordinateur" width="360"></a>

**ID :** `cpu-078-resource-bottleneck`  
**C’est quoi :** Le goulot d’étranglement est la ressource qui retarde réellement la tâche en cours.  
**Quand l’utiliser :** « Comment trouver la pièce qui ralentit réellement un ordinateur ? »  
**Pièges :** Ne pas comparer une valeur isolée sans tenir compte de la charge, des limites et du modèle testé.  
**Mots de recherche :** Trouver ce qui ralentit un ordinateur, goulot étranglement CPU GPU RAM SSD diagnostic performances utilisation ressource  

<a id="cpu-079-tdp-package-power"></a>
## 079. TDP et consommation réelle

<a href="../../domains/001-processeur/holograms/cpu-079-tdp-package-power.svg"><img src="thumbs/cpu-079-tdp-package-power.png" alt="Miniature — TDP et consommation réelle" width="360"></a>

**ID :** `cpu-079-tdp-package-power`  
**C’est quoi :** Le TDP aide à concevoir le refroidissement; la consommation réelle varie avec la charge.  
**Quand l’utiliser :** « Le TDP correspond-il à la consommation exacte du processeur ? »  
**Pièges :** Ne pas comparer une valeur isolée sans tenir compte de la charge, des limites et du modèle testé.  
**Mots de recherche :** TDP et consommation réelle, TDP puissance package consommation processeur thermique watts boost  

<a id="cpu-080-dvfs-cstates"></a>
## 080. Adapter vitesse et consommation

<a href="../../domains/001-processeur/holograms/cpu-080-dvfs-cstates.svg"><img src="thumbs/cpu-080-dvfs-cstates.png" alt="Miniature — Adapter vitesse et consommation" width="360"></a>

**ID :** `cpu-080-dvfs-cstates`  
**C’est quoi :** Le processeur ajuste fréquence et tension selon la charge et peut réduire son activité au repos.  
**Quand l’utiliser :** « Comment le processeur réduit-il sa consommation au repos ? »  
**Pièges :** Ne pas comparer une valeur isolée sans tenir compte de la charge, des limites et du modèle testé.  
**Mots de recherche :** Adapter vitesse et consommation, DVFS états veille fréquence tension performance par watt P states C states  

<a id="cpu-081-die-ihs-heatsink-path"></a>
## 081. Le trajet de la chaleur

<a href="../../domains/001-processeur/holograms/cpu-081-die-ihs-heatsink-path.svg"><img src="thumbs/cpu-081-die-ihs-heatsink-path.png" alt="Miniature — Le trajet de la chaleur" width="360"></a>

**ID :** `cpu-081-die-ihs-heatsink-path`  
**C’est quoi :** La chaleur passe du die à travers le package puis vers le dissipateur.  
**Quand l’utiliser :** « Par où la chaleur du processeur s’évacue-t-elle ? »  
**Pièges :** Ne pas comparer une valeur isolée sans tenir compte de la charge, des limites et du modèle testé.  
**Mots de recherche :** Le trajet de la chaleur, trajet thermique die IHS dissipateur ailettes transfert chaleur CPU  

<a id="cpu-082-thermal-paste-contact"></a>
## 082. Améliorer le contact thermique

<a href="../../domains/001-processeur/holograms/cpu-082-thermal-paste-contact.svg"><img src="thumbs/cpu-082-thermal-paste-contact.png" alt="Miniature — Améliorer le contact thermique" width="360"></a>

**ID :** `cpu-082-thermal-paste-contact`  
**C’est quoi :** La pâte thermique comble de petites irrégularités entre le processeur et le refroidisseur.  
**Quand l’utiliser :** « À quoi sert la pâte thermique entre le processeur et le refroidisseur ? »  
**Pièges :** Ne pas comparer une valeur isolée sans tenir compte de la charge, des limites et du modèle testé.  
**Mots de recherche :** Améliorer le contact thermique, pâte thermique TIM contact IHS refroidisseur microvides interface thermique  

<a id="cpu-083-heatpipes-heatsink"></a>
## 083. Dissiper la chaleur

<a href="../../domains/001-processeur/holograms/cpu-083-heatpipes-heatsink.svg"><img src="thumbs/cpu-083-heatpipes-heatsink.png" alt="Miniature — Dissiper la chaleur" width="360"></a>

**ID :** `cpu-083-heatpipes-heatsink`  
**C’est quoi :** Les caloducs transportent la chaleur vers les ailettes qui la dissipent dans l’air.  
**Quand l’utiliser :** « Comment les caloducs et les ailettes refroidissent-ils un processeur ? »  
**Pièges :** Ne pas comparer une valeur isolée sans tenir compte de la charge, des limites et du modèle testé.  
**Mots de recherche :** Dissiper la chaleur, dissipateur caloducs ailettes conduction convection heat pipe heatsink refroidissement CPU  

<a id="cpu-084-case-airflow-noise"></a>
## 084. Ventilation et bruit du boîtier

<a href="../../domains/001-processeur/holograms/cpu-084-case-airflow-noise.svg"><img src="thumbs/cpu-084-case-airflow-noise.png" alt="Miniature — Ventilation et bruit du boîtier" width="360"></a>

**ID :** `cpu-084-case-airflow-noise`  
**C’est quoi :** Le flux d’air renouvelle l’air du boîtier et évacue la chaleur, avec un niveau sonore variable.  
**Quand l’utiliser :** « Comment le flux d’air du boîtier influence-t-il température et bruit ? »  
**Pièges :** Ne pas comparer une valeur isolée sans tenir compte de la charge, des limites et du modèle testé.  
**Mots de recherche :** Ventilation et bruit du boîtier, ventilation boîtier airflow flux air admission extraction ventilateurs bruit régime fan curve  

<a id="cpu-085-aio-liquid-loop"></a>
## 085. Le refroidissement liquide AIO

<a href="../../domains/001-processeur/holograms/cpu-085-aio-liquid-loop.svg"><img src="thumbs/cpu-085-aio-liquid-loop.png" alt="Miniature — Le refroidissement liquide AIO" width="360"></a>

**ID :** `cpu-085-aio-liquid-loop`  
**C’est quoi :** Un refroidissement liquide AIO fait circuler un liquide entre le bloc du processeur et un radiateur.  
**Quand l’utiliser :** « Comment un refroidissement liquide AIO évacue-t-il la chaleur ? »  
**Pièges :** Ne pas comparer une valeur isolée sans tenir compte de la charge, des limites et du modèle testé.  
**Mots de recherche :** Le refroidissement liquide AIO, refroidissement liquide AIO water cooling pompe bloc radiateur boucle liquide CPU  

<a id="cpu-086-thermal-sensor-limit"></a>
## 086. Surveiller la limite thermique

<a href="../../domains/001-processeur/holograms/cpu-086-thermal-sensor-limit.svg"><img src="thumbs/cpu-086-thermal-sensor-limit.png" alt="Miniature — Surveiller la limite thermique" width="360"></a>

**ID :** `cpu-086-thermal-sensor-limit`  
**C’est quoi :** Le processeur surveille sa température et peut réduire sa puissance près de sa limite.  
**Quand l’utiliser :** « Que fait un processeur lorsqu’il approche de sa limite de température ? »  
**Pièges :** Ne pas comparer une valeur isolée sans tenir compte de la charge, des limites et du modèle testé.  
**Mots de recherche :** Surveiller la limite thermique, capteur température thermique Tjunction Tjmax throttling processeur limite protection  

<a id="cpu-087-thermal-throttling"></a>
## 087. Protéger le processeur de la chaleur

<a href="../../domains/001-processeur/holograms/cpu-087-thermal-throttling.svg"><img src="thumbs/cpu-087-thermal-throttling.png" alt="Miniature — Protéger le processeur de la chaleur" width="360"></a>

**ID :** `cpu-087-thermal-throttling`  
**C’est quoi :** Le throttling thermique réduit les performances pour limiter la température du processeur.  
**Quand l’utiliser :** « Pourquoi un processeur réduit-il sa fréquence quand il chauffe trop ? »  
**Pièges :** Ne pas comparer une valeur isolée sans tenir compte de la charge, des limites et du modèle testé.  
**Mots de recherche :** Protéger le processeur de la chaleur, throttling thermique sonde frequence  

<a id="cpu-088-overclock-stability"></a>
## 088. Augmenter la fréquence du processeur

<a href="../../domains/001-processeur/holograms/cpu-088-overclock-stability.svg"><img src="thumbs/cpu-088-overclock-stability.png" alt="Miniature — Augmenter la fréquence du processeur" width="360"></a>

**ID :** `cpu-088-overclock-stability`  
**C’est quoi :** L’overclock augmente la fréquence, parfois la tension, et demande des vérifications de stabilité et de température.  
**Quand l’utiliser :** « Comment vérifier qu’un overclock reste stable et suffisamment frais ? »  
**Pièges :** Ne pas comparer une valeur isolée sans tenir compte de la charge, des limites et du modèle testé.  
**Mots de recherche :** Augmenter la fréquence du processeur, overclocking fréquence tension stabilité température CPU test charge throttling  

<a id="cpu-089-undervolting-stability"></a>
## 089. Réduire la tension du processeur

<a href="../../domains/001-processeur/holograms/cpu-089-undervolting-stability.svg"><img src="thumbs/cpu-089-undervolting-stability.png" alt="Miniature — Réduire la tension du processeur" width="360"></a>

**ID :** `cpu-089-undervolting-stability`  
**C’est quoi :** L’undervolting réduit la tension demandée, mais un réglage trop bas peut rendre le système instable.  
**Quand l’utiliser :** « Quels risques vérifier après une baisse de tension du processeur ? »  
**Pièges :** Ne pas comparer une valeur isolée sans tenir compte de la charge, des limites et du modèle testé.  
**Mots de recherche :** Réduire la tension du processeur, undervolting sous-tension stabilité offset voltage erreur WHEA test CPU  

<a id="cpu-090-install-remove-socket"></a>
## 090. Installer ou retirer un processeur

<a href="../../domains/001-processeur/holograms/cpu-090-install-remove-socket.svg"><img src="thumbs/cpu-090-install-remove-socket.png" alt="Miniature — Installer ou retirer un processeur" width="360"></a>

**ID :** `cpu-090-install-remove-socket`  
**C’est quoi :** Pour poser ou retirer un processeur, il faut respecter l’orientation et le mécanisme du socket.  
**Quand l’utiliser :** « Comment installer un processeur sans abîmer le socket ? »  
**Pièges :** Ne jamais forcer le processeur : suivre la procédure propre au socket et couper l’alimentation.  
**Mots de recherche :** Installer ou retirer un processeur, installer retirer processeur CPU socket orientation repère pin 1 ESD verrou montage  

<a id="cpu-091-read-cpu-name-specs"></a>
## 091. Lire la référence d’un processeur

<a href="../../domains/001-processeur/holograms/cpu-091-read-cpu-name-specs.svg"><img src="thumbs/cpu-091-read-cpu-name-specs.png" alt="Miniature — Lire la référence d’un processeur" width="360"></a>

**ID :** `cpu-091-read-cpu-name-specs`  
**C’est quoi :** Le nom du processeur donne des indices; la fiche du modèle exact confirme ses caractéristiques.  
**Quand l’utiliser :** « Comment vérifier les caractéristiques exactes d’un processeur ? »  
**Pièges :** Les noms commerciaux ne suffisent pas : vérifier la fiche du SKU exact.  
**Mots de recherche :** Lire la référence d’un processeur, lire nom référence SKU processeur CPU suffixe génération fiche technique specs  

<a id="cpu-092-choose-by-workload"></a>
## 092. Choisir un processeur selon ses besoins

<a href="../../domains/001-processeur/holograms/cpu-092-choose-by-workload.svg"><img src="thumbs/cpu-092-choose-by-workload.png" alt="Miniature — Choisir un processeur selon ses besoins" width="360"></a>

**ID :** `cpu-092-choose-by-workload`  
**C’est quoi :** Le meilleur processeur dépend des tâches réelles et des critères de choix.  
**Quand l’utiliser :** « Quel processeur choisir pour les tâches que l’on fait vraiment ? »  
**Pièges :** Un seul score ne détermine pas le meilleur choix pour tous les usages.  
**Mots de recherche :** Choisir un processeur selon ses besoins, choisir CPU processeur usage jeu compilation création bureautique serveur benchmarks  

<a id="cpu-093-identify-linux-cpu"></a>
## 093. Identifier le processeur sous Linux

<a href="../../domains/001-processeur/holograms/cpu-093-identify-linux-cpu.svg"><img src="thumbs/cpu-093-identify-linux-cpu.png" alt="Miniature — Identifier le processeur sous Linux" width="360"></a>

**ID :** `cpu-093-identify-linux-cpu`  
**C’est quoi :** Sous Linux, lscpu et /proc/cpuinfo affichent des informations sur le processeur.  
**Quand l’utiliser :** « Quelles commandes Linux affichent le modèle et les cœurs du processeur ? »  
**Pièges :** Les informations visibles peuvent varier selon le noyau, les droits et une éventuelle machine virtuelle.  
**Mots de recherche :** Identifier le processeur sous Linux, identifier CPU Linux lscpu proc cpuinfo topologie cœurs threads machine virtuelle  

<a id="cpu-094-linux-monitoring"></a>
## 094. Surveiller le processeur sous Linux

<a href="../../domains/001-processeur/holograms/cpu-094-linux-monitoring.svg"><img src="thumbs/cpu-094-linux-monitoring.png" alt="Miniature — Surveiller le processeur sous Linux" width="360"></a>

**ID :** `cpu-094-linux-monitoring`  
**C’est quoi :** Pour surveiller un processeur sous Linux, on peut comparer charge, fréquence et température pendant une tâche.  
**Quand l’utiliser :** « Comment suivre ensemble charge, fréquence et température sous Linux ? »  
**Pièges :** Les informations visibles peuvent varier selon le noyau, les droits et une éventuelle machine virtuelle.  
**Mots de recherche :** Surveiller le processeur sous Linux, Linux surveiller fréquence température charge CPU turbostat mpstat monitoring système  

<a id="cpu-095-cpu-100-percent"></a>
## 095. Comprendre une utilisation CPU à 100 %

<a href="../../domains/001-processeur/holograms/cpu-095-cpu-100-percent.svg"><img src="thumbs/cpu-095-cpu-100-percent.png" alt="Miniature — Comprendre une utilisation CPU à 100 %" width="360"></a>

**ID :** `cpu-095-cpu-100-percent`  
**C’est quoi :** Une utilisation CPU à 100 % peut signaler un cœur saturé, sans expliquer à elle seule la cause.  
**Quand l’utiliser :** « Que signifie une utilisation CPU à 100 % dans un gestionnaire de tâches ? »  
**Pièges :** Une valeur à 100 % ne désigne pas à elle seule la cause du ralentissement.  
**Mots de recherche :** Comprendre une utilisation CPU à 100 %, CPU processeur 100% charge saturation processus bloqué occupation utilisation cœur  

<a id="cpu-096-no-post-diagnostic"></a>
## 096. Diagnostiquer un PC qui ne démarre pas

<a href="../../domains/001-processeur/holograms/cpu-096-no-post-diagnostic.svg"><img src="thumbs/cpu-096-no-post-diagnostic.png" alt="Miniature — Diagnostiquer un PC qui ne démarre pas" width="360"></a>

**ID :** `cpu-096-no-post-diagnostic`  
**C’est quoi :** Un PC sans POST peut être bloqué par plusieurs composants; les voyants et codes ne sont que des indices.  
**Quand l’utiliser :** « Quelles vérifications faire lorsqu’un PC n’affiche pas le POST ? »  
**Pièges :** Un code ou un voyant n’identifie pas toujours la pièce en panne; vérifier méthodiquement.  
**Mots de recherche :** Diagnostiquer un PC qui ne démarre pas, ordinateur PC sans POST ne démarre diagnostic alimentation RAM CPU carte mère BIOS codes erreur  

<a id="cpu-097-bent-pins-socket-damage"></a>
## 097. Repérer des contacts abîmés

<a href="../../domains/001-processeur/holograms/cpu-097-bent-pins-socket-damage.svg"><img src="thumbs/cpu-097-bent-pins-socket-damage.png" alt="Miniature — Repérer des contacts abîmés" width="360"></a>

**ID :** `cpu-097-bent-pins-socket-damage`  
**C’est quoi :** Les broches ou contacts d’un processeur et de son socket sont fragiles et varient selon PGA ou LGA.  
**Quand l’utiliser :** « Où se trouvent les contacts fragiles en PGA et en LGA ? »  
**Pièges :** Ne pas redresser ni toucher les contacts fragiles sans procédure adaptée.  
**Mots de recherche :** Repérer des contacts abîmés, broches tordues CPU contacts socket PGA LGA dommages inspection processeur  

<a id="cpu-098-spectre-speculative-execution"></a>
## 098. Spectre et exécution spéculative

<a href="../../domains/001-processeur/holograms/cpu-098-spectre-speculative-execution.svg"><img src="thumbs/cpu-098-spectre-speculative-execution.png" alt="Miniature — Spectre et exécution spéculative" width="360"></a>

**ID :** `cpu-098-spectre-speculative-execution`  
**C’est quoi :** Spectre exploite des effets indirects laissés par l’exécution spéculative dans certains processeurs.  
**Quand l’utiliser :** « Comment Spectre exploite-t-il certains effets de l’exécution spéculative ? »  
**Pièges :** Les conditions et l’impact dépendent du processeur, du logiciel et des protections appliquées.  
**Mots de recherche :** Spectre et exécution spéculative, Spectre exécution spéculative prédiction branche cache canal auxiliaire sécurité CPU  

<a id="cpu-099-meltdown-privilege-check"></a>
## 099. Meltdown et accès mémoire

<a href="../../domains/001-processeur/holograms/cpu-099-meltdown-privilege-check.svg"><img src="thumbs/cpu-099-meltdown-privilege-check.png" alt="Miniature — Meltdown et accès mémoire" width="360"></a>

**ID :** `cpu-099-meltdown-privilege-check`  
**C’est quoi :** Meltdown concerne des lectures transitoires et des traces microarchitecturales sur certaines puces.  
**Quand l’utiliser :** « Comment Meltdown peut-il laisser une trace après une lecture transitoire ? »  
**Pièges :** La portée et les protections dépendent du modèle et des mises à jour installées.  
**Mots de recherche :** Meltdown et accès mémoire, Meltdown vulnérabilité sécurité processeur CPU privilège exécution transitoire cache correctif  

<a id="cpu-100-classical-quantum-processor"></a>
## 100. Processeur classique et quantique

<a href="../../domains/001-processeur/holograms/cpu-100-classical-quantum-processor.svg"><img src="thumbs/cpu-100-classical-quantum-processor.png" alt="Miniature — Processeur classique et quantique" width="360"></a>

**ID :** `cpu-100-classical-quantum-processor`  
**C’est quoi :** Un processeur quantique manipule des qubits et travaille généralement avec un ordinateur classique.  
**Quand l’utiliser :** « Quelle différence entre un processeur classique et un processeur quantique ? »  
**Pièges :** Un processeur quantique spécialisé ne remplace pas un processeur classique pour les tâches ordinaires.  
**Mots de recherche :** Processeur classique et quantique, processeur quantique CPU classique QPU qubit bit superposition mesure informatique hybride  

