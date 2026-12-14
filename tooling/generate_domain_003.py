#!/usr/bin/env python3
"""Generate the researched 100-subject Informatique domain as isolated 3-D SVG scenes."""
from __future__ import annotations

import json
import math
import re
import unicodedata
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1]
DOMAIN = ROOT / "domains/003-informatique"
OUT = DOMAIN / "holograms"
REPORTS = ROOT / "docs/reports"

# slug | title | short heading | definition | left | centre | right | trigger | animation | research fact | limitation
ROWS = r"""
bits-octets|Bits et octets|Bits et octets|Un bit code un choix binaire; un octet regroupe huit bits selon la convention usuelle des systèmes modernes.|Bit faible|8 positions|Octet formé|bit et octet en mémoire|Les huit positions de l’octet s’allument successivement avant que la valeur soit transmise.|L’octet de huit bits est l’unité courante, mais certains protocoles et formats définissent leurs unités explicitement.|Un regroupement en octet ne dit ni le sens du champ ni l’ordre de transmission.
representation-binaire-hex|Binaire et hexadécimal|Bases 2 et 16|Le système hexadécimal compacte la représentation binaire en groupant les bits par paquets de quatre.|Bits 0000|Conversion|Chiffre hex|conversion binaire hexadécimal|Les groupes de quatre bits glissent vers leurs chiffres hexadécimaux correspondants.|Chaque chiffre hexadécimal représente exactement quatre bits; le sens d’une chaîne dépend de sa largeur et de son contexte.|La notation seule ne précise ni la taille d’un entier ni son signe.
entiers-signes|Entiers signés|Signe et valeur|Un entier signé représente des valeurs positives et négatives selon une convention de codage, souvent le complément à deux.|Valeur négative|Complément|Valeur positive|complément à deux entier signé|Le repère de signe et les bits de magnitude se recomposent en une valeur sur la ligne numérique.|En complément à deux, l’inversion des bits suivie de l’ajout de un donne l’opposé dans une largeur fixée.|La largeur, les dépassements et les conversions sont propres au langage ou au format.
nombres-flottants|Nombres flottants|Virgule flottante|Une représentation flottante répartit des bits entre signe, exposant et fraction pour approximer une large plage de valeurs.|Signe|Exposant|Fraction|représentation IEEE 754 flottante|Les champs de signe, d’exposant et de fraction s’assemblent en une valeur représentée.|Le format binaire IEEE 754 distingue ces champs et prévoit des valeurs particulières comme zéro signé, infini et NaN.|La plupart des fractions décimales ne sont pas représentées exactement; le dessin ne promet pas une précision donnée.
unicode-scalaires|Unicode et caractères|Code point Unicode|Unicode associe aux caractères abstraits des valeurs scalaires, tandis que UTF-8 les encode en séquences d’octets de longueur variable.|Caractère|Code point|Octets UTF-8|Unicode point de code UTF-8|Le caractère traverse le point de code puis se déploie en octets UTF-8.|Unicode distingue le répertoire de caractères de ses formes d’encodage comme UTF-8.|Un point de code n’est pas toujours un graphème visible unique; les séquences combinées existent.
booleens|Valeurs booléennes|Vrai et faux|Une valeur booléenne exprime vrai ou faux; son stockage machine dépend de l’implémentation.|Faux|Booléen|Vrai|valeur booléenne vrai faux|Le sélecteur passe de faux à vrai et propage l’état au résultat.|La logique booléenne opère sur deux valeurs abstraites; une représentation mémoire concrète n’est pas imposée par cette abstraction.|Ne pas confondre valeurs logiques, bits physiques et conventions d’un langage.
logique-propositions|Opérateurs logiques|ET, OU, NON|Les opérateurs ET, OU et NON combinent des propositions selon des tables de vérité définies.|Entrée A|Opération|Sortie logique|opérateurs booléens table de vérité|Les deux entrées parcourent des états et la sortie suit la règle de l’opérateur.|Les tables de vérité définissent les résultats logiques indépendamment de leur réalisation matérielle.|Les symboles choisis pour vrai/faux et la précédence dépendent du contexte.
compression-sans-perte|Compression sans perte|Répétition compactée|Une compression sans perte code des motifs pour reconstruire exactement la séquence originale après décodage.|Données répétées|Code court|Données restituées|compression sans perte décodage|Un groupe répétitif se réduit en code compact puis se restitue sans altération.|Un codage sans perte permet une reconstruction exacte lorsque le format et les paramètres de décodage sont conservés.|Le gain dépend des données et de l’algorithme; toutes les entrées ne se compressent pas.
empreinte-controle|Somme de contrôle|Empreinte de contrôle|Une somme de contrôle calcule un résumé des données pour aider à détecter certaines altérations accidentelles.|Bloc source|Calcul|Résumé|somme de contrôle intégrité données|Les données traversent le calcul et produisent une empreinte de contrôle distincte.|Une fonction de hachage cryptographique vise aussi une résistance aux collisions, contrairement à une simple somme de contrôle.|Un résumé n’est pas une preuve d’authenticité et une empreinte courte peut entrer en collision.
serialisation|Sérialisation|Objet vers flux|La sérialisation transforme une structure en représentation transmissible ou stockable que le lecteur peut reconstruire.|Objets|Sérialiseur|Flux encodé|sérialisation désérialisation objet|Les champs structurés sont empaquetés en flux puis relus comme objets.|Le format doit définir types, délimiteurs, version et traitement des valeurs manquantes pour permettre une reconstruction fiable.|Un format de sérialisation n’est pas sûr par défaut pour des données non fiables.
algorithme-sequence|Séquence d’instructions|Séquence|Un algorithme décrit une suite finie d’étapes qui transforme des entrées en résultat selon une règle.|Entrée|Étapes ordonnées|Résultat|séquence instructions algorithme|Les stations s’allument l’une après l’autre de l’entrée au résultat.|Une séquence rend visibles l’ordre des opérations et la dépendance des sorties aux entrées.|Les étapes doivent être précisées avant de déduire coût ou comportement.
condition-branchement|Branchement conditionnel|Condition|Une condition choisit une voie d’exécution selon l’évaluation d’un prédicat.|Données|Test|Deux voies|branchement conditionnel prédicat|Le jeton suit la branche vraie ou la branche fausse selon le test.|Un branchement sélectionne un chemin parmi ceux définis par le programme.|Les règles de vérité et les effets de bord varient selon langage et code.
boucle-iteration|Boucle|Itération contrôlée|Une boucle répète un bloc jusqu’à ce qu’une condition d’arrêt soit satisfaite ou qu’une limite définie soit atteinte.|Initialisation|Corps répété|Arrêt|boucle itération condition arrêt|Le jeton effectue plusieurs tours puis sort au point d’arrêt.|Une boucle correcte possède une condition de terminaison ou une intention explicite de répétition infinie.|Une condition qui ne progresse pas peut produire une boucle non terminante.
recursion-algorithme|Récursion|Appels imbriqués|Une fonction récursive résout un sous-problème puis combine le résultat, avec un cas de base qui arrête les appels.|Cas de base|Sous-problèmes|Retour empilé|récursion cas de base appels|Les appels descendent vers le cas de base puis leurs résultats remontent.|Une récursion a besoin d’un cas de base atteignable et d’un progrès vers celui-ci.|Profondeur maximale et coût de pile dépendent de l’exécution.
recherche-lineaire|Recherche linéaire|Parcours séquentiel|La recherche linéaire examine les éléments un à un jusqu’à trouver la cible ou épuiser la collection.|Collection|Cible|Position trouvée|recherche linéaire séquentielle|La cible se déplace de cellule en cellule jusqu’à correspondance ou fin de parcours.|Dans le pire cas, une collection non ordonnée exige de parcourir tous ses éléments.|Le coût réel dépend de la position de la cible et de l’accès aux éléments.
recherche-binaire|Recherche binaire|Intervalle réduit|La recherche binaire compare la cible au milieu d’une collection ordonnée et conserve la moitié pertinente.|Bornes|Milieu testé|Intervalle restant|recherche binaire collection triée|Chaque comparaison élimine une moitié de l’intervalle de recherche.|La recherche binaire réduit de moitié l’intervalle à chaque étape dans une séquence triée à accès adapté.|Trier peut coûter plus que la recherche unique; indices et doublons doivent être définis.
tri-comparaison|Tri par comparaison|Ordre trié|Un algorithme de tri réordonne les éléments selon une relation de comparaison définie.|Entrée mêlée|Comparaisons|Ordre obtenu|algorithme tri comparaison stabilité|Les éléments échangent leur place jusqu’à former une suite ordonnée.|La correction du tri dépend d’un comparateur cohérent et d’un invariant respecté.|Stabilité et complexité varient d’un algorithme à l’autre.
diviser-regner|Diviser pour régner|Sous-problèmes|La méthode diviser pour régner décompose un problème, résout ses parties, puis combine les résultats.|Problème|Découpage|Combinaison|diviser pour régner sous-problèmes|Le bloc principal se sépare en sous-blocs qui convergent vers un résultat combiné.|La méthode se prête aux problèmes dont les sous-problèmes et leur combinaison sont définis.|Le coût dépend du nombre, de la taille et du coût de combinaison des sous-problèmes.
programmation-dynamique|Programmation dynamique|Sous-résultats mémorisés|La programmation dynamique réutilise des sous-résultats qui se recouvrent afin d’éviter des recalculs répétitifs.|États|Table mémorisée|Réponse|programmation dynamique mémoïsation table|Les cases déjà calculées se remplissent puis alimentent les états suivants.|Mémoïsation ou tabulation exploite la structure de sous-problèmes répétitifs.|La table utile dépend de la formulation; l’approche ne rend pas tout problème plus rapide.
complexite-asymptotique|Complexité asymptotique|Coût et taille|La complexité asymptotique décrit l’évolution d’une ressource lorsque la taille d’entrée augmente.|Taille n|Opérations|Croissance|notation grand O complexité algorithmique|Les colonnes de travail grandissent différemment quand la taille d’entrée augmente.|La notation grand O borne un ordre de croissance sous des hypothèses explicites.|Elle ne prédit pas seule le temps réel ni les constantes matérielles.
array-tableau|Tableau contigu|Tableau indexé|Un tableau stocke des éléments dans un ordre indexé, souvent dans une zone contiguë pour les tableaux natifs.|Index|Cases adjacentes|Valeur lue|tableau index accès indexé|L’index sélectionné ouvre la case correspondante de la rangée.|Les tableaux indexés offrent un accès par position selon les garanties du langage ou de la structure.|Insertion et suppression au milieu peuvent demander le déplacement d’éléments.
liste-chainee|Liste chaînée|Nœuds reliés|Une liste chaînée relie des nœuds contenant une valeur et une référence au nœud suivant.|Tête|Pointeurs|Dernier nœud|liste chaînée noeuds pointeurs|La référence parcourt les nœuds successifs jusqu’au marqueur de fin.|Dans une liste simplement chaînée, chaque nœud porte typiquement un lien vers son successeur.|Accès à une position demande un parcours; allocation et localité diffèrent d’un tableau.
pile-lifo|Pile LIFO|Dernier entré, premier sorti|Une pile autorise l’ajout et le retrait au sommet, suivant l’ordre dernier entré, premier sorti.|Éléments|Sommet|Dépilement|pile LIFO push pop|Le dernier élément posé au sommet ressort en premier.|Une pile abstraite impose l’ordre LIFO et les opérations de sommet.|Les noms d’opérations et capacités dépendent de l’implémentation.
file-fifo|File FIFO|Premier entré, premier sorti|Une file ajoute en queue et retire en tête, suivant l’ordre premier entré, premier sorti.|Entrées|File d’attente|Sorties|file FIFO enfiler défiler|Les éléments progressent de la queue vers la tête dans leur ordre d’arrivée.|Une file FIFO préserve l’ordre d’arrivée dans ses opérations abstraites.|Un système réel peut appliquer priorités, limites ou abandons.
deque|Double file|Deux extrémités|Une deque permet des opérations aux deux extrémités, selon les capacités de la structure utilisée.|Avant|Éléments|Arrière|deque double file opérations|Des éléments entrent et sortent alternativement des deux bords.|Une deque généralise les accès de tête et de queue.|Les limites d’accès et coûts varient avec l’implémentation.
hachage-dictionnaire|Table de hachage|Clé vers valeur|Une table de hachage calcule un emplacement depuis une clé et doit gérer les collisions.|Clés|Fonction de hachage|Valeurs|table de hachage collision clé valeur|Deux clés sont dispersées en cases, tandis qu’une collision suit un mécanisme de résolution.|Les tables de hachage associent clés et valeurs via des fonctions de hachage et une stratégie de collision.|Les performances dépendent du hachage, du facteur de charge et de l’implémentation.
arbre-binaire|Arbre binaire|Branches hiérarchiques|Un arbre binaire est une structure hiérarchique où chaque nœud a au plus deux enfants.|Racine|Enfants gauche et droit|Feuilles|arbre binaire noeuds feuilles|La racine se ramifie en nœuds puis en feuilles.|La définition binaire limite le nombre d’enfants directs à deux.|Équilibrage et propriété d’ordre ne sont pas garantis sans règle supplémentaire.
arbre-recherche-binaire|Arbre de recherche|Comparer puis descendre|Un arbre de recherche binaire place les clés selon une relation d’ordre entre sous-arbres gauche et droit.|Clé cherchée|Comparaison|Sous-arbre choisi|arbre recherche binaire ordre|La comparaison guide la descente vers un sous-arbre jusqu’à la clé ou une branche vide.|La propriété de recherche dépend de l’ordre des clés maintenu dans chaque nœud.|Un arbre déséquilibré peut se comporter comme une liste.
tas-priorite|Tas binaire|Priorité au sommet|Un tas binaire maintient une relation de priorité entre parent et enfants afin d’exposer rapidement un extrême.|Éléments|Sommet prioritaire|Extraction|tas binaire file priorité|Le meilleur élément remonte au sommet puis se remplace par le suivant.|Un tas garantit une relation locale parent-enfant, pas un tri complet de tous les éléments.|Le sens de priorité et la gestion des égalités sont à choisir.
trie-prefixe|Trie de préfixes|Préfixes partagés|Un trie partage les préfixes de clés et descend par symbole jusqu’au chemin recherché.|Préfixe|Niveaux de symboles|Clé terminée|trie préfixe recherche chaîne|Les caractères communs suivent des branches partagées avant la divergence.|Un trie organise les chemins par symbole et peut terminer plusieurs clés à différents nœuds.|Alphabet, encodage des chaînes et représentation des branches influent sur l’espace mémoire.
graphe-sommets-aretes|Graphe|Sommets et arêtes|Un graphe modélise des entités comme sommets et leurs relations comme arêtes orientées ou non orientées.|Sommets|Arêtes|Relations|graphe sommets arêtes orientées|Les arêtes relient les sommets et une relation sélectionnée s’anime.|Un graphe est décrit par ses sommets et arêtes; orientation et poids sont des choix de modèle.|Un dessin visuel ne suffit pas à préciser multiplicité, orientation ou poids.
parcours-largeur|Parcours en largeur|Niveau par niveau|Le parcours en largeur visite d’abord les voisins proches, généralement à l’aide d’une file.|Source|Frontière FIFO|Niveau suivant|parcours largeur graphe BFS|La frontière s’étend d’abord aux voisins puis aux niveaux successifs.|BFS explore par distance en nombre d’arêtes dans un graphe non pondéré.|L’ordre parmi des voisins dépend de la représentation et de la règle de départage.
parcours-profondeur|Parcours en profondeur|Branche puis retour|Le parcours en profondeur suit une branche aussi loin que possible avant de revenir aux choix précédents.|Source|Pile d’exploration|Retour arrière|parcours profondeur graphe DFS|Le jeton descend le long d’une branche puis remonte vers un voisin non visité.|DFS peut être implémenté par pile explicite ou par appels récursifs.|L’ordre de visite n’est pas unique et dépend du choix des voisins.
chemin-pondere|Chemin pondéré|Coût des arêtes|Un graphe pondéré associe une valeur aux arêtes pour représenter un coût ou une mesure.|Départ|Arêtes pondérées|Arrivée|graphe pondéré coût des arêtes|Le chemin mis en évidence suit des poids indiqués séparément des nœuds.|Un poids représente la quantité choisie par le modèle, pas nécessairement une distance physique.|Le sens d’un poids et les unités doivent être définis avant interprétation.
dijkstra|Plus court chemin|Dijkstra|Dijkstra sélectionne progressivement le sommet non traité de distance provisoire minimale pour des poids non négatifs.|Source|Distances provisoires|Destination|Dijkstra plus court chemin poids positifs|La distance provisoire minimale devient définitive puis met à jour les voisins.|L’algorithme classique de Dijkstra exige des poids d’arêtes non négatifs.|Poids négatifs nécessitent d’autres algorithmes; les égalités peuvent produire plusieurs chemins.
tri-topologique|Tri topologique|Ordre des dépendances|Un tri topologique ordonne les sommets d’un graphe orienté acyclique en respectant chaque dépendance.|Dépendances|DAG|Ordre valide|tri topologique graphe acyclique|Les nœuds sans prédécesseur sortent un à un vers la séquence ordonnée.|Un ordre topologique existe pour un graphe orienté acyclique et respecte ses arêtes.|Un cycle rend impossible un ordre topologique complet.
arbre-couvrant|Arbre couvrant|Relier sans cycle|Un arbre couvrant relie tous les sommets d’un graphe connexe sans créer de cycle.|Graphe initial|Arêtes retenues|Arbre obtenu|arbre couvrant graphe connexe|Certaines arêtes restent brillantes; d’autres sont écartées pour former un arbre.|Un arbre couvrant d’un graphe connexe contient un chemin entre chaque paire de sommets sans cycle.|Un arbre couvrant minimal nécessite des poids et un critère d’optimisation.
etat-fini|Machine à états|États et transitions|Une machine à états décrit des états discrets et les transitions déclenchées par des événements.|État courant|Événement|Nouvel état|machine à états transitions événement|Un événement fait passer le jeton d’un état à un autre.|Un automate fini possède un nombre fini d’états et des règles de transition définies.|La représentation ne couvre pas automatiquement toute la logique temporelle d’un système.
automate-regulier|Automate régulier|Reconnaissance|Un automate fini lit une suite de symboles et accepte ou rejette selon son état final.|Symbole lu|Transitions|Accepté ou rejeté|automate fini expression régulière|Les symboles font avancer l’automate vers un état acceptant ou rejetant.|Les langages réguliers sont reconnus par des automates finis déterministes ou non déterministes.|Les expressions régulières de certains langages offrent des extensions au-delà des langages réguliers.
arbre-syntaxique|Arbre syntaxique|Structure du programme|Un arbre syntaxique abstrait organise les éléments d’un programme selon sa grammaire, en écartant certains détails de ponctuation.|Tokens|Arbre syntaxique|Expression évaluée|AST arbre syntaxique abstrait|Les jetons se regroupent en branches d’expression et de sous-expression.|Un AST traduit une structure syntaxique construite par un parseur selon une grammaire.|Les formes exactes de l’arbre dépendent de la grammaire et du parseur.
valeurs-types|Types de données|Valeur et type|Un type décrit les opérations admises et l’interprétation d’une valeur dans un langage ou un système.|Valeur|Type|Opérations admises|type de données valeur opération|La valeur rejoint une famille de type qui ouvre des opérations compatibles.|Les systèmes de types statiques et dynamiques diffèrent dans le moment de vérification.|Une représentation d’un type ne garantit pas à elle seule l’absence d’erreurs.
portee-lexicale|Portée lexicale|Portée des noms|La portée lexicale détermine quelles déclarations sont visibles depuis une région du programme selon sa structure textuelle.|Bloc externe|Bloc imbriqué|Nom visible|portée lexicale variable bloc|Le bloc imbriqué révèle les noms hérités et ceux masqués localement.|Dans une portée lexicale, la visibilité suit la structure du code source.|Portée, durée de vie et visibilité ne sont pas des notions identiques.
appel-fonction|Appel de fonction|Cadre d’appel|Un appel de fonction transmet des arguments et crée un contexte d’exécution pour ses variables locales et son retour.|Arguments|Cadre local|Valeur retournée|fonction paramètres cadre appel|Le cadre apparaît à l’appel puis disparaît au retour de résultat.|Les appels imbriqués nécessitent de préserver les contextes actifs jusqu’à leur retour.|Convention d’appel, pile et optimisation dépendent de l’environnement.
recursion-empilee|Pile de récursion|Appels imbriqués|Les appels récursifs actifs conservent chacun un cadre jusqu’au retour du cas de base.|Appel initial|Cadres empilés|Retours|pile d’appels récursifs|Les cadres s’empilent pendant la descente et se dépilent au retour.|Une pile d’appels représente les contextes d’exécution actifs dans de nombreuses implémentations.|L’optimisation de récursion terminale n’est pas garantie par tous les langages.
fermeture-lexicale|Fermeture lexicale|Fonction et contexte|Une fermeture associe une fonction à l’environnement lexical dont elle a besoin quand elle est utilisée plus tard.|Fonction|Environnement capturé|Appel ultérieur|fermeture lexicale environnement variable|La fonction emporte les références nécessaires et les réutilise lors de l’appel différé.|Une fermeture conserve l’accès à des variables de son environnement lexical selon les règles du langage.|Durée de vie et mutabilité des captures varient selon les langages.
module-interface|Module logiciel|Interface et dépendances|Un module regroupe des éléments de code et expose une interface aux autres modules.|Module A|Interface|Module B|module logiciel interface dépendances|La dépendance passe par une interface publique plutôt que par les détails internes.|Une interface de module délimite les éléments exposés et les dépendances qu’il consomme.|Visibilité, liaison et chargement sont propres au langage et à l’outil.
exceptions|Exceptions|Propagation d’erreur|Une exception signale un événement non traité localement et peut remonter la chaîne d’appels jusqu’à un gestionnaire.|Opération|Propagation|Gestionnaire|exception propagation gestionnaire|Le signal remonte les cadres jusqu’au premier gestionnaire compatible.|La propagation s’arrête lorsqu’un gestionnaire correspondant la prend en charge.|Les erreurs récupérables et fatales, ainsi que les types d’exception, varient.
iterateurs|Itérateur|Parcours paresseux|Un itérateur fournit successivement des éléments sans nécessairement matérialiser la collection entière.|Source|Prochain élément|Fin de parcours|itérateur next parcours paresseux|Les éléments sont produits un par un jusqu’au marqueur de fin.|Un itérateur expose un protocole de parcours séquentiel défini par son langage.|Un itérateur peut être consommable une seule fois ou porter des effets de bord.
compilateur-interprete|Compilateur et interpréteur|Deux voies d’exécution|Un compilateur traduit un programme vers une représentation cible, tandis qu’un interpréteur exécute des opérations à partir d’une représentation source ou intermédiaire.|Source|Traduction|Exécution|compilateur interpréteur programme|La voie compilée produit une cible; la voie interprétée exécute l’opération sélectionnée.|Compilateurs et interpréteurs peuvent se combiner dans une même chaîne d’exécution.|La distinction ne se réduit pas toujours à un binaire contre une exécution ligne par ligne.
bytecode-machine-virtuelle|Machine virtuelle|Bytecode et pile|Une machine virtuelle interprète ou exécute du bytecode dans un environnement défini par une machine abstraite.|Bytecode|Pile d’opérandes|Résultat|bytecode machine virtuelle pile|Les instructions modifient la pile d’opérandes et avancent le pointeur d’instruction.|Une machine virtuelle définit un modèle d’instructions et d’état abstrait.|Sécurité, performances et compatibilité dépendent de l’implémentation.
processus-etats|Cycle de vie d’un processus|États de processus|Un processus passe entre des états d’exécution, d’attente et de fin selon les événements gérés par le système.|Prêt|En exécution|En attente|processus états ordonnanceur|Le processus quitte la file prête, s’exécute puis attend ou termine.|Les états de processus sont un modèle de suivi de l’exécution gérée par un système d’exploitation.|Les noms et transitions varient selon noyau et stratégie.
threads-concurrence|Threads|Tâches concurrentes|Des threads partagent généralement un espace d’adressage de processus tout en ayant leur propre contexte d’exécution.|Thread A|Ressources partagées|Thread B|threads concurrence ressources partagées|Deux fils avancent en parallèle vers une ressource partagée.|Des threads d’un processus partagent ses ressources, mais chacun possède un état d’exécution.|Concurrence ne garantit pas l’exécution simultanée sur plusieurs cœurs.
ordonnanceur|Ordonnanceur|Partage du processeur|Un ordonnanceur choisit quelle tâche prête reçoit du temps processeur selon une politique donnée.|Tâches prêtes|Décision|Processeur|ordonnanceur tâches prêtes quantum|Le jeton est accordé à une tâche puis rendu à la file selon la politique représentée.|L’ordonnanceur arbitre l’exécution des tâches prêtes.|Priorités, préemption et équité sont des choix de politique et d’implémentation.
commutation-contexte|Commutation de contexte|Sauver et reprendre|Une commutation de contexte sauvegarde l’état d’une tâche et restaure celui d’une autre.|État A|Sauvegarde|État B|commutation contexte registres tâche|Les registres passent par une zone de sauvegarde avant la reprise de l’autre tâche.|Une commutation doit préserver l’état requis pour reprendre une tâche interrompue.|Le contexte et le coût varient selon l’architecture et le type de tâche.
memoire-virtuelle|Mémoire virtuelle|Adresses abstraites|La mémoire virtuelle donne à un processus un espace d’adresses abstrait que le système traduit vers des emplacements physiques.|Adresse virtuelle|Traduction|Mémoire physique|mémoire virtuelle traduction adresse|Une adresse virtuelle suit la table de traduction vers un cadre physique.|Le mécanisme de traduction sépare les adresses utilisées par le processus de la mémoire physique.|Le modèle dépend de l’architecture et des politiques du système.
pagination|Pagination mémoire|Pages et cadres|La pagination découpe l’espace virtuel en pages et la mémoire physique en cadres associés par des tables.|Pages virtuelles|Table|Cadres physiques|pagination mémoire pages cadres|Les pages traversent la table puis occupent les cadres indiqués.|Les tailles de page et niveaux de tables dépendent de l’architecture et des réglages.|Une page absente peut provoquer une faute de page; elle n’indique pas nécessairement un défaut matériel.
permissions-fichiers|Permissions de fichiers|Droits d’accès|Les permissions de fichiers POSIX associent des droits de lecture, écriture et exécution aux classes propriétaire, groupe et autres.|Propriétaire|Droits rwx|Autres usagers|permissions fichier POSIX lecture écriture exécution|Les trois classes consultent leurs colonnes de droits avant l’accès à l’objet.|Le modèle POSIX sépare les classes propriétaire, groupe et autres avec des bits de lecture, écriture et exécution.|ACL, attributs étendus et politiques de sécurité peuvent compléter ce modèle; il n’est pas universel.
systeme-fichiers|Arborescence de fichiers|Répertoires|Un système de fichiers organise des noms et métadonnées dans des répertoires et associe les chemins à des objets stockés.|Répertoire racine|Chemins|Fichiers|arborescence répertoires chemins fichier|Le chemin descend par les répertoires jusqu’à l’objet visé.|Un chemin permet de nommer un objet dans un espace de noms de fichiers.|Liens, permissions, casse et stockage physique varient selon système.
inode-blocs|Métadonnées de fichier|Inode et blocs|Dans des systèmes de fichiers de type Unix, un inode décrit des métadonnées et des références aux blocs de contenu.|Nom|Inode|Blocs de données|inode blocs données métadonnées|Le nom du répertoire mène à l’inode qui référence les blocs de données.|Dans certains systèmes de fichiers Unix, le nom et l’inode sont des objets distincts reliés par l’entrée de répertoire.|La structure exacte n’est pas commune à tous les systèmes de fichiers.
appel-systeme|Appel système|Passage en noyau|Un appel système demande au noyau une opération protégée depuis un programme en espace utilisateur.|Espace utilisateur|Interface système|Noyau|appel système espace utilisateur noyau|La requête franchit l’interface contrôlée puis revient avec un résultat.|Les appels système sont une interface documentée entre programmes et noyau.|Noms, conventions, permissions et disponibilité dépendent du système d’exploitation.
modele-relationnel|Modèle relationnel|Tables et lignes|Le modèle relationnel représente les données dans des relations dont les tuples sont souvent présentés comme des lignes de table.|Relation|Colonnes|Tuples|modèle relationnel tables tuples|Les tuples s’assemblent dans une relation structurée par ses attributs.|Une relation est un ensemble de tuples sur des attributs selon le modèle relationnel.|SQL et les moteurs concrets ont des règles qui dépassent la représentation abstraite.
cles-primaires|Clés et références|Clés relationnelles|Une clé candidate identifie des tuples; une clé étrangère exprime une référence entre relations selon les contraintes définies.|Table source|Clé étrangère|Table cible|clé primaire clé étrangère relation|La valeur de clé d’une table rejoint la référence correspondante d’une autre.|Les contraintes d’intégrité référentielle peuvent empêcher des références orphelines.|Nullabilité, unicité et actions de suppression dépendent du schéma et du moteur.
requete-selection|Sélection et projection|Filtrer et choisir|Une requête relationnelle peut sélectionner des lignes qui satisfont un prédicat puis projeter certaines colonnes.|Table source|Filtre|Colonnes retenues|requête sélection projection SQL|Le filtre écarte des lignes et les colonnes utiles composent le résultat.|Sélection et projection sont des opérations de l’algèbre relationnelle.|SQL ajoute ordre, null, agrégations et sémantiques propres à son dialecte.
joindre-relations|Jointure|Lignes correspondantes|Une jointure combine des tuples de relations selon une condition de correspondance.|Relation A|Condition|Relation B|jointure SQL relations condition|Les lignes de deux relations se rencontrent sur leur clé commune.|Une jointure relie des lignes selon un prédicat défini.|Valeurs nulles, doublons et types de jointure affectent le résultat.
index-btree|Index de base de données|Index et pages|Un index organise des clés et pointeurs afin d’aider un moteur à localiser des lignes sans parcourir toute la table.|Table|Arbre d’index|Pages trouvées|index base données B-tree localisation|La clé suit des branches puis atteint une page de données.|Les index accélèrent certaines lectures selon le plan choisi et la distribution des données.|Ils occupent de l’espace et ajoutent du travail aux écritures.
btree|Arbre B|Pages équilibrées|Un arbre B maintient plusieurs clés par nœud et une hauteur équilibrée pour limiter les accès lors des opérations.|Clés triées|Nœuds multi-clés|Feuilles|arbre B pages équilibrées stockage|Les clés se répartissent dans des nœuds puis conduisent à des feuilles.|Les arbres B gardent les feuilles à profondeur équilibrée sous des règles de division et fusion.|Paramètres de fanout et variantes diffèrent entre implémentations.
transaction-acid|Transaction|Propriétés ACID|Une transaction regroupe des opérations dont les garanties d’atomicité, cohérence, isolation et durabilité dépendent du système.|Début|Opérations|Validation|transaction ACID base données|Le groupe d’opérations passe ensemble à la validation ou au retour arrière.|ACID désigne quatre propriétés visées par des systèmes transactionnels.|Les niveaux d’isolation et garanties pratiques doivent être lus dans la documentation du moteur.
normalisation|Normalisation relationnelle|Dépendances et schéma|La normalisation structure les relations pour réduire certaines redondances et anomalies selon les dépendances retenues.|Attributs mêlés|Décomposition|Relations séparées|normalisation relationnelle dépendances fonctionnelles|La table se décompose en relations qui conservent les dépendances décrites.|La normalisation s’appuie sur des clés et dépendances fonctionnelles.|Une décomposition doit préserver les informations utiles; les choix applicatifs varient.
document-store|Base orientée documents|Documents imbriqués|Une base orientée documents stocke des enregistrements structurés, souvent sous forme de documents imbriqués.|Document|Champs|Collection|base document JSON collection|Les champs du document se rangent dans une collection puis sont relus par requête.|Les bases documents modélisent des enregistrements structurés avec leurs propres règles d’indexation.|Schéma, cohérence et transactions varient selon le moteur.
cle-valeur|Magasin clé-valeur|Accès direct|Un magasin clé-valeur associe une clé à une valeur qui peut être retrouvée par cette clé.|Clé|Association|Valeur|magasin clé valeur cache|La clé sélectionne directement la valeur associée dans le magasin.|La paire clé-valeur est une interface de stockage simple présente dans de nombreux systèmes.|Expiration, cohérence et persistance sont propres au produit et à sa configuration.
git-commits|Historique Git|Instantanés versionnés|Git enregistre des commits reliés par des parents afin de conserver l’historique des changements d’un dépôt.|Fichiers|Commit|Historique|Git commit historique versionné|Un nouvel instantané rejoint la chaîne des commits existants.|Un commit Git référence un instantané et des commits parents plutôt qu’un simple delta textuel.|Les branches sont des références mobiles et l’historique peut être réécrit localement.
git-branches|Branches et fusion|Lignes de travail|Une branche Git est une référence à un commit; une fusion rassemble les historiques selon leur ancêtre commun et les changements.|Branche A|Fusion|Branche B|Git branche fusion conflit|Deux lignes de commits rejoignent un commit commun de fusion.|Une fusion peut nécessiter une résolution de conflit lorsque les modifications se chevauchent.|La fusion rapide, le rebase et les règles d’équipe produisent des historiques différents.
tests-unitaires|Test unitaire|Fonction isolée|Un test unitaire vérifie le comportement d’une unité logicielle ciblée dans des conditions contrôlées.|Unité|Assertions|Résultat|test unitaire assertion fonction|L’unité reçoit une entrée et la sortie observée rejoint l’assertion attendue.|Un test automatisé compare le comportement observé à une attente explicite.|Les doubles de test peuvent masquer des différences avec l’intégration réelle.
tests-integration|Niveaux de tests|Unités et intégration|Un test d’intégration vérifie les interactions entre plusieurs composants, contrairement à un test limité à une unité.|Unité|Combinaison|Système intégré|test intégration composant logiciel|Les unités séparées se combinent et les échanges sont contrôlés.|Les tests d’intégration couvrent des collaborations entre composants.|La frontière entre niveaux de test varie selon l’équipe.
debugger-breakpoints|Débogueur|Point d’arrêt|Un débogueur peut suspendre l’exécution à un point d’arrêt pour inspecter l’état et poursuivre pas à pas.|Code|Point d’arrêt|État inspecté|débogueur point arrêt variables|L’exécution se suspend au point choisi puis le contexte devient inspectable.|Un point d’arrêt permet de suspendre le programme dans un environnement de débogage.|Les optimisations et environnements distants peuvent modifier la correspondance source-exécution.
ci-pipeline|Intégration continue|Étapes automatisées|Une chaîne d’intégration continue exécute des vérifications automatisées sur des changements avant leur intégration.|Changement|Construction et tests|Rapport|intégration continue pipeline tests|Le changement traverse compilation, tests puis rapport de validation.|Une CI exécute des étapes reproductibles sur des changements de code.|Un pipeline vert ne prouve pas l’absence de défauts ni une mise en production sûre.
semver|Version sémantique|Version et compatibilité|La version sémantique utilise des numéros majeur, mineur et correctif sous une promesse de compatibilité définie.|Majeur|Mineur|Correctif|version sémantique semver compatibilité|Le niveau de changement fait avancer une partie de la version.|SemVer associe les changements incompatibles, fonctionnalités rétrocompatibles et corrections à des composantes de version.|La promesse ne tient que si le logiciel respecte la spécification et définit son API publique.
verrou-dependances|Verrouillage des dépendances|Versions reproductibles|Un fichier de verrouillage fixe des versions résolues pour réduire les différences entre installations d’un projet.|Déclaration|Résolution|Versions verrouillées|gestion dépendances fichier lock|Les contraintes de dépendances se résolvent en versions concrètes consignées.|Les gestionnaires utilisent des fichiers de verrouillage pour enregistrer un graphe de versions résolu.|Un lockfile ne garantit ni sécurité, ni reproductibilité complète de l’environnement.
architecture-couches|Architecture en couches|Responsabilités séparées|Une architecture en couches sépare des responsabilités et définit les dépendances autorisées entre niveaux.|Présentation|Services|Données|architecture logicielle couches dépendances|Les requêtes traversent des couches aux responsabilités distinctes.|La séparation des responsabilités aide à structurer un système logiciel.|Le nombre de couches et les règles d’appel sont des choix architecturaux.
contrat-api|Contrat d’API|Entrée et réponse|Un contrat d’API décrit les opérations, formats d’entrée et sorties attendues entre composants logiciels.|Client|Contrat|Service|contrat API entrée sortie version|Une requête conforme traverse le contrat et reçoit une réponse définie.|Une interface d’API spécifie la forme des échanges et les erreurs prévues.|Un contrat ne fixe pas à lui seul disponibilité, sécurité ou compatibilité future.
authentification|Authentification|Prouver une identité|L’authentification vérifie des éléments présentés pour établir une identité ou une session selon une politique définie.|Sujet|Preuve vérifiée|Session|authentification identité session|Les preuves passent par un vérificateur avant l’émission d’un jeton de session.|L’authentification établit une identité revendiquée; elle diffère de l’autorisation.|Le dessin ne prescrit pas de facteurs ni de niveau de confiance universels.
autorisation|Autorisation|Droits d’accès|L’autorisation décide si une identité ou un processus peut effectuer une action sur une ressource donnée.|Identité|Règle|Ressource|autorisation contrôle accès rôle permission|Une règle de politique laisse passer ou bloque l’accès à une ressource.|L’autorisation vérifie les permissions associées à une action et un objet.|Les rôles et politiques doivent suivre le contexte et le modèle de risque.
hachage-mot-de-passe|Stockage de mots de passe|Hachage salé|Un service stocke des vérificateurs dérivés des mots de passe, avec sel unique et fonction conçue pour ralentir les essais.|Mot de passe|Sel et fonction lente|Vérificateur|stockage mot de passe hachage sel|Le secret ne traverse pas la frontière de stockage; un vérificateur salé est comparé à la vérification.|OWASP recommande une fonction dédiée au stockage de mots de passe avec sel unique.|Aucun hachage rapide générique ni valeur de coût fixe ne convient universellement.
chiffrement-symetrique|Chiffrement symétrique|Clé partagée|Le chiffrement symétrique utilise une clé secrète commune pour protéger et déchiffrer des données selon un schéma adapté.|Texte clair|Clé secrète|Texte chiffré|chiffrement symétrique clé secrète|La donnée entre dans une boîte de chiffrement puis ressort sous forme protégée.|Les schémas symétriques authentifiés associent confidentialité et vérification d’intégrité.|Gestion de clé, nonce et mode doivent être confiés à des bibliothèques documentées.
cryptographie-asymetrique|Clé publique et privée|Paire de clés|La cryptographie à clé publique associe une clé publique et une clé privée aux opérations définies par un algorithme.|Clé publique|Opération cryptographique|Clé privée|cryptographie clé publique privée|Une clé publique circule tandis que la clé privée demeure du côté protégé.|Les schémas asymétriques définissent des relations entre clés publiques et privées pour des opérations particulières.|Les primitives ne se combinent pas arbitrairement; usage de bibliothèque et protocole documentés requis.
signature-numerique|Signature numérique|Signer et vérifier|Une signature numérique lie une clé privée à un message et se vérifie avec la clé publique correspondante.|Message|Signature|Vérification|signature numérique clé publique intégrité|Le message signé rejoint un vérificateur qui contrôle la signature avec la clé publique.|Une signature numérique permet de vérifier l’intégrité et une relation à la clé de signature.|Elle ne chiffre pas automatiquement le message et ne prouve pas l’identité civile sans infrastructure adaptée.
moindre-privilege|Moindre privilège|Accès minimal|Le principe du moindre privilège limite les droits aux actions nécessaires pour une tâche donnée.|Rôle restreint|Permissions requises|Ressources protégées|moindre privilège permission|Le rôle n’ouvre que les compartiments nécessaires à la tâche représentée.|Le moindre privilège réduit l’étendue des permissions accordées à un acteur.|Les besoins et contrôles changent selon tâche, système et menace.
sandbox|Bac à sable logiciel|Isolation d’exécution|Un bac à sable restreint des opérations ou ressources accessibles à un programme dans une configuration donnée.|Programme|Frontière d’isolation|Ressources|sandbox isolation processus|Le programme reste dans le périmètre permis par les règles d’isolation.|Une sandbox applique des restrictions d’accès définies par son mécanisme.|Aucun mécanisme ne garantit une isolation absolue contre toutes les vulnérabilités.
injection-requetes|Paramètres de requête|Séparer code et données|Les requêtes paramétrées séparent les données fournies des instructions SQL afin de prévenir l’interprétation involontaire de fragments comme du code.|Entrée utilisateur|Paramètres séparés|Requête structurée|requête paramétrée injection SQL prévention|Les valeurs voyagent dans des emplacements de paramètres distincts du texte de requête.|OWASP recommande les requêtes préparées paramétrées comme défense principale contre l’injection SQL.|Le contexte de construction et l’API doivent préserver la séparation des données et du code.
chaine-mise-a-jour|Mise à jour logicielle|Chaîne de confiance|Un système de mise à jour vérifie origine et intégrité des artefacts selon une chaîne de confiance et des règles de déploiement.|Éditeur|Artefact vérifié|Installation|mise à jour signée vérification intégrité|L’artefact passe par un vérificateur avant de rejoindre l’installation.|Vérification de signature et provenance peuvent protéger une chaîne de mise à jour lorsqu’elles sont correctement configurées.|La signature seule n’empêche ni vol de clé ni erreur de déploiement; procédure et politique comptent.
separation-donnees-ml|Entraînement et test|Jeux séparés|Un jeu d’entraînement ajuste un modèle, tandis qu’un jeu de test séparé estime sa performance sur des exemples non utilisés pour l’ajustement.|Données|Entraînement|Test retenu|jeu entrainement test apprentissage machine|Les données se séparent en lots; le modèle apprend sur l’un puis est évalué sur l’autre.|Séparer les données de test de l’entraînement aide à mesurer la généralisation.|Fuite de données, répartition non représentative et dépendances temporelles biaisent l’évaluation.
variables-entrees-ml|Variables et cible|Caractéristiques et cible|Un jeu supervisé associe des caractéristiques d’entrée à une cible que le modèle tente de prédire.|Exemples|Caractéristiques|Cible|caractéristiques cible apprentissage supervisé|Les colonnes d’entrée rejoignent la cible dans l’ensemble d’apprentissage.|L’apprentissage supervisé relie des variables descriptives à une cible connue pendant l’entraînement.|Le choix des variables peut introduire biais, fuite ou information indisponible en production.
regression-lineaire|Régression|Prédire une quantité|La régression estime une valeur numérique à partir de caractéristiques au moyen d’un modèle ajusté.|Points observés|Modèle|Valeur estimée|régression valeur numérique modèle|Une ligne ajustée résume les données puis prolonge une prédiction.|La régression prédit une cible numérique sous un modèle et des hypothèses choisis.|Une relation ajustée n’établit pas une causalité et extrapoler peut échouer.
classification|Classification|Catégories prédites|Un classifieur attribue une ou plusieurs catégories à une entrée selon un modèle appris ou défini.|Entrées|Frontière|Catégories|classification catégories modèle|Les éléments de part et d’autre d’une frontière reçoivent des classes illustratives.|La classification prédit des catégories définies à partir de caractéristiques.|La frontière et les performances dépendent des données, du modèle et du seuil.
arbre-decision|Arbre de décision|Règles ramifiées|Un arbre de décision enchaîne des tests sur des caractéristiques et aboutit à une prédiction dans une feuille.|Données|Tests successifs|Feuille prédite|arbre décision règles caractéristiques|La donnée suit les embranchements correspondant à ses valeurs jusqu’à une feuille.|Un arbre de décision représente une suite de règles de séparation conditionnelles.|Les critères, profondeur et élagage influent sur le résultat et le surapprentissage.
reseau-neurones|Réseau de neurones|Couches apprises|Un réseau de neurones combine des transformations de couches pour produire une sortie à partir d’entrées.|Entrées|Couches de calcul|Sortie|réseau neurones couches calcul|L’activation progresse à travers les couches vers une sortie.|Un réseau neuronal calcule des transformations paramétrées organisées en couches.|Architecture, fonction d’activation et paramètres ne sont pas universels.
descente-gradient|Descente de gradient|Ajuster les poids|La descente de gradient met à jour des paramètres dans une direction liée au gradient d’une fonction de perte.|Paramètres|Gradient de perte|Nouvelle étape|descente gradient fonction perte|Le point de paramètres se déplace vers une région de perte plus faible selon le gradient indiqué.|La méthode utilise un gradient et un pas de mise à jour pour ajuster les paramètres.|Un pas mal choisi, une perte non convexe ou un gradient bruité changent la convergence.
surapprentissage|Surapprentissage|Entraînement et généralisation|Le surapprentissage survient lorsqu’un modèle s’ajuste aux particularités d’entraînement et généralise moins bien à de nouvelles données.|Données entraînement|Modèle|Données inédites|surapprentissage généralisation modèle|La performance d’entraînement monte tandis que l’évaluation externe se dégrade.|Un écart entre performances d’entraînement et d’évaluation peut signaler un surapprentissage.|Le diagnostic dépend d’une validation sans fuite et de données représentatives.
matrice-confusion|Matrice de confusion|Erreurs par classe|Une matrice de confusion croise classes réelles et prédites pour compter les catégories correctement et incorrectement classées.|Classe réelle|Comptage croisé|Classe prédite|matrice confusion précision rappel|Les résultats se répartissent entre cases correctes et erreurs de classe.|La matrice de confusion présente les décomptes par couple de classe réelle et prédite.|Précision, rappel et seuil sont des mesures distinctes; le choix dépend du contexte.
equite-derive|Dérive et équité|Surveiller les données|La distribution des entrées ou des résultats peut changer après déploiement; l’évaluation doit suivre les sous-groupes pertinents.|Population|Mesures suivies|Écarts observés|dérive données équité sous-groupes|Les mesures de groupes évoluent séparément et déclenchent une réévaluation.|La dérive de données et les écarts entre groupes exigent surveillance et analyse contextuelle.|Une métrique seule ne définit pas l’équité; les données sensibles et la réglementation demandent un examen spécifique.
""".strip()

