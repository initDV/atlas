# Domaine 003 — Recherche et conception du lot 03

**Lot : INFO-021 à INFO-030 — Structures de données.** Recherche par sujet avant dessin; les rendus et la revue visuelle sont consignés après le lot.

## Références consultées et portée

- [Morin, Open Data Structures — arrays, lists, queues, trees, heaps and hash tables](https://github.com/patmorin/ods). Portée: concepts et implémentations représentés, pas une spécification universelle d’un langage, système ou service.
- [Trekhleb, JavaScript Algorithms — worked data-structure implementations](https://github.com/trekhleb/javascript-algorithms). Portée: concepts et implémentations représentés, pas une spécification universelle d’un langage, système ou service.

## Fiches de recherche

### INFO-021 — Tableau contigu
- **Fait retenu :** Les tableaux indexés offrent un accès par position selon les garanties du langage ou de la structure.
- **Limite :** Insertion et suppression au milieu peuvent demander le déplacement d’éléments.
- **Dessin :** scène isométrique originale avec faces et composants distincts; les libellés nomment les éléments et le chemin animé montre le lien fonctionnel.

### INFO-022 — Liste chaînée
- **Fait retenu :** Dans une liste simplement chaînée, chaque nœud porte typiquement un lien vers son successeur.
- **Limite :** Accès à une position demande un parcours; allocation et localité diffèrent d’un tableau.
- **Dessin :** scène isométrique originale avec faces et composants distincts; les libellés nomment les éléments et le chemin animé montre le lien fonctionnel.

### INFO-023 — Pile LIFO
- **Fait retenu :** Une pile abstraite impose l’ordre LIFO et les opérations de sommet.
- **Limite :** Les noms d’opérations et capacités dépendent de l’implémentation.
- **Dessin :** scène isométrique originale avec faces et composants distincts; les libellés nomment les éléments et le chemin animé montre le lien fonctionnel.

### INFO-024 — File FIFO
- **Fait retenu :** Une file FIFO préserve l’ordre d’arrivée dans ses opérations abstraites.
- **Limite :** Un système réel peut appliquer priorités, limites ou abandons.
- **Dessin :** scène isométrique originale avec faces et composants distincts; les libellés nomment les éléments et le chemin animé montre le lien fonctionnel.

### INFO-025 — Double file
- **Fait retenu :** Une deque généralise les accès de tête et de queue.
- **Limite :** Les limites d’accès et coûts varient avec l’implémentation.
- **Dessin :** scène isométrique originale avec faces et composants distincts; les libellés nomment les éléments et le chemin animé montre le lien fonctionnel.

### INFO-026 — Table de hachage
- **Fait retenu :** Les tables de hachage associent clés et valeurs via des fonctions de hachage et une stratégie de collision.
- **Limite :** Les performances dépendent du hachage, du facteur de charge et de l’implémentation.
- **Dessin :** scène isométrique originale avec faces et composants distincts; les libellés nomment les éléments et le chemin animé montre le lien fonctionnel.

### INFO-027 — Arbre binaire
- **Fait retenu :** La définition binaire limite le nombre d’enfants directs à deux.
- **Limite :** Équilibrage et propriété d’ordre ne sont pas garantis sans règle supplémentaire.
- **Dessin :** scène isométrique originale avec faces et composants distincts; les libellés nomment les éléments et le chemin animé montre le lien fonctionnel.

### INFO-028 — Arbre de recherche
- **Fait retenu :** La propriété de recherche dépend de l’ordre des clés maintenu dans chaque nœud.
- **Limite :** Un arbre déséquilibré peut se comporter comme une liste.
- **Dessin :** scène isométrique originale avec faces et composants distincts; les libellés nomment les éléments et le chemin animé montre le lien fonctionnel.

### INFO-029 — Tas binaire
- **Fait retenu :** Un tas garantit une relation locale parent-enfant, pas un tri complet de tous les éléments.
- **Limite :** Le sens de priorité et la gestion des égalités sont à choisir.
- **Dessin :** scène isométrique originale avec faces et composants distincts; les libellés nomment les éléments et le chemin animé montre le lien fonctionnel.

### INFO-030 — Trie de préfixes
- **Fait retenu :** Un trie organise les chemins par symbole et peut terminer plusieurs clés à différents nœuds.
- **Limite :** Alphabet, encodage des chaînes et représentation des branches influent sur l’espace mémoire.
- **Dessin :** scène isométrique originale avec faces et composants distincts; les libellés nomment les éléments et le chemin animé montre le lien fonctionnel.

## Revue et validation du lot

- **Revue visuelle :** INFO-021 à INFO-025 puis INFO-026 à INFO-030, séparément par séries de cinq.
- **Retouches :** INFO-024 redessiné en file horizontale (la première esquisse évoquait une pile verticale); les chemins d’exploration des graphes ont été placés derrière les nœuds pour ne pas masquer leurs faces.
- **Validation :** validateur global réussi (300 hologrammes, 3 domaines); audit visuel réussi sur les dix SVG du lot.
- **Blocage restant :** aucun.
