# Domaine 003 — Informatique : catalogue de 100 sujets

**État :** les 100 entrées sont produites en dix lots; les revues visuelles individuelles et validations de lot sont consignées dans les rapports ci-dessous.

**Frontières éditoriales :** concepts de programmation, algorithmes, structures de données, systèmes d’exploitation, données, génie logiciel, sécurité applicative et apprentissage automatique. Les détails de composants, architecture processeur et électronique restent dans leurs catalogues distincts; les protocoles et architectures réseau restent hors de ce domaine.

**Précaution :** les propriétés de sécurité, permissions, chiffrement, stockage et apprentissage sont contextuelles; les notes ci-dessous signalent les limites et ne remplacent pas les spécifications du langage, du système ou du service concerné.

## Lot 01 — Données et représentations
Rapport et références : [recherche du lot 01](../../docs/reports/DOMAIN-3-RESEARCH-BATCH-01.md).

1. **INFO-001 — Bits et octets** — Un bit code un choix binaire; un octet regroupe huit bits selon la convention usuelle des systèmes modernes.
2. **INFO-002 — Binaire et hexadécimal** — Le système hexadécimal compacte la représentation binaire en groupant les bits par paquets de quatre.
3. **INFO-003 — Entiers signés** — Un entier signé représente des valeurs positives et négatives selon une convention de codage, souvent le complément à deux.
4. **INFO-004 — Nombres flottants** — Une représentation flottante répartit des bits entre signe, exposant et fraction pour approximer une large plage de valeurs.
5. **INFO-005 — Unicode et caractères** — Unicode associe aux caractères abstraits des valeurs scalaires, tandis que UTF-8 les encode en séquences d’octets de longueur variable.
6. **INFO-006 — Valeurs booléennes** — Une valeur booléenne exprime vrai ou faux; son stockage machine dépend de l’implémentation.
7. **INFO-007 — Opérateurs logiques** — Les opérateurs ET, OU et NON combinent des propositions selon des tables de vérité définies.
8. **INFO-008 — Compression sans perte** — Une compression sans perte code des motifs pour reconstruire exactement la séquence originale après décodage.
9. **INFO-009 — Somme de contrôle** — Une somme de contrôle calcule un résumé des données pour aider à détecter certaines altérations accidentelles.
10. **INFO-010 — Sérialisation** — La sérialisation transforme une structure en représentation transmissible ou stockable que le lecteur peut reconstruire.

## Lot 02 — Algorithmes et contrôle
Rapport et références : [recherche du lot 02](../../docs/reports/DOMAIN-3-RESEARCH-BATCH-02.md).

11. **INFO-011 — Séquence d’instructions** — Un algorithme décrit une suite finie d’étapes qui transforme des entrées en résultat selon une règle.
12. **INFO-012 — Branchement conditionnel** — Une condition choisit une voie d’exécution selon l’évaluation d’un prédicat.
13. **INFO-013 — Boucle** — Une boucle répète un bloc jusqu’à ce qu’une condition d’arrêt soit satisfaite ou qu’une limite définie soit atteinte.
14. **INFO-014 — Récursion** — Une fonction récursive résout un sous-problème puis combine le résultat, avec un cas de base qui arrête les appels.
15. **INFO-015 — Recherche linéaire** — La recherche linéaire examine les éléments un à un jusqu’à trouver la cible ou épuiser la collection.
16. **INFO-016 — Recherche binaire** — La recherche binaire compare la cible au milieu d’une collection ordonnée et conserve la moitié pertinente.
17. **INFO-017 — Tri par comparaison** — Un algorithme de tri réordonne les éléments selon une relation de comparaison définie.
18. **INFO-018 — Diviser pour régner** — La méthode diviser pour régner décompose un problème, résout ses parties, puis combine les résultats.
19. **INFO-019 — Programmation dynamique** — La programmation dynamique réutilise des sous-résultats qui se recouvrent afin d’éviter des recalculs répétitifs.
20. **INFO-020 — Complexité asymptotique** — La complexité asymptotique décrit l’évolution d’une ressource lorsque la taille d’entrée augmente.

## Lot 03 — Structures de données
Rapport et références : [recherche du lot 03](../../docs/reports/DOMAIN-3-RESEARCH-BATCH-03.md).

