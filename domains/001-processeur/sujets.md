# Processeur — liste de 100 sujets

**Statut : liste approuvée après revue finale des proximités.** La revue ne relève pas de doublon exact; les sujets proches sont séparés par leur échelle et leur question pédagogique. Les identifiants restent provisoires. Aucun sujet n'est encore dessiné. Chaque famille contient 10 sujets.

## Famille 1 — Anatomie, boîtier et fabrication

1. **CPU-001 — Le processeur dans un ordinateur complet** : liaisons du CPU avec mémoire, carte graphique, stockage et périphériques.
2. **CPU-002 — Boîtier, substrat, die et cœur** : distinguer le composant vendu, la puce silicium et ses unités internes.
3. **CPU-003 — Substrat et interposeur** : connexions physiques entre le die, le boîtier et les chiplets.
4. **CPU-004 — Die monolithique ou assemblage de chiplets** : comparer une grande puce unique et plusieurs dies reliés.
5. **CPU-005 — Dessous du processeur : contacts PGA et plages LGA** : broches présentes sur le CPU ou contacts sur le socket.
6. **CPU-006 — Socket, détrompeur et mécanisme de rétention** : orientation correcte, contacts et verrouillage.
7. **CPU-007 — Du wafer aux dies testés** : découpe de la galette, défauts et rendement de fabrication.
8. **CPU-008 — Gravure en nanomètres** : ce que représente un nom de nœud et ce qu'il ne mesure pas directement.
9. **CPU-009 — Tri des puces et binning** : classement de dies selon fréquence, tension, consommation et défauts.
10. **CPU-010 — Histoire des processeurs et loi de Moore** : évolution des générations et limites d'une croissance régulière.

## Famille 2 — Circuits et unités du cœur

11. **CPU-011 — Transistor CMOS et porte logique** : comment des interrupteurs électroniques réalisent des opérations binaires.
12. **CPU-012 — Cœur physique, package et processeur logique** : distinguer la puce, ses cœurs et les unités vues par le système.
13. **CPU-013 — ALU et addition entière** : addition, retenue, soustraction et opérations logiques.
14. **CPU-014 — Unité de contrôle** : décodage des commandes et pilotage des unités d'exécution.
15. **CPU-015 — Registres généraux** : petites zones de travail proches des unités de calcul.
16. **CPU-016 — Registre d'état et indicateurs** : retenue, zéro, signe et débordement après un calcul.
17. **CPU-017 — Compteur ordinal ou pointeur d'instruction** : adresse de l'instruction courante et prochaine étape.
18. **CPU-018 — Unité flottante (FPU)** : calculs décimaux approximatifs et représentations IEEE 754.
19. **CPU-019 — Unité vectorielle SIMD** : une instruction traite plusieurs valeurs en parallèle.
20. **CPU-020 — Unité load/store et ports d'exécution** : circulation des opérandes entre registres, caches et unités.

## Famille 3 — Cycle d'instruction et pipeline

21. **CPU-021 — Récupération d'une instruction** : chemin entre compteur ordinal, cache d'instructions et décodeur.
22. **CPU-022 — Décodage, micro-opérations et microcode** : traduire une instruction en opérations internes et corriger certaines séquences par microcode.
23. **CPU-023 — Instruction machine et code binaire** : champs d'opcode, registres et opérandes dans une instruction encodée.
24. **CPU-024 — Cycle chargement, décodage, exécution et validation** : étapes parcourues par une instruction.
25. **CPU-025 — Pipeline en cinq étapes** : plusieurs instructions avancent simultanément à des étapes différentes.
26. **CPU-026 — Conflit structurel du pipeline** : deux opérations réclament la même unité au même moment.
27. **CPU-027 — Dépendances de données RAW, WAR et WAW** : une instruction dépend d'une valeur lue ou écrite par une autre.
28. **CPU-028 — Transfert direct et attente du pipeline** : forwarding, insertion d'une bulle et reprise du calcul.
29. **CPU-029 — Prédiction de branchement** : historique et tables de cibles pour anticiper le chemin du programme.
30. **CPU-030 — Exécution spéculative et retour arrière** : calculer en avance, puis annuler le travail si la prédiction est fausse.

## Famille 4 — Caches et mémoire proche du CPU

31. **CPU-031 — Cache L1 d'instructions** : conserver près du cœur les instructions utilisées récemment.
32. **CPU-032 — Cache L1 de données** : accès rapide aux valeurs utiles au cœur.
33. **CPU-033 — Cache L2** : niveau intermédiaire, souvent privé à un cœur ou à un petit groupe.
34. **CPU-034 — Cache L3 ou LLC partagé** : cache de dernier niveau partagé entre plusieurs cœurs.
35. **CPU-035 — Parcours d'un défaut de cache** : recherche successive dans L1, L2, L3 puis la mémoire vive.
36. **CPU-036 — Ligne de cache et localité** : pourquoi le CPU charge des blocs voisins plutôt qu'un seul octet.
37. **CPU-037 — Ensembles, voies et étiquettes** : adressage d'un cache associatif et choix d'une ligne.
38. **CPU-038 — Succès, défaut et latence de cache** : différence de temps entre une donnée proche et une donnée absente.
39. **CPU-039 — Cohérence MESI entre caches** : états modifié, exclusif, partagé et invalide d'une ligne.
40. **CPU-040 — TLB et traduction d'adresse** : cache des traductions entre adresses virtuelles et physiques.