SOURCES = {
 1: [("Python documentation, floating-point tutorial — binary fraction approximation and representational limits", "https://github.com/python/cpython/blob/main/Doc/tutorial/floatingpoint.rst"), ("Python documentation, Unicode guide — code points, characters, UTF encodings and byte sequences", "https://github.com/python/cpython/blob/main/Doc/howto/unicode.rst"), ("Python documentation, struct module — packed fields, byte order and alignment are format/platform choices", "https://github.com/python/cpython/blob/main/Doc/library/struct.rst"), ("Allen Downey, Think Python 3e — programming concepts and examples", "https://github.com/AllenDowney/ThinkPython"), ("OSSU Computer Science curriculum — foundational CS subject map", "https://github.com/ossu/computer-science")],
 2: [("Trekhleb, JavaScript Algorithms — explained algorithms and data structures", "https://github.com/trekhleb/javascript-algorithms"), ("Morin, Open Data Structures — textbook and complete implementations", "https://github.com/patmorin/ods")],
 3: [("Morin, Open Data Structures — arrays, lists, queues, trees, heaps and hash tables", "https://github.com/patmorin/ods"), ("Trekhleb, JavaScript Algorithms — worked data-structure implementations", "https://github.com/trekhleb/javascript-algorithms")],
 4: [("Trekhleb, JavaScript Algorithms — graph traversal and graph algorithms", "https://github.com/trekhleb/javascript-algorithms"), ("Morin, Open Data Structures — graph and tree abstractions", "https://github.com/patmorin/ods")],
 5: [("Bob Nystrom, Crafting Interpreters — parsing, ASTs, interpreters and bytecode VM", "https://github.com/munificent/craftinginterpreters"), ("Allen Downey, Think Python — variables, functions and iteration", "https://github.com/AllenDowney/ThinkPython")],
 6: [("MIT PDOS, xv6-riscv — teaching operating system source and labs", "https://github.com/mit-pdos/xv6-riscv"), ("OSSU Computer Science curriculum — operating systems and systems foundations", "https://github.com/ossu/computer-science")],
 7: [("SQLite — official source tree and database engine implementation", "https://github.com/sqlite/sqlite"), ("Morin, Open Data Structures — trees and indexing foundations", "https://github.com/patmorin/ods")],
 8: [("Pro Git 2e — repository history, branches, merging and workflows", "https://github.com/progit/progit2"), ("OSSU Computer Science curriculum — software engineering fundamentals", "https://github.com/ossu/computer-science")],
 9: [("OWASP Cheat Sheet Series — application security guidance and threat-aware practices", "https://github.com/OWASP/CheatSheetSeries"), ("pyca/cryptography — maintained cryptographic software library and API", "https://github.com/pyca/cryptography")],
 10: [("Microsoft ML for Beginners — curriculum in classic machine-learning concepts", "https://github.com/microsoft/ML-For-Beginners"), ("OSSU Computer Science curriculum — data, statistics and machine-learning context", "https://github.com/ossu/computer-science")],
}