21. **INFO-021 — Tableau contigu** — Un tableau stocke des éléments dans un ordre indexé, souvent dans une zone contiguë pour les tableaux natifs.
22. **INFO-022 — Liste chaînée** — Une liste chaînée relie des nœuds contenant une valeur et une référence au nœud suivant.
23. **INFO-023 — Pile LIFO** — Une pile autorise l’ajout et le retrait au sommet, suivant l’ordre dernier entré, premier sorti.
24. **INFO-024 — File FIFO** — Une file ajoute en queue et retire en tête, suivant l’ordre premier entré, premier sorti.
25. **INFO-025 — Double file** — Une deque permet des opérations aux deux extrémités, selon les capacités de la structure utilisée.
26. **INFO-026 — Table de hachage** — Une table de hachage calcule un emplacement depuis une clé et doit gérer les collisions.
27. **INFO-027 — Arbre binaire** — Un arbre binaire est une structure hiérarchique où chaque nœud a au plus deux enfants.
28. **INFO-028 — Arbre de recherche** — Un arbre de recherche binaire place les clés selon une relation d’ordre entre sous-arbres gauche et droit.
29. **INFO-029 — Tas binaire** — Un tas binaire maintient une relation de priorité entre parent et enfants afin d’exposer rapidement un extrême.
30. **INFO-030 — Trie de préfixes** — Un trie partage les préfixes de clés et descend par symbole jusqu’au chemin recherché.

## Lot 04 — Graphes et représentation syntaxique
Rapport et références : [recherche du lot 04](../../docs/reports/DOMAIN-3-RESEARCH-BATCH-04.md).

31. **INFO-031 — Graphe** — Un graphe modélise des entités comme sommets et leurs relations comme arêtes orientées ou non orientées.
32. **INFO-032 — Parcours en largeur** — Le parcours en largeur visite d’abord les voisins proches, généralement à l’aide d’une file.
33. **INFO-033 — Parcours en profondeur** — Le parcours en profondeur suit une branche aussi loin que possible avant de revenir aux choix précédents.
34. **INFO-034 — Chemin pondéré** — Un graphe pondéré associe une valeur aux arêtes pour représenter un coût ou une mesure.
35. **INFO-035 — Plus court chemin** — Dijkstra sélectionne progressivement le sommet non traité de distance provisoire minimale pour des poids non négatifs.
36. **INFO-036 — Tri topologique** — Un tri topologique ordonne les sommets d’un graphe orienté acyclique en respectant chaque dépendance.
37. **INFO-037 — Arbre couvrant** — Un arbre couvrant relie tous les sommets d’un graphe connexe sans créer de cycle.
38. **INFO-038 — Machine à états** — Une machine à états décrit des états discrets et les transitions déclenchées par des événements.
39. **INFO-039 — Automate régulier** — Un automate fini lit une suite de symboles et accepte ou rejette selon son état final.
40. **INFO-040 — Arbre syntaxique** — Un arbre syntaxique abstrait organise les éléments d’un programme selon sa grammaire, en écartant certains détails de ponctuation.

## Lot 05 — Programmation et langages
Rapport et références : [recherche du lot 05](../../docs/reports/DOMAIN-3-RESEARCH-BATCH-05.md).

41. **INFO-041 — Types de données** — Un type décrit les opérations admises et l’interprétation d’une valeur dans un langage ou un système.
42. **INFO-042 — Portée lexicale** — La portée lexicale détermine quelles déclarations sont visibles depuis une région du programme selon sa structure textuelle.
43. **INFO-043 — Appel de fonction** — Un appel de fonction transmet des arguments et crée un contexte d’exécution pour ses variables locales et son retour.
44. **INFO-044 — Pile de récursion** — Les appels récursifs actifs conservent chacun un cadre jusqu’au retour du cas de base.
45. **INFO-045 — Fermeture lexicale** — Une fermeture associe une fonction à l’environnement lexical dont elle a besoin quand elle est utilisée plus tard.
46. **INFO-046 — Module logiciel** — Un module regroupe des éléments de code et expose une interface aux autres modules.
47. **INFO-047 — Exceptions** — Une exception signale un événement non traité localement et peut remonter la chaîne d’appels jusqu’à un gestionnaire.
48. **INFO-048 — Itérateur** — Un itérateur fournit successivement des éléments sans nécessairement matérialiser la collection entière.
49. **INFO-049 — Compilateur et interpréteur** — Un compilateur traduit un programme vers une représentation cible, tandis qu’un interpréteur exécute des opérations à partir d’une représentation source ou intermédiaire.
50. **INFO-050 — Machine virtuelle** — Une machine virtuelle interprète ou exécute du bytecode dans un environnement défini par une machine abstraite.