## Famille 5 — Multicœur, threads et système d'exploitation

41. **CPU-041 — Travail parallèle sur plusieurs cœurs** : séparer une tâche en morceaux exécutables en même temps.
42. **CPU-042 — SMT ou Hyper-Threading** : deux contextes de threads partagent les ressources d'un même cœur.
43. **CPU-043 — Cœurs de performance et cœurs d'efficacité** : répartition d'une charge entre types de cœurs différents.
44. **CPU-044 — Topologie des cœurs et des clusters** : groupes de cœurs, caches partagés et distances de communication.
45. **CPU-045 — Ordonnanceur et migration d'un thread** : le système choisit quel cœur exécute chaque tâche.
46. **CPU-046 — Affinité CPU et cpuset** : limiter un processus à un ensemble de cœurs.
47. **CPU-047 — Changement de contexte** : sauvegarde et reprise des registres quand le système change de tâche.
48. **CPU-048 — Interruptions, exceptions et traps** : événements qui interrompent le flot normal d'instructions.
49. **CPU-049 — Instructions atomiques et barrières mémoire** : synchroniser plusieurs cœurs sans lire une valeur intermédiaire incorrecte.
50. **CPU-050 — NUMA et processeurs à plusieurs sockets** : accès mémoire plus rapide ou plus lent selon le socket du cœur.

## Famille 6 — Jeux d'instructions et familles de processeurs

51. **CPU-051 — Jeu d'instructions et microarchitecture** : contrat visible du logiciel face à l'organisation interne du CPU.
52. **CPU-052 — x86 32 bits et x86-64 64 bits** : registres, adresses et compatibilité des modes d'exécution.
53. **CPU-053 — ARM et AArch64** : architecture utilisée des appareils mobiles aux serveurs.
54. **CPU-054 — RISC-V** : jeu d'instructions ouvert, base et extensions.
55. **CPU-055 — RISC et CISC** : différences d'encodage et de décodage, sans réduire les CPU modernes à un slogan.
56. **CPU-056 — Extensions vectorielles AVX, NEON et SVE** : opérations parallèles propres aux familles d'instructions.
57. **CPU-057 — Intel Core et AMD Ryzen** : générations et microarchitectures différentes derrière des CPU x86 compatibles.
58. **CPU-058 — Apple Silicon** : grappes de cœurs et intégration du CPU dans un SoC Apple.
59. **CPU-059 — Snapdragon mobile** : cœurs CPU et liens avec GPU, modem et autres blocs du SoC.
60. **CPU-060 — Extensions de virtualisation** : Intel VT-x, AMD-V et ARM EL2 pour exécuter des machines virtuelles.

## Famille 7 — Bus, carte mère et périphériques

61. **CPU-061 — Bus de données, d'adresses et de contrôle** : rôles différents dans un échange avec les autres composants.
62. **CPU-062 — Interconnexion en anneau, mesh ou fabric** : trajet entre cœurs, caches et contrôleurs.
63. **CPU-063 — Lignes PCIe venant du CPU** : chemin des données vers carte graphique et SSD NVMe.
64. **CPU-064 — Contrôleur mémoire et canaux DDR** : relation entre CPU, canaux, barrettes et bande passante.
65. **CPU-065 — Liaison CPU-chipset** : différence entre lignes directement reliées au CPU et celles du chipset.
66. **CPU-066 — GPU intégré ou carte graphique séparée** : emplacement du calcul graphique et chemin vers le CPU.
67. **CPU-067 — CPU, SSD NVMe et DMA** : transfert de données sans faire copier chaque octet par le cœur.
68. **CPU-068 — Socket, chipset et BIOS/UEFI compatibles** : contrôles à faire avant de remplacer un processeur.
69. **CPU-069 — VRM, connecteur EPS et alimentation du CPU** : conversion et acheminement du courant vers le processeur.
70. **CPU-070 — Démarrage, reset vector et POST** : premières instructions après mise sous tension.

## Famille 8 — Horloge, performance et consommation