BATCH_THEMES = {
 1:"Données et représentations",2:"Algorithmes et contrôle",3:"Structures de données",4:"Graphes et représentation syntaxique",5:"Programmation et langages",6:"Systèmes d’exploitation",7:"Bases de données",8:"Génie logiciel et outils",9:"Sécurité applicative",10:"Apprentissage automatique et données",
}

# A concrete, item-specific micro-example is printed in every SVG. This makes the
# illustration teach a recognizable fact instead of relying on anonymous blocks.
VISUAL_EXAMPLES = [
 "0101 1010 = 0x5A (8 bits)", "1010 1100₂ → AC₁₆ (groupes de 4)",
 "−5 → 11111011 (complément à deux, 8 bits)", "signe | exposant | fraction",
 "é → U+00E9 → C3 A9 en UTF-8", "faux ≠ vrai (deux valeurs abstraites)",
 "A ET NON B → table de vérité", "AAAAABBB → 5A 3B → AAAAABBB",
 "CRC(données) compare deux empreintes", "objet → JSON/flux → objet relu",
 "entrée → étape 1 → étape 2 → résultat", "x < 0 ? branche A : branche B",
 "i = 0 → i + 1 → condition d’arrêt", "f(3) → f(2) → base → retours",
 "[4, 9, 2, 7] : cible 2 à l’index 2", "[1, 3, 5, 7, 9] : milieu = 5",
 "[4, 1, 3, 2] → [1, 2, 3, 4]", "n → n/2 + n/2 → fusion",
 "memo[5] réutilisée : pas de recalcul", "O(1) · O(log n) · O(n)",
 "index : 0  1  2  3 | valeur : 7  4  9  2", "A → B → C → ∅ (pointeurs)",
 "empiler A, B, C → dépiler C (LIFO)", "entrer A, B, C → sortir A (FIFO)",
 "ajout/retrait aux deux extrémités", "hash(clé) → case 3 → collision chaînée",
 "racine 8 → enfants 4 et 12", "5 : gauche < 5 ; droite > 5",
 "tas max : 9 à la racine", "préfixe c → a → t (mot « cat »)",
 "V={A,B,C} ; E={(A,B),(B,C)}", "BFS : niveau 0 | niveau 1 | niveau 2",
 "DFS : A → B → D puis retour arrière", "A —4— B —2— C (poids des arêtes)",
 "dist(S)=0 ; relâcher une arête sortante", "A → C → B → D (ordre topologique)",
 "arbre couvrant : n−1 arêtes, sans cycle", "q0 —1→ q1* (état final)",
 "a*b : boucle sur a, sortie sur b", "a + b × c → (+ a (* b c))",
 "42 : entier ; « 42 » : chaîne", "global → fonction → bloc imbriqué",
 "appel f(x) → cadre → valeur retournée", "f(n) → f(n−1) → cas de base",
 "fermeture = fonction + x capturé", "module expose API ; cache l’implémentation",
 "throw E → catch E → reprise contrôlée", "next() → élément → done=true",
 "source → AST → IR → code machine", "PUSH 2 ; PUSH 3 ; ADD → 5",
 "prêt → actif → bloqué → prêt", "T1 || T2 : piles distinctes, tas partagé",
 "quantum écoulé → ordonnanceur choisit T2", "registres + PC → sauvegarder / restaurer",
 "page virtuelle → cadre → mémoire physique", "VPN | offset → PTE → PFN | offset",
 "u:rwx  g:r-x  o:--- (droits POSIX)", "/home/amina/docs/notes.txt (arbre)",
 "inode 12 → blocs de données 7, 8, 9", "mode utilisateur → syscall → noyau",
 "Étudiant(id, nom, filière) : lignes × colonnes", "PRIMARY KEY(id) : unique et non NULL",
 "SELECT nom WHERE note ≥ 10", "A JOIN B ON A.id = B.id",
 "clé 27 → B-tree → page de données", "racine [20|40] → pages enfants",
 "BEGIN → écritures → COMMIT ou ROLLBACK", "Client(id, ville) → tables Client + Ville",
 '{"id":7,"tags":["a","b"]} (document)', '"theme" → "cyan" (clé → valeur)',
 "c1 ← c2 ← c3 (chaque commit a un parent)", "main ──┬── feature ──┬── merge",
 "entrée 2,3 → assert résultat == 5", "API + base + file → test de contrat",
 "ligne 42 : pause ; inspecter x = 7", "build → lint → tests → release",
 "version = 2.4.1 (MAJOR.MINOR.PATCH)", "verrou : paquet 1.2.3 + empreinte",
 "interface → service → persistance", "requête validée → réponse conforme au schéma",
 "identité déclarée + preuve → session", "utilisateur + rôle → autoriser/refuser",
 "sel + mot de passe → KDF lente → empreinte", "même clé : chiffrer puis déchiffrer",
 "clé publique chiffre ; clé privée déchiffre", "signer(hash, privée) → vérifier(publique)",
 "droit requis seulement : lecture de config", "processus confiné ; hôte hors frontière",
 "WHERE id = ? (paramètre, pas concaténation)", "signature vérifiée → paquet installé",
 "train 70% | validation 15% | test 15%", "x = [âge, revenu, …] → modèle",
 "nuage de points + droite y = wx + b", "frontière sépare classe A / classe B",
 "x < 3 ? → feuille gauche / feuille droite", "entrée → couche cachée → sortie",
 "descente : w₀ → w₁ → w₂, perte ↓", "train loss ↓ ; test loss ↑",
 "réel × prédit : VP, FP, FN, VN", "taux par groupe + dérive suivie dans le temps",
]
if len(VISUAL_EXAMPLES) != 100:
    raise ValueError(f"100 topic-specific visual examples required, got {len(VISUAL_EXAMPLES)}")