## Lot 06 — Systèmes d’exploitation
Rapport et références : [recherche du lot 06](../../docs/reports/DOMAIN-3-RESEARCH-BATCH-06.md).

51. **INFO-051 — Cycle de vie d’un processus** — Un processus passe entre des états d’exécution, d’attente et de fin selon les événements gérés par le système.
52. **INFO-052 — Threads** — Des threads partagent généralement un espace d’adressage de processus tout en ayant leur propre contexte d’exécution.
53. **INFO-053 — Ordonnanceur** — Un ordonnanceur choisit quelle tâche prête reçoit du temps processeur selon une politique donnée.
54. **INFO-054 — Commutation de contexte** — Une commutation de contexte sauvegarde l’état d’une tâche et restaure celui d’une autre.
55. **INFO-055 — Mémoire virtuelle** — La mémoire virtuelle donne à un processus un espace d’adresses abstrait que le système traduit vers des emplacements physiques.
56. **INFO-056 — Pagination mémoire** — La pagination découpe l’espace virtuel en pages et la mémoire physique en cadres associés par des tables.
57. **INFO-057 — Permissions de fichiers** — Les permissions de fichiers POSIX associent des droits de lecture, écriture et exécution aux classes propriétaire, groupe et autres.
58. **INFO-058 — Arborescence de fichiers** — Un système de fichiers organise des noms et métadonnées dans des répertoires et associe les chemins à des objets stockés.
59. **INFO-059 — Métadonnées de fichier** — Dans des systèmes de fichiers de type Unix, un inode décrit des métadonnées et des références aux blocs de contenu.
60. **INFO-060 — Appel système** — Un appel système demande au noyau une opération protégée depuis un programme en espace utilisateur.

## Lot 07 — Bases de données
Rapport et références : [recherche du lot 07](../../docs/reports/DOMAIN-3-RESEARCH-BATCH-07.md).

61. **INFO-061 — Modèle relationnel** — Le modèle relationnel représente les données dans des relations dont les tuples sont souvent présentés comme des lignes de table.
62. **INFO-062 — Clés et références** — Une clé candidate identifie des tuples; une clé étrangère exprime une référence entre relations selon les contraintes définies.
63. **INFO-063 — Sélection et projection** — Une requête relationnelle peut sélectionner des lignes qui satisfont un prédicat puis projeter certaines colonnes.
64. **INFO-064 — Jointure** — Une jointure combine des tuples de relations selon une condition de correspondance.
65. **INFO-065 — Index de base de données** — Un index organise des clés et pointeurs afin d’aider un moteur à localiser des lignes sans parcourir toute la table.
66. **INFO-066 — Arbre B** — Un arbre B maintient plusieurs clés par nœud et une hauteur équilibrée pour limiter les accès lors des opérations.
67. **INFO-067 — Transaction** — Une transaction regroupe des opérations dont les garanties d’atomicité, cohérence, isolation et durabilité dépendent du système.
68. **INFO-068 — Normalisation relationnelle** — La normalisation structure les relations pour réduire certaines redondances et anomalies selon les dépendances retenues.
69. **INFO-069 — Base orientée documents** — Une base orientée documents stocke des enregistrements structurés, souvent sous forme de documents imbriqués.
70. **INFO-070 — Magasin clé-valeur** — Un magasin clé-valeur associe une clé à une valeur qui peut être retrouvée par cette clé.

## Lot 08 — Génie logiciel et outils
Rapport et références : [recherche du lot 08](../../docs/reports/DOMAIN-3-RESEARCH-BATCH-08.md).

