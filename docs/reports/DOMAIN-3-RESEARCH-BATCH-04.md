# Domaine 003 — Recherche et conception du lot 04

**Lot : INFO-031 à INFO-040 — Graphes et représentation syntaxique.** Recherche par sujet avant dessin; les rendus et la revue visuelle sont consignés après le lot.

## Références consultées et portée

- [Trekhleb, JavaScript Algorithms — graph traversal and graph algorithms](https://github.com/trekhleb/javascript-algorithms). Portée: concepts et implémentations représentés, pas une spécification universelle d’un langage, système ou service.
- [Morin, Open Data Structures — graph and tree abstractions](https://github.com/patmorin/ods). Portée: concepts et implémentations représentés, pas une spécification universelle d’un langage, système ou service.

## Fiches de recherche

### INFO-031 — Graphe
- **Fait retenu :** Un graphe est décrit par ses sommets et arêtes; orientation et poids sont des choix de modèle.
- **Limite :** Un dessin visuel ne suffit pas à préciser multiplicité, orientation ou poids.
- **Dessin :** scène isométrique originale avec faces et composants distincts; les libellés nomment les éléments et le chemin animé montre le lien fonctionnel.

### INFO-032 — Parcours en largeur
- **Fait retenu :** BFS explore par distance en nombre d’arêtes dans un graphe non pondéré.
- **Limite :** L’ordre parmi des voisins dépend de la représentation et de la règle de départage.
- **Dessin :** scène isométrique originale avec faces et composants distincts; les libellés nomment les éléments et le chemin animé montre le lien fonctionnel.

### INFO-033 — Parcours en profondeur
- **Fait retenu :** DFS peut être implémenté par pile explicite ou par appels récursifs.
- **Limite :** L’ordre de visite n’est pas unique et dépend du choix des voisins.
- **Dessin :** scène isométrique originale avec faces et composants distincts; les libellés nomment les éléments et le chemin animé montre le lien fonctionnel.

### INFO-034 — Chemin pondéré
- **Fait retenu :** Un poids représente la quantité choisie par le modèle, pas nécessairement une distance physique.
- **Limite :** Le sens d’un poids et les unités doivent être définis avant interprétation.
- **Dessin :** scène isométrique originale avec faces et composants distincts; les libellés nomment les éléments et le chemin animé montre le lien fonctionnel.

### INFO-035 — Plus court chemin
- **Fait retenu :** L’algorithme classique de Dijkstra exige des poids d’arêtes non négatifs.
- **Limite :** Poids négatifs nécessitent d’autres algorithmes; les égalités peuvent produire plusieurs chemins.
- **Dessin :** scène isométrique originale avec faces et composants distincts; les libellés nomment les éléments et le chemin animé montre le lien fonctionnel.

### INFO-036 — Tri topologique
- **Fait retenu :** Un ordre topologique existe pour un graphe orienté acyclique et respecte ses arêtes.
- **Limite :** Un cycle rend impossible un ordre topologique complet.
- **Dessin :** scène isométrique originale avec faces et composants distincts; les libellés nomment les éléments et le chemin animé montre le lien fonctionnel.

### INFO-037 — Arbre couvrant
- **Fait retenu :** Un arbre couvrant d’un graphe connexe contient un chemin entre chaque paire de sommets sans cycle.
- **Limite :** Un arbre couvrant minimal nécessite des poids et un critère d’optimisation.
- **Dessin :** scène isométrique originale avec faces et composants distincts; les libellés nomment les éléments et le chemin animé montre le lien fonctionnel.

### INFO-038 — Machine à états
- **Fait retenu :** Un automate fini possède un nombre fini d’états et des règles de transition définies.
- **Limite :** La représentation ne couvre pas automatiquement toute la logique temporelle d’un système.
- **Dessin :** scène isométrique originale avec faces et composants distincts; les libellés nomment les éléments et le chemin animé montre le lien fonctionnel.

### INFO-039 — Automate régulier
- **Fait retenu :** Les langages réguliers sont reconnus par des automates finis déterministes ou non déterministes.
- **Limite :** Les expressions régulières de certains langages offrent des extensions au-delà des langages réguliers.
- **Dessin :** scène isométrique originale avec faces et composants distincts; les libellés nomment les éléments et le chemin animé montre le lien fonctionnel.

### INFO-040 — Arbre syntaxique
- **Fait retenu :** Un AST traduit une structure syntaxique construite par un parseur selon une grammaire.
- **Limite :** Les formes exactes de l’arbre dépendent de la grammaire et du parseur.
- **Dessin :** scène isométrique originale avec faces et composants distincts; les libellés nomment les éléments et le chemin animé montre le lien fonctionnel.

## Revue et validation du lot

- **Revue visuelle :** INFO-031 à INFO-035 puis INFO-036 à INFO-040, chacune affichée et examinée individuellement.
- **Retouches :** aucun redessin après revue finale; les arêtes sont derrière les volumes et les chemins animés suivent les parcours décrits (largeur, profondeur, plus court chemin, DAG ou arbre).
- **Validation :** validateur global réussi (300 hologrammes, 3 domaines); audit visuel réussi sur les dix SVG du lot.
- **Blocage restant :** aucun.