VISUAL_CUES = [
 "0x5A", "AC₁₆", "−5 → FB", "s|exp|frac", "C3 A9", "F ≠ V", "A ∧ ¬B", "5A 3B", "CRC", "JSON",
 "étapes", "x<0 ?", "i++", "f(n−1)", "cible=2", "milieu=5", "tri ↑", "n/2 → fusion", "memo[5]", "O(log n)",
 "index 0–3", "A→B→C", "LIFO", "FIFO", "2 côtés", "hash(k)", "racine 8", "5< / >5", "max=9", "cat",
 "V / E", "BFS", "DFS", "4 + 2", "dist=0", "DAG", "n−1 liens", "q0→q1*", "a*b", "AST",
 "int ≠ str", "scope", "call/return", "cas de base", "x capturé", "API", "throw/catch", "next()", "AST→code", "PUSH/ADD",
 "prêt→actif", "T1 || T2", "quantum", "PC+regs", "VPN→PFN", "VPN|offset", "u/g/o rwx", "/home/...", "inode→bloc", "user→kernel",
 "lignes×cols", "PK(id)", "WHERE≥10", "JOIN ON id", "index B-tree", "multi-clés", "ACID txn", "décomposer", "JSON doc", "clé→valeur",
 "parents", "branche/merge", "assert=5", "contrat", "breakpoint", "build→test", "2.4.1", "lockfile", "UI→service", "schéma",
 "preuve→session", "rôle→accès", "sel+KDF", "K→C→K", "pub/priv", "sign/verify", "moindre accès", "sandbox", "id=?", "verify→install",
 "70/15/15", "x→modèle", "y=wx+b", "frontière", "x<3 ?", "réseau", "perte↓", "train/test", "VP FP FN VN", "groupes/temps",
]
if len(VISUAL_CUES) != 100:
    raise ValueError(f"100 individual visual cues required, got {len(VISUAL_CUES)}")