71. **INFO-071 — Historique Git** — Git enregistre des commits reliés par des parents afin de conserver l’historique des changements d’un dépôt.
72. **INFO-072 — Branches et fusion** — Une branche Git est une référence à un commit; une fusion rassemble les historiques selon leur ancêtre commun et les changements.
73. **INFO-073 — Test unitaire** — Un test unitaire vérifie le comportement d’une unité logicielle ciblée dans des conditions contrôlées.
74. **INFO-074 — Niveaux de tests** — Un test d’intégration vérifie les interactions entre plusieurs composants, contrairement à un test limité à une unité.
75. **INFO-075 — Débogueur** — Un débogueur peut suspendre l’exécution à un point d’arrêt pour inspecter l’état et poursuivre pas à pas.
76. **INFO-076 — Intégration continue** — Une chaîne d’intégration continue exécute des vérifications automatisées sur des changements avant leur intégration.
77. **INFO-077 — Version sémantique** — La version sémantique utilise des numéros majeur, mineur et correctif sous une promesse de compatibilité définie.
78. **INFO-078 — Verrouillage des dépendances** — Un fichier de verrouillage fixe des versions résolues pour réduire les différences entre installations d’un projet.
79. **INFO-079 — Architecture en couches** — Une architecture en couches sépare des responsabilités et définit les dépendances autorisées entre niveaux.
80. **INFO-080 — Contrat d’API** — Un contrat d’API décrit les opérations, formats d’entrée et sorties attendues entre composants logiciels.

## Lot 09 — Sécurité applicative
Rapport et références : [recherche du lot 09](../../docs/reports/DOMAIN-3-RESEARCH-BATCH-09.md).

81. **INFO-081 — Authentification** — L’authentification vérifie des éléments présentés pour établir une identité ou une session selon une politique définie.
82. **INFO-082 — Autorisation** — L’autorisation décide si une identité ou un processus peut effectuer une action sur une ressource donnée.
83. **INFO-083 — Stockage de mots de passe** — Un service stocke des vérificateurs dérivés des mots de passe, avec sel unique et fonction conçue pour ralentir les essais.
84. **INFO-084 — Chiffrement symétrique** — Le chiffrement symétrique utilise une clé secrète commune pour protéger et déchiffrer des données selon un schéma adapté.
85. **INFO-085 — Clé publique et privée** — La cryptographie à clé publique associe une clé publique et une clé privée aux opérations définies par un algorithme.
86. **INFO-086 — Signature numérique** — Une signature numérique lie une clé privée à un message et se vérifie avec la clé publique correspondante.
87. **INFO-087 — Moindre privilège** — Le principe du moindre privilège limite les droits aux actions nécessaires pour une tâche donnée.
88. **INFO-088 — Bac à sable logiciel** — Un bac à sable restreint des opérations ou ressources accessibles à un programme dans une configuration donnée.
89. **INFO-089 — Paramètres de requête** — Les requêtes paramétrées séparent les données fournies des instructions SQL afin de prévenir l’interprétation involontaire de fragments comme du code.
90. **INFO-090 — Mise à jour logicielle** — Un système de mise à jour vérifie origine et intégrité des artefacts selon une chaîne de confiance et des règles de déploiement.

## Lot 10 — Apprentissage automatique et données
Rapport et références : [recherche du lot 10](../../docs/reports/DOMAIN-3-RESEARCH-BATCH-10.md).

91. **INFO-091 — Entraînement et test** — Un jeu d’entraînement ajuste un modèle, tandis qu’un jeu de test séparé estime sa performance sur des exemples non utilisés pour l’ajustement.
92. **INFO-092 — Variables et cible** — Un jeu supervisé associe des caractéristiques d’entrée à une cible que le modèle tente de prédire.
93. **INFO-093 — Régression** — La régression estime une valeur numérique à partir de caractéristiques au moyen d’un modèle ajusté.
94. **INFO-094 — Classification** — Un classifieur attribue une ou plusieurs catégories à une entrée selon un modèle appris ou défini.
95. **INFO-095 — Arbre de décision** — Un arbre de décision enchaîne des tests sur des caractéristiques et aboutit à une prédiction dans une feuille.
96. **INFO-096 — Réseau de neurones** — Un réseau de neurones combine des transformations de couches pour produire une sortie à partir d’entrées.
97. **INFO-097 — Descente de gradient** — La descente de gradient met à jour des paramètres dans une direction liée au gradient d’une fonction de perte.
98. **INFO-098 — Surapprentissage** — Le surapprentissage survient lorsqu’un modèle s’ajuste aux particularités d’entraînement et généralise moins bien à de nouvelles données.
99. **INFO-099 — Matrice de confusion** — Une matrice de confusion croise classes réelles et prédites pour compter les catégories correctement et incorrectement classées.
100. **INFO-100 — Dérive et équité** — La distribution des entrées ou des résultats peut changer après déploiement; l’évaluation doit suivre les sous-groupes pertinents.