71. **CPU-071 — Quartz, horloge et PLL** : production et multiplication des fréquences internes.
72. **CPU-072 — Fréquence de base et GHz** : nombre de cycles ne signifie pas automatiquement nombre d'instructions.
73. **CPU-073 — Turbo et boost par cœur** : fréquence variable selon charge, température et limites électriques.
74. **CPU-074 — IPC** : nombre d'instructions achevées par cycle et influence de la microarchitecture.
75. **CPU-075 — Latence et débit** : temps d'une opération comparé au nombre d'opérations par seconde.
76. **CPU-076 — Benchmark juste et reproductible** : charge, température, durée et limites d'une comparaison de scores.
77. **CPU-077 — Gain multicœur et loi d'Amdahl** : part parallèle et part séquentielle d'un programme.
78. **CPU-078 — Goulot d'étranglement CPU, GPU, RAM ou SSD** : repérer quelle ressource ralentit réellement une tâche.
79. **CPU-079 — TDP et puissance réelle du package** : valeur de conception thermique face à la consommation mesurée.
80. **CPU-080 — DVFS, états de veille et performance par watt** : ajustement de tension/fréquence et économies d'énergie.

## Famille 9 — Chaleur, refroidissement et installation

81. **CPU-081 — Trajet thermique du die au radiateur** : silicium, interface thermique, IHS et dissipateur.
82. **CPU-082 — Pâte thermique et qualité du contact** : couche mince, pression et bulles d'air.
83. **CPU-083 — Dissipateur à ailettes et caloducs** : conduire la chaleur vers une grande surface d'échange.
84. **CPU-084 — Ventilateurs, flux d'air et bruit** : relation entre vitesse, température et nuisance sonore.
85. **CPU-085 — Refroidissement liquide AIO** : pompe, liquide, tuyaux et radiateur.
86. **CPU-086 — Capteurs, point chaud et température limite** : lecture des sondes et seuils propres au modèle.
87. **CPU-087 — Throttling thermique** : baisse automatique de fréquence pour éviter la surchauffe.
88. **CPU-088 — Overclocking et stabilité thermique** : fréquence accrue, tests et limites sûres.
89. **CPU-089 — Undervolting et stabilité** : réduire la tension sans provoquer d'erreurs de calcul.
90. **CPU-090 — Installer et retirer un CPU** : repère d'orientation, socket, verrou et montage du refroidisseur.

## Famille 10 — Choix, diagnostic, sécurité et notions avancées

91. **CPU-091 — Lire le nom et la fiche technique d'un CPU** : famille, génération, suffixe, cœurs et limites annoncées.
92. **CPU-092 — Choisir un CPU selon l'usage** : jeu, compilation, bureautique, création ou serveur.
93. **CPU-093 — Identifier le CPU sous Linux** : `lscpu`, `/proc/cpuinfo` et limites de ces informations.
94. **CPU-094 — Surveiller fréquence, température et charge sous Linux** : mesures utiles pendant une tâche réelle.
95. **CPU-095 — CPU à 100 %** : distinguer processus bloqué, charge normale et saturation durable.
96. **CPU-096 — PC qui ne passe pas le POST** : séparer panne CPU, carte mère, RAM et alimentation.
97. **CPU-097 — Broches tordues ou socket abîmé** : reconnaître le défaut et éviter une manipulation risquée.
98. **CPU-098 — Spectre** : exploitation de prédictions et d'exécutions spéculatives pour déduire des données.
99. **CPU-099 — Meltdown** : lecture spéculative liée aux contrôles de privilèges et mesures correctives.
100. **CPU-100 — Processeur quantique et CPU classique** : bits contre qubits et différence entre calcul quantique et processeur généraliste.

## Pilote approuvé — 10 sujets ordinaires

Sélection de travail pour représenter des échelles, mécanismes et formes pédagogiques variés; ces dessins ne changent pas le catalogue des 100 sujets :

- CPU-001 — vue d'ensemble du processeur dans un ordinateur;
- CPU-013 — ALU et addition entière;
- CPU-019 — unité vectorielle SIMD;
- CPU-029 — prédiction de branchement;
- CPU-032 — cache L1 de données;
- CPU-039 — cohérence MESI entre caches;
- CPU-042 — SMT et partage des ressources d'un cœur;
- CPU-064 — contrôleur mémoire et canaux DDR;
- CPU-073 — turbo et boost par cœur;
- CPU-087 — throttling thermique.

## Comparaison de projection approuvée — 6 dessins supplémentaires

Ces variantes ne créent pas de sujets supplémentaires. Elles s'ajouteront aux 10 hologrammes ordinaires du pilote, soit 16 visuels de test au total :

- **CPU-002 — Boîtier et couches internes** : une version isométrique et une version en perspective à point de fuite léger.
- **CPU-025 — Pipeline en cinq étapes** : une version isométrique et une version en perspective à point de fuite léger.
- **CPU-035 — Parcours d'un défaut dans la hiérarchie de cache** : une version isométrique et une version en perspective à point de fuite léger.

Pour comparer les projections proprement, les six images garderont le même sujet, les mêmes éléments et la même palette; seule la projection changera. Ces 6 images ne comptent pas parmi les 100 sujets ni parmi les 10 visuels ordinaires du pilote.
