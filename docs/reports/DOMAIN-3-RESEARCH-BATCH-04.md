# Domaine 003 — Recherche et conception du lot 04

**Lot : INFO-031 à INFO-040 — Graphes et représentation syntaxique.** Recherche par sujet avant dessin; les rendus et la revue visuelle sont consignés après le lot.

## Références consultées et portée

- [Trekhleb, JavaScript Algorithms — graph traversal and graph algorithms](https://github.com/trekhleb/javascript-algorithms). Portée: concepts et implémentations représentés, pas une spécification universelle d’un langage, système ou service.
- [Morin, Open Data Structures — graph and tree abstractions](https://github.com/patmorin/ods). Portée: concepts et implémentations représentés, pas une spécification universelle d’un langage, système ou service.

## Fiches de recherche

### INFO-031 — Graphe
- **Fait retenu :** Un graphe est décrit par ses sommets et arêtes; orientation et poids sont des choix de modèle.
- **Limite :** Un dessin visuel ne suffit pas à préciser multiplicité, orientation ou poids.
- **Repère visuel :** `V / E` ; exemple de compréhension : «V={A,B,C} ; E={(A,B),(B,C)}». Ce repère bref est inscrit dans le SVG.

### INFO-032 — Parcours en largeur
- **Fait retenu :** BFS explore par distance en nombre d’arêtes dans un graphe non pondéré.
- **Limite :** L’ordre parmi des voisins dépend de la représentation et de la règle de départage.
- **Repère visuel :** `BFS` ; exemple de compréhension : «BFS : niveau 0 | niveau 1 | niveau 2». Ce repère bref est inscrit dans le SVG.

### INFO-033 — Parcours en profondeur
- **Fait retenu :** DFS peut être implémenté par pile explicite ou par appels récursifs.
- **Limite :** L’ordre de visite n’est pas unique et dépend du choix des voisins.
- **Repère visuel :** `DFS` ; exemple de compréhension : «DFS : A → B → D puis retour arrière». Ce repère bref est inscrit dans le SVG.

### INFO-034 — Chemin pondéré
- **Fait retenu :** Un poids représente la quantité choisie par le modèle, pas nécessairement une distance physique.
- **Limite :** Le sens d’un poids et les unités doivent être définis avant interprétation.
- **Repère visuel :** `4 + 2` ; exemple de compréhension : «A —4— B —2— C (poids des arêtes)». Ce repère bref est inscrit dans le SVG.

### INFO-035 — Plus court chemin
- **Fait retenu :** L’algorithme classique de Dijkstra exige des poids d’arêtes non négatifs.
- **Limite :** Poids négatifs nécessitent d’autres algorithmes; les égalités peuvent produire plusieurs chemins.
- **Repère visuel :** `dist=0` ; exemple de compréhension : «dist(S)=0 ; relâcher une arête sortante». Ce repère bref est inscrit dans le SVG.

### INFO-036 — Tri topologique
- **Fait retenu :** Un ordre topologique existe pour un graphe orienté acyclique et respecte ses arêtes.
- **Limite :** Un cycle rend impossible un ordre topologique complet.
- **Repère visuel :** `DAG` ; exemple de compréhension : «A → C → B → D (ordre topologique)». Ce repère bref est inscrit dans le SVG.

### INFO-037 — Arbre couvrant
- **Fait retenu :** Un arbre couvrant d’un graphe connexe contient un chemin entre chaque paire de sommets sans cycle.
- **Limite :** Un arbre couvrant minimal nécessite des poids et un critère d’optimisation.
- **Repère visuel :** `n−1 liens` ; exemple de compréhension : «arbre couvrant : n−1 arêtes, sans cycle». Ce repère bref est inscrit dans le SVG.

### INFO-038 — Machine à états
- **Fait retenu :** Un automate fini possède un nombre fini d’états et des règles de transition définies.
- **Limite :** La représentation ne couvre pas automatiquement toute la logique temporelle d’un système.
- **Repère visuel :** `q0→q1*` ; exemple de compréhension : «q0 —1→ q1* (état final)». Ce repère bref est inscrit dans le SVG.

### INFO-039 — Automate régulier
- **Fait retenu :** Les langages réguliers sont reconnus par des automates finis déterministes ou non déterministes.
- **Limite :** Les expressions régulières de certains langages offrent des extensions au-delà des langages réguliers.
- **Repère visuel :** `a*b` ; exemple de compréhension : «a*b : boucle sur a, sortie sur b». Ce repère bref est inscrit dans le SVG.

### INFO-040 — Arbre syntaxique
- **Fait retenu :** Un AST traduit une structure syntaxique construite par un parseur selon une grammaire.
- **Limite :** Les formes exactes de l’arbre dépendent de la grammaire et du parseur.
- **Repère visuel :** `AST` ; exemple de compréhension : «a + b × c → (+ a (* b c))». Ce repère bref est inscrit dans le SVG.

## Revue visuelle individuelle et contrôles

Les dix vignettes INFO-031 à INFO-040 ont été réexaminées séparément après le retour signalant un rendu trop générique. Chaque SVG porte maintenant un repère central propre au sujet; l’exemple associé ci-dessus a été vérifié contre son concept. Les vues ont été rendues par Chromium et examinées une par une.

Le lot passe la validation structurelle globale et l’audit du contraste et du relief à 390 px. Les rapports gardent, pour chaque fiche, son fait, sa limite, son repère et son exemple concret.