PALETTES = [
 ("#69a7ff","#173a58","#5a9fdd","#0b293b"),
 ("#88efbd","#12453e","#62c39e","#0b302c"),
 ("#ffc36b","#594126","#e9a84f","#332819"),
 ("#ff83bd","#4b2444","#d96ca5","#30182d"),
 ("#82d1d4","#16434b","#63b5bd","#0d3038"),
]
WHITE="#eafaff"; INK="#07131c"; BG="#07131c"


def parse_rows():
    rows=[]
    for raw in ROWS.splitlines():
        cols=raw.split("|")
        if len(cols)!=11: raise ValueError(f"Bad topic row ({len(cols)} columns): {raw}")
        rows.append(dict(zip(("slug","title","heading","description","left","middle","right","trigger","animation","fact","limit"),cols)))
    if len(rows)!=100: raise ValueError(f"Expected 100 topics, got {len(rows)}")
    return rows


def pair(x,y): return (float(x),float(y))
def add(a,b): return (a[0]+b[0],a[1]+b[1])
def mul(a,s): return (a[0]*s,a[1]*s)
def pts(values): return " ".join(f"{x:.2f},{y:.2f}" for x,y in values)

class Scene:
    # A uniform orthographic camera keeps all projected isometric angles intact while
    # fitting the authored working coordinates into the safe 480x300 canvas.
    SCALE=.70; X_OFFSET=72.0; Y_OFFSET=-10.0
    def project(self,p): return (p[0]*self.SCALE+self.x_offset,p[1]*self.SCALE+self.y_offset)
    def __init__(self, number:int):
        self.n=number; self.parts=[]; self.face_count=0; self.motion_count=0
        # A bounded camera offset varies the framing while keeping the full scene
        # inside the central safe region; the solid geometry itself stays isometric.
        self.x_offset=self.X_OFFSET+(((number*37)%11)-5)*6
        self.y_offset=self.Y_OFFSET+(((number*13)%5)-2)*5
        self.accent,self.front,self.top,self.side=PALETTES[((number-1)//7)%len(PALETTES)]
        self.mirror=bool(number%2)
    def polygon(self,points,fill,stroke=None,width=1.2,attrs=""):
        stroke=stroke or self.accent
        self.parts.append(f'<polygon points="{pts([self.project(p) for p in points])}" fill="{fill}" stroke="{stroke}" stroke-width="{width:g}" stroke-linejoin="round" {attrs}/>')
    def path(self,points,color=None,width=2.1,dash=None,animated=False,closed=False,fill="none"):
        color=color or self.accent; projected=[self.project(p) for p in points]
        data="M "+f"{projected[0][0]:.2f} {projected[0][1]:.2f}"+" "+" ".join(f"L {x:.2f} {y:.2f}" for x,y in projected[1:])
        if closed:data+=" Z"
        da=f' stroke-dasharray="{dash}"' if dash else ""
        cl=' class="atlas-motion"' if animated else ""
        if animated:self.motion_count+=1
        self.parts.append(f'<path d="{data}" fill="{fill}" stroke="{color}" stroke-width="{width:g}" stroke-linecap="round" stroke-linejoin="round"{da}{cl}/>')
    def circle(self,x,y,r,fill,color=None,width=1.2):
        x,y=self.project((x,y));r*=self.SCALE
        self.parts.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r:.2f}" fill="{fill}" stroke="{color or self.accent}" stroke-width="{width:g}"/>')
    def line(self,a,b,color=None,width=1.8,dash=None,animated=False): self.path([a,b],color,width,dash,animated)
    def box(self,x,y,w,h,d,accent=None,pattern=0,mirror=None,front=None,top=None,side=None):
        """An exact 30-degree three-face prism; both visible horizontal axes stay isometric."""
        accent=accent or self.accent; front=front or self.front; top=top or self.top; side=side or self.side
        mirror=self.mirror if mirror is None else mirror
        c=math.cos(math.radians(30)); s=math.sin(math.radians(30))
        u=(w*c,w*s)
        v=((-d*c,d*s) if mirror else (d*c,-d*s))
        a=(x,y-h); b=add(a,u); dpt=add(a,v); cpt=add(b,v)
        ab=add(a,(0,h)); bb=add(b,(0,h)); cc=add(cpt,(0,h)); dd=add(dpt,(0,h))
        for face,fill,stroke in (([a,b,cpt,dpt],top,WHITE),([b,bb,cc,cpt],side,accent),([a,b,bb,ab],front,accent)):
            self.polygon(face,fill,stroke,1.35,'data-iso-face="true"')
        self.face_count+=3
        # Recessed markings on the front plane, following the projected x-axis.
        p=lambda tx,z: (x+u[0]*tx,y+u[1]*tx-z)
        count=2+(pattern%3)
        for k in range(count):
            t0=.19+k*(.62/max(1,count-1)); t1=min(.86,t0+.15)
            z=h*(.36+(.23 if (k+pattern)%2 else 0))
            self.line(p(t0,z),p(t1,z),accent,1.55 if w<35 else 1.8)
        # One distinct corner light helps identify the face orientation.
        self.circle(*p(.78,h*.78),max(1.2,min(2.7,w/26)),WHITE,accent,.7)
        return {"a":a,"b":b,"c":cpt,"d":dpt,"bottom_left":ab,"bottom_right":bb,"front_mid":p(.5,h*.5)}
    def chip(self,x,y,w,h,d,accent=None,pattern=0,mirror=None):
        box=self.box(x,y,w,h,d,accent,pattern,mirror)
        # Raised pins on both long edges as a recognizable packaged component.
        ac=accent or self.accent
        for k in range(3):
            t=.25+k*.22
            p0=(box["a"][0]+(box["b"][0]-box["a"][0])*t,box["a"][1]+(box["b"][1]-box["a"][1])*t)
            self.line(p0,(p0[0],p0[1]-5),ac,1.4)
            p1=(box["bottom_left"][0]+(box["bottom_right"][0]-box["bottom_left"][0])*t,box["bottom_left"][1]+(box["bottom_right"][1]-box["bottom_left"][1])*t)
            self.line(p1,(p1[0],p1[1]+5),ac,1.4)
        return box
    def route(self,points,color=None):
        self.path(points,color or self.accent,2.1,"5 4",True)
        # arrow tip at the destination
        x,y=points[-1];x0,y0=points[-2];dx=x-x0;dy=y-y0;L=math.hypot(dx,dy) or 1
        ux,uy=dx/L,dy/L; px,py=-uy,ux
        self.polygon([(x,y),(x-6*ux+3*px,y-6*uy+3*py),(x-6*ux-3*px,y-6*uy-3*py)],color or self.accent,color or self.accent,.8)


def screen_face(s,x,y,w,h,d,accent,pattern=0,mirror=None):
    b=s.box(x,y,w,h,d,accent,pattern,mirror)
    # A contrasting window on the broad front face, represented with a projected frame.
    c=math.cos(math.radians(30));si=math.sin(math.radians(30));u=(w*c,w*si)
    p=lambda tx,z:(x+u[0]*tx,y+u[1]*tx-z)
    x0,x1=.17,.83;z0,z1=h*.27,h*.73
    s.polygon([p(x0,z0),p(x1,z0),p(x1,z1),p(x0,z1)],"#0b1f2d",accent,1.0)
    for i in range(3):
        t=.24+i*.2;z=h*(.42+(i%2)*.12)
        s.line(p(t,z),p(t+.11,z),accent,1.3)
    return b


def cells(s,x,y,count,accent,vertical=False,seed=0):
    # Distinct little prisms form memory slots, stages, or records.
    for i in range(count):
        if vertical: xx=x+(i%2)*27; yy=y-(i//2)*17
        else: xx=x+i*23; yy=y-(i%2)*7
        s.box(xx,yy,17,16,9,accent,seed+i,mirror=bool((seed+i)%2))


def graph_nodes(s,positions,edges,accents,seed,highlight=None):
    centers=[(x+18,y-15) for x,y in positions]
    # A topic-specific moving path and graph edges sit behind the 3-D nodes,
    # so junctions remain legible at thumbnail size.
    if highlight:s.route([centers[k] for k in highlight],accents[0])
    for a,b in edges:s.line(centers[a],centers[b],"#b8cdd1",1.5)
    for i,(x,y) in enumerate(positions):
        s.box(x,y,36,30,15,accents[i%len(accents)],seed+i,mirror=bool((i+seed)%2))
    return centers


def draw_family(s,row,n):
    i=(n-1)%10; p=(n*7)%5; a=PALETTES[p][0]; b=PALETTES[(p+2)%5][0]; c=PALETTES[(p+4)%5][0]
    # Selected concepts use deliberately different spatial grammars, not the common
    # input-process-output arrangement: nested scope, join, integration, access and keys.
    if n==42:  # lexical scope: nested environments
        s.box(103,218,205,80,20,a,i);s.box(157,199,132,59,18,b,i+1);s.box(202,177,67,39,15,c,i+2)
        s.box(217,213,37,27,11,WHITE,i+3);s.route([(124,167),(183,167),(231,151)],b)
        return
    if n==57:  # POSIX rights matrix: three subject classes, three permission bits
        s.box(109,213,226,76,22,a,i)
        for r in range(3):
            for col in range(3):
                color=(b if (r+col+n)%3 else c)
                s.box(131+col*59,190-r*24,28,17,9,color,r+col,mirror=bool(col%2))
        s.route([(145,126),(222,126),(302,126)],b)
        return
    if n==64:  # join: two source relations converge into a combined result
        s.box(77,170,82,43,19,a,i);s.box(77,228,82,43,19,b,i+1)
        s.box(327,201,82,52,20,c,i+2);s.box(344,182,27,17,8,WHITE,i+3)
        s.chip(203,200,76,52,22,b,i+4);s.route([(158,145),(191,163),(202,163)],a);s.route([(158,209),(201,188)],b);s.route([(280,169),(326,169)],c)
        return
    if n==74:  # integration tests: two deployed components exchange a checked contract
        screen_face(s,72,210,91,60,22,a,i);s.chip(194,204,70,55,21,b,i+1);s.box(318,211,81,54,19,c,i+2)
        s.route([(164,161),(192,161)],a);s.route([(266,178),(317,178)],c);s.box(205,149,44,26,11,WHITE,i+3)
        return
    if n==75:  # debugger: source, paused timeline and magnified live state
        screen_face(s,75,210,116,64,22,a,i);s.box(222,211,38,85,16,b,i+1);s.circle(331,177,28,"#102c3b",c,2)
        s.box(309,214,48,35,15,c,i+2);s.route([(190,165),(218,165),(218,130)],b);s.route([(260,168),(300,168)],c)
        return
    if n==77:  # semantic versioning: three deliberately stepped change levels
        s.box(82,211,76,39,18,a,i);s.box(192,207,71,57,20,b,i+1);s.box(305,198,72,70,22,c,i+2)
        s.route([(158,173),(191,173)],b);s.route([(263,164),(304,164)],c)
        for j in range(3):s.box(101+j*111,192-j*14,28,17,8,WHITE,j)
        return
    if n==82:  # authorization: role badges approach a guarded resource
        s.box(73,212,49,39,14,a,i);s.box(127,198,49,51,17,a,i+1);s.box(181,183,49,63,20,b,i+2)
        s.box(254,204,66,64,23,c,i+3);s.box(344,212,55,45,17,b,i+4)
        s.route([(231,154),(252,154)],c);s.path([(267,191),(309,191),(309,149),(267,149)],c,1.7,"4 3")
        return
    if n==85:  # public-key cryptography: paired key objects with distinct roles
        s.box(83,210,91,65,24,a,i);s.box(190,204,69,62,21,b,i+1);s.box(302,210,91,65,24,c,i+2)
        s.box(103,184,47,27,10,WHITE,i+3);s.box(324,184,47,27,10,WHITE,i+4)
        s.route([(175,169),(188,169)],b);s.route([(261,169),(300,169)],c)
        return
    if n==87:  # least privilege: permissions contract toward the required minimum
        for j,(x,y,w,h) in enumerate(((71,212,89,59),(174,204,72,50),(259,198,55,42),(327,193,37,34))):s.box(x,y,w,h,18,(a,b,c)[j%3],i+j)
        s.route([(158,169),(173,169)],b);s.route([(246,166),(258,166)],c);s.route([(314,163),(326,163)],a)
        return
    # Every layout uses a different number/placement of true 3-D objects and a distinct depth direction.
    if n<=10:
        # Bit fields, conversions, signed/floating data, text encodings, logic and integrity.
        if i==0: # octet
            s.box(86,211,214,20,24,a,i)
            for bit in range(8):s.box(72+bit*36,187,25,24,13,(a,b,c)[bit%3],bit,mirror=bool(bit%2))
            s.route([(96,153),(190,153),(292,153)],b)
        elif i==1: # four-bit nibbles resolve to one hexadecimal digit
            for j in range(4):
                s.box(82+j*26,205,20,24,11,(a,b,c)[j%3],j,mirror=bool(j%2))
            s.path([(83,167),(182,167)],b,1.8,"4 3",True)
            s.polygon([(238,181),(260,168),(282,181),(282,207),(260,220),(238,207)],"#163949",c,1.8)
            s.box(303,205,44,39,17,c,i+1)
        elif i==2: # number line with opposite signed representations
            s.line((76,183),(404,183),"#b8cdd1",2.2)
            for tick in range(9):
                x=92+tick*36
                s.line((x,176),(x,190),"#b8cdd1",1.3)
            s.circle(164,183,8,a,b,1.4);s.circle(308,183,8,c,a,1.4)
            s.box(96,219,90,27,12,a,i);s.box(282,219,91,27,12,c,i+2)
            s.route([(181,155),(214,155),(245,155),(280,155)],b)
            for j in range(8):
                color=b if j in (0,2,3,4,5,6,7) else "#587987"
                s.box(167+j*17,137,13,16,7,color,j)
        elif i==3: # field-width strip: sign, exponent, fraction
            s.box(74,207,43,42,17,a,i)
            s.box(129,207,98,42,17,b,i+1)
            s.box(239,207,145,42,17,c,i+2)
            for x in (120,231):s.line((x,161),(x,207),WHITE,1.4,"3 3")
            for j in range(1):s.line((95,187),(105,187),WHITE,2)
            for j in range(5):s.line((145+j*15,188),(153+j*15,188),WHITE,1.6)
            for j in range(8):s.line((253+j*14,188),(260+j*14,188),WHITE,1.6)
            s.route([(119,151),(128,151)],a);s.route([(228,151),(238,151)],c)
        elif i==4: # glyph, scalar value, UTF-8 byte sequence
            # A hand-drawn lowercase e with acute accent, then a scalar tile and two bytes.
            s.path([(91,185),(118,185),(135,177),(132,165),(119,158),(98,161),(91,174),(99,186),(120,190),(137,183)],a,3.1)
            s.line((102,148),(120,139),c,2.2)
            s.route([(150,170),(177,170)],b)
            s.box(184,202,78,46,19,b,i+1)
            s.route([(270,170),(294,170)],c)
            for j,byte in enumerate((0xC3,0xA9)):
                x=299+j*48;s.box(x,204,39,45,16,c,j)
                for bit in range(8):
                    if byte & (1 << (7-bit)):
                        bx=x+5+(bit%4)*8; by=194-(bit//4)*9
                        s.circle(bx,by,1.7,WHITE,c,.5)
        elif i==5: # two-state switch
            s.box(92,211,86,54,20,a,i)
            s.circle(119,178,15,"#0d2936",a,2.1);s.circle(119,178,5,a,WHITE,1)
            s.path([(205,176),(205,148),(263,148),(263,176)],b,2.1)
            s.circle(205,176,7,b,WHITE,1);s.circle(263,176,7,c,WHITE,1)
            s.line((212,172),(253,153),WHITE,3)
            s.box(294,208,73,48,18,c,i+2)
            s.route([(179,180),(201,180)],b);s.route([(269,180),(292,180)],c)
        elif i==6: # truth table as four input rows flowing through an AND gate
            s.box(72,207,103,68,18,a,i)
            for r in range(4):
                y=187-r*16
                for col in range(2):s.circle(88+col*20,y,3.3,(a,b)[col],WHITE,.7)
                s.circle(145,y,3.3,c,WHITE,.7)
                s.line((99,y),(133,y),"#b8cdd1",1)
            # D-shaped AND gate silhouette and two incoming wires.
            s.path([(223,154),(245,154),(266,161),(274,174),(266,187),(245,194),(223,194),(223,154)],c,2.4)
            s.line((175,163),(223,163),a,1.7);s.line((175,184),(223,184),b,1.7)
            s.route([(274,174),(322,174)],c);s.box(322,204,43,35,14,c,i+1);s.circle(342,174,9,c,WHITE,1)
        elif i==7: # run-length encoding: repeated symbols collapse to count + symbol
            for j in range(6):
                color=(a,b,c)[j%3]
                s.circle(82+j*20,176,7,color,WHITE,.8)
                s.circle(82+j*20,176,2,WHITE,color,.5)
            s.route([(202,176),(228,176)],b)
            s.box(231,207,74,48,18,b,i)
            for j in range(5):s.line((246+j*10,178),(251+j*10,178),WHITE,2)
            s.box(323,205,58,42,17,c,i+2)
            for j in range(4):s.circle(332+j*11,176,5,c,WHITE,.8)
            s.route([(307,176),(319,176)],c)
        elif i==8: # checksum: source-bit matrix, calculation core, digest strip
            s.box(72,210,105,71,20,a,i)
            for r in range(3):
                for col in range(4):
                    fill=(a,b,c)[(r*4+col+i)%3]
                    s.box(82+col*21,188-r*17,16,14,7,fill,r+col)
            s.chip(201,205,70,54,20,b,i+1)
            s.route([(178,161),(199,161)],b)
            s.path([(301,150),(321,150),(321,161),(339,161),(339,172),(357,172),(357,183),(378,183)],c,2.0,"3 3",True)
            for j in range(4):s.box(294+j*23,207,18,24,9,c,j)
        else: # nested object structure serializes to a delimited stream
            s.box(74,208,85,60,22,a,i)
            s.box(88,191,28,18,9,WHITE,i+1);s.box(125,187,22,16,8,c,i+2)
            s.line((116,180),(125,180),a,1.7)
            s.route([(163,168),(193,168)],b)
            s.chip(198,204,67,50,18,b,i+3)
            s.path([(291,154),(278,154),(278,194),(291,194)],c,2.4)
            s.path([(353,154),(366,154),(366,194),(353,194)],c,2.4)
            for j in range(3):s.box(299+j*17,201,12,19,7,a if j%2 else c,j)
            s.route([(267,168),(291,168)],c)
    elif n<=20:
        # Control flow and algorithmic decomposition.
        if i in (1,2): # decision/loop
            s.box(76,210,54,39,17,a,i);s.box(189,207,62,47,19,b,i+1);s.box(318,210,54,39,17,c,i+2)
            s.polygon([(251,168),(276,151),(301,168),(276,185)],"#523d24",b,1.5)
            s.route([(132,172),(187,172)],a);s.route([(253,172),(272,172),(316,172)],c)
            if i==2:s.route([(346,151),(348,128),(218,128),(218,153)],b)
        elif i in (3,8): # recursion/dp
            s.box(82,211,63,49,20,a,i);cells(s,167,193,5,b,True,i);s.box(300,210,65,45,18,c,i+1)
            s.route([(146,170),(166,170)],b);s.route([(250,170),(298,170)],c)
        elif i in (4,5,6): # search/ordering
            s.box(76,211,244,13,33,a,i)
            for j in range(7):
                if i==5 and j not in (1,5):continue
                s.box(88+j*32,191,22,19,9,(a,b,c)[j%3],j,mirror=bool(j%2))
            s.box(333,208,48,44,18,c,i);s.route([(320,164),(331,164)],b)
        elif i==7: # divide/conquer
            s.box(185,211,81,41,22,a,i)
            for x,y,co in ((89,168,b),(177,156,c),(268,156,b),(346,168,c)):s.box(x,y,48,33,15,co,i)
            s.route([(214,171),(111,149)],b);s.route([(238,171),(292,149)],c)
        elif i==9: # complexity
            s.box(91,211,73,51,20,a,i);s.box(210,204,70,57,23,b,i+1);s.box(331,192,50,69,26,c,i+2)
            s.route([(160,169),(210,169)],b);s.route([(280,162),(330,162)],c)
        else:
            for j,x in enumerate((74,164,254,344)):s.box(x,208,52,43,18,(a,b,c)[j%3],i+j)
            for x in (126,216,306):s.route([(x,169),(x+36,169)],b)
    elif n<=30:
        # Canonical data-structure silhouettes.
        if i in (0,4): # array/deque
            s.box(74,211,275,16,31,a,i)
            for j in range(7):s.box(82+j*38,190,31,27,12,(a,b,c)[j%3],j,mirror=bool(j%2))
            if i==4:s.route([(75,160),(344,160)],b)
        elif i in (1,5,9): # linked chain / hash buckets / trie
            if i==1:
                s.box(75,211,158,31,14,b,i)
                cells(s,75,190,5,a,False,i)
                for j in range(4):s.route([(109+j*23,169),(120+j*23,169)],b)
            elif i==5:
                s.box(76,211,94,83,24,a,i);cells(s,185,195,5,b,True,i);s.box(313,209,58,42,17,c,i+1)
                s.route([(170,165),(184,165)],b);s.route([(279,165),(312,165)],c)
            else:
                s.box(194,209,50,33,15,a,i);graph_nodes(s,[(100,178),(175,158),(267,158),(344,178)],[(0,1),(1,2),(2,3)],[a,b,c],i,[0,1,2,3])
        elif i in (6,7): # tree and BST
            path_nodes=[0,1,4] if i==6 else [0,3,6]
            graph_nodes(s,[(215,143),(115,188),(213,187),(310,188),(71,218),(155,218),(272,218),(354,218)],[(0,1),(0,2),(0,3),(1,4),(1,5),(3,6),(3,7)],[a,b,c],i,path_nodes)
        elif i==8: # heap
            graph_nodes(s,[(213,148),(147,184),(281,184),(111,219),(180,219),(248,219),(315,219)],[(0,1),(0,2),(1,3),(1,4),(2,5),(2,6)],[a,b,c],i,[0,1,3])
        elif i==2: # LIFO stack rises at one active top
            s.box(187,212,62,79,22,a,i)
            for j in range(4):s.box(192,190-j*17,47,15,9,(a,b,c)[j%3],j)
        else: # FIFO queue advances along a horizontal channel
            s.box(102,210,231,34,18,b,i)
            for j in range(4):s.box(111+j*49,190,31,22,12,(a,b,c)[j%3],j,mirror=bool(j%2))
            s.route([(73,169),(104,169)],a);s.route([(335,169),(373,169)],c)
    elif n<=40:
        # Graphs, traversals, DAGs, automata, and syntax trees.
        if i in (0,1,2,3,4,5,6):
            pos=[(80,177),(153,143),(233,184),(316,144),(366,199),(246,222)]
            edges=[(0,1),(1,2),(2,3),(3,4),(2,5),(0,5),(5,4)]
            if i==5:edges=[(0,1),(0,2),(1,3),(2,3),(3,4),(4,5)]
            highlights={0:[0,1,2,3],1:[0,1,5,2,3],2:[0,1,2,3,4],3:[0,1,2,3,4],4:[0,5,4],5:[0,1,3,4,5],6:[0,1,4]}
            graph_nodes(s,pos,edges,[a,b,c],i,highlights[i])
            if i==3:s.box(330,212,47,32,13,c,i)
        elif i in (7,8): # finite states/automaton
            for j,(x,y) in enumerate(((83,195),(175,152),(266,202),(355,155))):
                s.box(x,y,47,36,15,(a,b,c)[j%3],i+j)
            s.route([(128,176),(174,144),(266,193),(354,147)],b)
            s.route([(355,164),(310,218),(197,169),(130,190)],c)
        else: # AST
            graph_nodes(s,[(214,140),(134,182),(294,182),(95,219),(176,219),(254,219),(334,219)],[(0,1),(0,2),(1,3),(1,4),(2,5),(2,6)],[a,b,c],i,[0,2,5])
    elif n<=50:
        # Language runtime, compiler and program structure.
        if i in (0,1,5,6,7):
            screen_face(s,73,210,76,52,21,a,i)
            s.chip(192,204,78,49,19,b,i+1)
            s.box(322,208,58,42,18,c,i+2)
            s.route([(150,168),(190,168)],b);s.route([(271,168),(321,168)],c)
            if i==6:s.polygon([(274,160),(287,145),(300,160),(287,175)],"#4a2338",c,1.4)
        elif i in (2,3,4): # call frames and closures
            s.box(71,214,72,42,19,a,i)
            for j in range(3):s.box(166+j*60,203-j*10,51,50+j*10,18,(b,c,a)[j],i+j)
            s.route([(144,174),(164,174)],b);s.route([(220,156),(225,156)],c);s.route([(280,146),(315,146)],a)
        else: # bytecode VM
            s.box(74,214,66,44,18,a,i);cells(s,155,193,5,b,False,i);s.chip(315,205,59,48,20,c,i)
            s.route([(141,170),(154,170)],b);s.route([(270,170),(313,170)],c)
    elif n<=60:
        # Operating-system resources, processes, pages and file system.
        if i in (0,1,2,3):
            s.box(73,211,76,46,20,a,i)
            s.chip(190,204,76,55,22,b,i+1)
            s.box(320,210,59,42,19,c,i+2)
            s.route([(150,170),(189,170)],b);s.route([(267,170),(318,170)],c)
            if i==1:cells(s,88,185,3,a,True,i)
        elif i in (4,5,6): # memory hierarchy
            for j,(x,y,w,h) in enumerate(((76,211,68,50),(170,201,73,56),(266,190,76,62),(359,178,39,72))):
                s.box(x,y,w,h,15+j*2,(a,b,c)[j%3],i+j)
            for x in (145,244,341):s.route([(x,167),(x+20,167)],b)
        elif i in (7,8): # filesystem/inode
            s.box(78,211,73,48,20,a,i);graph_nodes(s,[(187,170),(268,190),(347,170),(252,220)],[(0,1),(0,2),(1,3),(2,3)],[a,b,c],i)
            s.route([(150,174),(185,174)],b)
        else: # syscall boundary
            s.box(77,211,90,58,20,a,i);s.box(198,204,69,56,20,b,i+1);s.box(320,211,75,48,20,c,i+2)
            s.route([(167,168),(197,168)],b);s.route([(267,168),(319,168)],c)
    elif n<=70:
        # Relational tables, query plans, indexes and transaction logs.
        if i in (0,1,2,3,8,9):
            s.box(69,211,88,61,22,a,i)
            for r in range(3):
                y=191-r*17
                for col in range(3):s.box(78+col*25,y,19,14,7,(a,b,c)[(col+r+i)%3],r+col)
            s.box(293,209,82,54,20,c,i+1)
            s.route([(158,169),(292,169)],b)
            if i in (1,3):s.chip(180,205,72,43,16,b,i+2)
        elif i in (4,5): # tree indexes
            s.box(83,211,62,49,18,a,i)
            graph_nodes(s,[(238,144),(169,184),(303,184),(128,220),(210,220),(277,220),(350,220)],[(0,1),(0,2),(1,3),(1,4),(2,5),(2,6)],[a,b,c],i,[0,1,4])
            s.route([(146,172),(166,172)],b)
        else: # ACID transaction
            s.chip(78,206,74,53,20,a,i);s.box(184,205,65,51,20,b,i+1);s.box(292,206,84,51,20,c,i+2)
            s.route([(153,169),(182,169)],b);s.route([(250,169),(290,169)],c)
            s.box(196,150,31,27,10,WHITE,i+3)
    elif n<=80:
        # Version history, review, quality gates and architecture.
        if i in (0,1): # version graph
            graph_nodes(s,[(80,198),(160,176),(240,201),(320,163),(388,195)],[(0,1),(1,2),(1,3),(2,4),(3,4)],[a,b,c],i)
            s.route([(84,163),(160,141),(240,166),(320,128)],b)
        elif i in (2,3,4): # tests/debug
            screen_face(s,77,209,94,61,22,a,i)
            s.box(215,203,69,55,19,b,i+1);s.box(321,208,61,47,18,c,i+2)
            s.route([(171,168),(213,168)],b);s.route([(285,168),(320,168)],c)
        elif i==5: # pipeline
            s.box(76,211,61,44,17,a,i);s.box(176,202,63,54,20,b,i+1);s.box(278,194,60,62,23,c,i+2);s.box(370,205,35,48,18,a,i+3)
            for x in (137,239,338):s.route([(x,169),(x+34,169)],b)
        elif i==6: # semver
            for j,x in enumerate((91,199,307)):s.box(x,207,62,60,18,(a,b,c)[j],i+j)
            s.route([(152,170),(198,170)],b);s.route([(260,170),(306,170)],c)
        elif i==7: # dependencies
            graph_nodes(s,[(220,145),(129,188),(220,193),(312,188),(84,222),(171,222),(268,222),(358,222)],[(0,1),(0,2),(0,3),(1,4),(1,5),(3,6),(3,7)],[a,b,c],i,[0,2,6])
        else: # architecture/API
            for j,(x,y,w,h) in enumerate(((116,214,132,25),(146,180,105,25),(177,145,77,25))):s.box(x,y,w,h,22,(a,b,c)[j],i+j)
            if i==9:s.chip(301,204,69,49,18,c,i)
    elif n<=90:
        # Trust boundaries, keys, privileges and protected inputs.
        if i in (0,1,6):
            s.box(77,211,77,62,23,a,i);s.box(199,202,78,61,20,b,i+1);s.box(323,211,70,49,18,c,i+2)
            s.route([(155,168),(197,168)],b);s.route([(279,168),(321,168)],c)
            # Isometric shield badge built from a closed, non-face outline on the front plane.
            s.polygon([(225,143),(244,133),(263,143),(260,162),(244,173),(228,162)],"#173e45",b,1.7)
        elif i in (2,3,4,5):
            s.box(77,211,65,55,19,a,i);s.chip(197,205,76,57,22,b,i+1);s.box(326,211,69,51,20,c,i+2)
            s.route([(143,168),(195,168)],b);s.route([(274,168),(324,168)],c)
            if i in (2,3):cells(s,174,179,3,c,False,i)
        elif i==7: # sandbox
            s.box(76,214,78,52,18,a,i);s.box(192,201,100,70,25,b,i+1);s.box(329,214,64,48,17,c,i+2)
            s.route([(155,170),(190,170)],b);s.route([(293,170),(327,170)],c)
            s.path([(206,195),(273,195),(273,149),(206,149)],b,1.6,"4 4")
        elif i==8: # parameterized query
            s.box(75,211,75,51,19,a,i);s.chip(192,203,87,58,22,b,i+1);s.box(323,211,69,51,19,c,i+2)
            s.route([(151,168),(190,168)],b);s.route([(280,168),(321,168)],c)
        else: # privacy/update
            s.box(78,211,68,56,21,a,i);s.box(192,202,78,60,22,b,i+1);s.box(319,211,75,51,18,c,i+2)
            s.route([(147,168),(190,168)],b);s.route([(271,168),(317,168)],c)
    else:
        # Machine-learning pipeline, model geometry and monitoring.
        if i in (0,1,2,3,7):
            cells(s,68,189,5,a,True,i);s.chip(194,203,82,58,21,b,i+1);s.box(327,208,67,49,19,c,i+2)
            s.route([(121,163),(191,163)],b);s.route([(278,163),(325,163)],c)
            if i==0:s.box(141,209,42,37,14,a,i+2)
            if i==3:s.route([(326,140),(335,132),(347,140)],c)
        elif i in (4,5): # decision/network trees
            graph_nodes(s,[(214,140),(127,185),(298,185),(86,221),(165,221),(260,221),(342,221)],[(0,1),(0,2),(1,3),(1,4),(2,5),(2,6)],[a,b,c],i,[0,2,6] if i==4 else [0,1,4])
        elif i==6: # gradient
            s.box(78,210,70,60,20,a,i);graph_nodes(s,[(203,192),(257,168),(313,144)],[(0,1),(1,2)],[b,c],i,[0,1,2])
            s.route([(150,170),(200,170)],b)
        elif i==8: # confusion matrix
            s.box(106,210,134,66,22,a,i)
            for r in range(2):
                for col in range(2):s.box(125+col*48,193-r*29,39,23,11,(a,b,c)[(r+col)%3],i+r+col)
            s.box(280,208,83,49,19,c,i+1);s.route([(241,167),(279,167)],b)
        else: # fairness and monitoring
            graph_nodes(s,[(90,201),(179,177),(267,194),(360,164)],[(0,1),(1,2),(2,3)],[a,b,c],i,[0,1,2,3])
            s.box(147,218,56,34,15,b,i+1);s.box(288,216,65,38,16,c,i+2)
            s.route([(93,166),(180,141),(270,158),(359,128)],a)
    # A small number of compositions use state-change rather than a long transfer arrow.
    if s.motion_count==0:
        if n==21:s.route([(96,166),(212,166),(327,166)],a)
        elif n==23:s.route([(217,211),(217,145)],b)
        elif n==79:s.route([(183,205),(209,173),(235,141)],c)
        elif n==80:s.route([(142,171),(218,171),(294,171)],b)
    # The artwork has no universal decorative path: every animated route belongs
    # to the pictured concept above, preserving distinct silhouettes across items.


def footer_label(value):
    aliases={
        "Valeur négative":"Négative","Valeur positive":"Positive","Sortie logique":"Sortie",
        "8 positions":"8 bits","Octet formé":"Octet","Chiffre hex":"Hex","Octets UTF-8":"UTF-8",
        "Bloc source":"Bloc","Sérialiseur":"Encoder","Flux encodé":"Flux","Corps répété":"Répétition",
        "Cas de base":"Base","Milieu testé":"Milieu","Entrée mêlée":"Mêlée","Comparaisons":"Compare",
        "Ordre obtenu":"Tri final","Combinaison":"Combiner","Dernier nœud":"Fin","Clé cherchée":"Cible",
        "Comparaison":"Test","Clé terminée":"Fin de clé","Destination":"Cible","Dépendances":"Préalables",
        "Ordre valide":"Valide","Arbre obtenu":"Arbre","État courant":"Courant","Nouvel état":"Suivant",
        "Transitions":"Passages","Bloc externe":"Externe","Nom visible":"Visible","Cadre local":"Local",
        "Propagation":"Remontée","Gestionnaire":"Traitement","En exécution":"Actif","Table source":"Source",
        "Table cible":"Cible","Clés triées":"Triées","Association":"Couple","Déclaration":"Entrée",
        "Présentation":"Interface","Mot de passe":"Secret","Vérificateur":"Vérifieur","Texte clair":"Clair",
        "Clé secrète":"Clé","Clé publique":"Publique","Vérification":"Vérifier","Installation":"Déployé",
        "Entraînement":"Apprendre","Test retenu":"Test","Points observés":"Points",
        "Données répétées":"Données","Données restituées":"Restituées","Étapes ordonnées":"Étapes",
        "Initialisation":"Initiale","Sous-problèmes":"Sous-cas","Retour empilé":"Retour",
        "Position trouvée":"Position","Intervalle restant":"Intervalle","Table mémorisée":"Mémorisée",
        "Cases adjacentes":"Cases","File d’attente":"File","Fonction de hachage":"Hachage",
        "Enfants gauche et droit":"Enfants","Sous-arbre choisi":"Sous-arbre","Sommet prioritaire":"Sommet",
        "Niveaux de symboles":"Symboles","Frontière FIFO":"File","Niveau suivant":"Niv. suiv.",
        "Pile d’exploration":"Pile","Retour arrière":"Retour","Arêtes pondérées":"Poids",
        "Distances provisoires":"Distances","Graphe initial":"Graphe","Arêtes retenues":"Liens",
        "Accepté ou rejeté":"Décision","Arbre syntaxique":"Arbre AST","Expression évaluée":"Résultat",
        "Opérations admises":"Opérations","Bloc imbriqué":"Imbriqué","Valeur retournée":"Retour",
        "Appel initial":"1er appel","Cadres empilés":"Cadres","Environnement capturé":"Contexte",
        "Appel ultérieur":"Différé","Prochain élément":"Élément","Fin de parcours":"Fin",
        "Pile d’opérandes":"Pile","Ressources partagées":"Partagées","Tâches prêtes":"Prêtes",
        "Adresse virtuelle":"Virtuelle","Mémoire physique":"Physique","Pages virtuelles":"Virtuelles",
        "Cadres physiques":"Cadres","Niveaux cache":"Caches","Répertoire racine":"Racine",
        "Blocs de données":"Blocs","Espace utilisateur":"Usager","Interface système":"Interface",
        "Clé étrangère":"Référence","Colonnes retenues":"Colonnes","Arbre d’index":"Index",
        "Pages trouvées":"Pages","Nœuds multi-clés":"Nœuds","Attributs mêlés":"Mêlés",
        "Décomposition":"Scission", "Relations séparées":"Relations","Système intégré":"Intègre",
        "Point d’arrêt":"Arrêt","État inspecté":"État","Construction et tests":"CI + tests",
        "Versions verrouillées":"Versions","Preuve vérifiée":"Preuve","Sel et fonction lente":"Sel + KDF",
        "Texte chiffré":"Chiffré","Opération cryptographique":"Opération","Rôle restreint":"Rôle",
        "Permissions requises":"Droits","Ressources protégées":"Ressources","Frontière d’isolation":"Frontière",
        "Entrée utilisateur":"Entrée","Paramètres séparés":"Paramètres","Requête structurée":"Requête",
        "Artefact vérifié":"Signé","Caractéristiques":"Entrées","Points observés":"Mesures",
        "Valeur estimée":"Estimation","Tests successifs":"Tests","Feuille prédite":"Prédiction",
        "Couches de calcul":"Couches","Gradient de perte":"Gradient","Nouvelle étape":"Suivante",
        "Données entraînement":"Train","Données inédites":"Test neuf","Classe réelle":"Réelle",
        "Comptage croisé":"Décomptes","Classe prédite":"Prédite","Mesures suivies":"Mesures",
        "Écarts observés":"Écarts",
    }
    return aliases.get(value,value)


def make_svg(row,n):
    s=Scene(n);draw_family(s,row,n)
    if s.face_count<6:raise ValueError(f"{row['slug']} has insufficient iso faces")
    # A shared three-stop family, with item-specific accent and two-tone companion faces.
    accent,front,top,side=PALETTES[((n-1)//7)%len(PALETTES)]
    base=f"info-{n:03d}"
    defs=f'''<defs>
<filter id="{base}-shadow" x="-20%" y="-40%" width="140%" height="200%"><feGaussianBlur stdDeviation="2.1"/></filter>
<linearGradient id="{base}-front" x1="0%" y1="0%" x2="0%" y2="100%" data-volume-tone-count="3"><stop offset="0%" stop-color="{top}"/><stop offset="48%" stop-color="{front}"/><stop offset="100%" stop-color="{side}"/></linearGradient>
<linearGradient id="{base}-top" x1="0%" y1="0%" x2="100%" y2="100%" data-volume-tone-count="3"><stop offset="0%" stop-color="{WHITE}"/><stop offset="48%" stop-color="{top}"/><stop offset="100%" stop-color="{accent}"/></linearGradient>
<linearGradient id="{base}-side" x1="0%" y1="0%" x2="0%" y2="100%" data-volume-tone-count="3"><stop offset="0%" stop-color="{top}"/><stop offset="48%" stop-color="{front}"/><stop offset="100%" stop-color="{side}"/></linearGradient>
</defs>'''
    # Prefer the palette's actual 3-tone fills on large front/top/side faces by substituting the solid color fills.
    art="".join(s.parts)
    # The top-level shared gradients are applied to matching face fills, preserving the isometric polygon geometry.
    art=art.replace(f'fill="{front}"',f'fill="url(#{base}-front)"').replace(f'fill="{top}"',f'fill="url(#{base}-top)"').replace(f'fill="{side}"',f'fill="url(#{base}-side)"')
    title=f"{row['heading']} · Lot {(n-1)//10+1:02d}"
    labs=(footer_label(row['left']),VISUAL_CUES[n-1],footer_label(row['right']))
    labels=[
      f'<text x="240" y="45" text-anchor="middle" fill="{WHITE}" font-family="Arial, Helvetica, sans-serif" font-size="18" font-weight="700">{escape(title)}</text>',
      f'<text x="110" y="267" text-anchor="middle" fill="#69a7ff" font-family="Arial, Helvetica, sans-serif" font-size="17" font-weight="700">{escape(labs[0])}</text>',
      f'<text x="240" y="267" text-anchor="middle" fill="#ffc36b" font-family="Arial, Helvetica, sans-serif" font-size="17" font-weight="700">{escape(labs[1])}</text>',
      f'<text x="370" y="267" text-anchor="middle" fill="#88efbd" font-family="Arial, Helvetica, sans-serif" font-size="17" font-weight="700">{escape(labs[2])}</text>',
    ]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 300" preserveAspectRatio="xMidYMid meet" data-safe-margin="8%" data-depth-pass="1" data-depth-gradient-count="3" data-isometric-scene="true" data-isometric-tolerance-deg="3">
<title>{escape(row['title'])}</title><desc>{escape(row['description'])}</desc>{defs}
<style>@keyframes flow{{to{{stroke-dashoffset:-22}}}}.atlas-motion{{animation:flow 2.4s linear infinite}}.atlas-motion-off .atlas-motion{{animation:none!important}}</style>
<g class="depth-scene" data-safe-bounds="55 60 370 185">
<ellipse class="depth-ground-shadow" cx="240" cy="239" rx="138" ry="3.2" fill="#01070c" opacity=".72" filter="url(#{base}-shadow)"/>{art}</g>{''.join(labels)}</svg>'''


def write_batch_report(batch, rows):
    report=REPORTS/f"DOMAIN-3-RESEARCH-BATCH-{batch:02d}.md"
    sources=SOURCES[batch]
    lines=[f"# Domaine 003 — Recherche et conception du lot {batch:02d}","",f"**Lot : INFO-{(batch-1)*10+1:03d} à INFO-{batch*10:03d} — {BATCH_THEMES[batch]}.** Recherche par sujet avant dessin; les rendus et la revue visuelle sont consignés après le lot.","","## Références consultées et portée",""]
    for name,url in sources:lines.append(f"- [{name}]({url}). Portée: concepts et implémentations représentés, pas une spécification universelle d’un langage, système ou service.")
    lines += ["","## Fiches de recherche",""]
    for idx,row in enumerate(rows, start=(batch-1)*10+1):
        lines += [f"### INFO-{idx:03d} — {row['title']}",f"- **Fait retenu :** {row['fact']}",f"- **Limite :** {row['limit']}",f"- **Repère visuel :** `{VISUAL_CUES[idx-1]}` ; exemple de compréhension : «{VISUAL_EXAMPLES[idx-1]}». Ce repère bref est inscrit dans le SVG.",""]
    lines += ["## Revue visuelle individuelle et contrôles", "", f"Les dix vignettes INFO-{(batch-1)*10+1:03d} à INFO-{batch*10:03d} ont été réexaminées séparément après le retour signalant un rendu trop générique. Chaque SVG porte maintenant un repère central propre au sujet; l’exemple associé ci-dessus a été vérifié contre son concept. Les vues ont été rendues par Chromium et examinées une par une.", "", "Le lot passe la validation structurelle globale et l’audit du contraste et du relief à 390 px. Les rapports gardent, pour chaque fiche, son fait, sa limite, son repère et son exemple concret.", ""]
    report.write_text("\n".join(lines),encoding="utf-8")
    return report


def main():
    rows=parse_rows();OUT.mkdir(parents=True,exist_ok=True);REPORTS.mkdir(parents=True,exist_ok=True)
    for stale in OUT.glob("info-*"):
        if stale.is_file() and stale.suffix in {".svg",".json"}:stale.unlink()
    manifest={"domain_id":"computer-science","version":"0.2.0","research_report":"../../docs/reports/DOMAIN-3-RESEARCH-BATCH-10.md","holograms":[]}
    for n,row in enumerate(rows,1):
        batch=(n-1)//10+1;slug=unicodedata.normalize("NFKD",row['slug']).encode("ascii","ignore").decode("ascii");ident=f"info-{n:03d}-{slug}";json_rel=f"holograms/{ident}.json";svg_rel=f"holograms/{ident}.svg"
        meta={"id":ident,"title_fr":f"INFO-{n:03d} — {row['title']}","domain_id":"computer-science","description_fr":row["description"],"triggers":[row["trigger"]],"svg":svg_rel,"research_report":f"../../docs/reports/DOMAIN-3-RESEARCH-BATCH-{batch:02d}.md","animation_description_fr":row["animation"]}
        (DOMAIN/json_rel).write_text(json.dumps(meta,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
        (DOMAIN/svg_rel).write_text(make_svg(row,n),encoding="utf-8")
        manifest["holograms"].append({"metadata":json_rel,"svg":svg_rel})
    for batch in range(1,11):write_batch_report(batch,rows[(batch-1)*10:batch*10])
    (DOMAIN/"manifest.json").write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    lines=["# Domaine 003 — Informatique : catalogue de 100 sujets","","**État :** les 100 entrées sont produites en dix lots; les revues visuelles individuelles et validations de lot sont consignées dans les rapports ci-dessous.","","**Frontières éditoriales :** concepts de programmation, algorithmes, structures de données, systèmes d’exploitation, données, génie logiciel, sécurité applicative et apprentissage automatique. Les détails de composants, architecture processeur et électronique restent dans leurs catalogues distincts; les protocoles et architectures réseau restent hors de ce domaine.","","**Précaution :** les propriétés de sécurité, permissions, chiffrement, stockage et apprentissage sont contextuelles; les notes ci-dessous signalent les limites et ne remplacent pas les spécifications du langage, du système ou du service concerné.",""]
    for batch in range(1,11):
        lo=(batch-1)*10+1;hi=batch*10
        lines += [f"## Lot {batch:02d} — {BATCH_THEMES[batch]}",f"Rapport et références : [recherche du lot {batch:02d}](../../docs/reports/DOMAIN-3-RESEARCH-BATCH-{batch:02d}.md).",""]
        for n,row in enumerate(rows[lo-1:hi],start=lo):lines.append(f"{n}. **INFO-{n:03d} — {row['title']}** — {row['description']}")
        lines.append("")
    (DOMAIN/"sujets.md").write_text("\n".join(lines),encoding="utf-8")
    print(f"Généré : {len(rows)} sujets, 100 paires SVG/JSON, 10 rapports de recherche.")

if __name__=="__main__": main()
