# Domaine 003 — Recherche et conception du lot 03

**Lot : INFO-021 à INFO-030 — Structures de données.** Recherche par sujet avant dessin; les rendus et la revue visuelle sont consignés après le lot.

## Références consultées et portée

- [Morin, Open Data Structures — arrays, lists, queues, trees, heaps and hash tables](https://github.com/patmorin/ods). Portée: concepts et implémentations représentés, pas une spécification universelle d’un langage, système ou service.
- [Trekhleb, JavaScript Algorithms — worked data-structure implementations](https://github.com/trekhleb/javascript-algorithms). Portée: concepts et implémentations représentés, pas une spécification universelle d’un langage, système ou service.

## Fiches de recherche

### INFO-021 — Tableau contigu
- **Fait retenu :** Les tableaux indexés offrent un accès par position selon les garanties du langage ou de la structure.
- **Limite :** Insertion et suppression au milieu peuvent demander le déplacement d’éléments.
- **Repère visuel :** `index 0–3` ; exemple de compréhension : «index : 0  1  2  3 | valeur : 7  4  9  2». Ce repère bref est inscrit dans le SVG.

### INFO-022 — Liste chaînée
- **Fait retenu :** Dans une liste simplement chaînée, chaque nœud porte typiquement un lien vers son successeur.
- **Limite :** Accès à une position demande un parcours; allocation et localité diffèrent d’un tableau.
- **Repère visuel :** `A→B→C` ; exemple de compréhension : «A → B → C → ∅ (pointeurs)». Ce repère bref est inscrit dans le SVG.

### INFO-023 — Pile LIFO
- **Fait retenu :** Une pile abstraite impose l’ordre LIFO et les opérations de sommet.
- **Limite :** Les noms d’opérations et capacités dépendent de l’implémentation.
- **Repère visuel :** `LIFO` ; exemple de compréhension : «empiler A, B, C → dépiler C (LIFO)». Ce repère bref est inscrit dans le SVG.

### INFO-024 — File FIFO
- **Fait retenu :** Une file FIFO préserve l’ordre d’arrivée dans ses opérations abstraites.
- **Limite :** Un système réel peut appliquer priorités, limites ou abandons.
- **Repère visuel :** `FIFO` ; exemple de compréhension : «entrer A, B, C → sortir A (FIFO)». Ce repère bref est inscrit dans le SVG.

### INFO-025 — Double file
- **Fait retenu :** Une deque généralise les accès de tête et de queue.
- **Limite :** Les limites d’accès et coûts varient avec l’implémentation.
- **Repère visuel :** `2 côtés` ; exemple de compréhension : «ajout/retrait aux deux extrémités». Ce repère bref est inscrit dans le SVG.

### INFO-026 — Table de hachage
- **Fait retenu :** Les tables de hachage associent clés et valeurs via des fonctions de hachage et une stratégie de collision.
- **Limite :** Les performances dépendent du hachage, du facteur de charge et de l’implémentation.
- **Repère visuel :** `hash(k)` ; exemple de compréhension : «hash(clé) → case 3 → collision chaînée». Ce repère bref est inscrit dans le SVG.

### INFO-027 — Arbre binaire
- **Fait retenu :** La définition binaire limite le nombre d’enfants directs à deux.
- **Limite :** Équilibrage et propriété d’ordre ne sont pas garantis sans règle supplémentaire.
- **Repère visuel :** `racine 8` ; exemple de compréhension : «racine 8 → enfants 4 et 12». Ce repère bref est inscrit dans le SVG.

### INFO-028 — Arbre de recherche
- **Fait retenu :** La propriété de recherche dépend de l’ordre des clés maintenu dans chaque nœud.
- **Limite :** Un arbre déséquilibré peut se comporter comme une liste.
- **Repère visuel :** `5< / >5` ; exemple de compréhension : «5 : gauche < 5 ; droite > 5». Ce repère bref est inscrit dans le SVG.

### INFO-029 — Tas binaire
- **Fait retenu :** Un tas garantit une relation locale parent-enfant, pas un tri complet de tous les éléments.
- **Limite :** Le sens de priorité et la gestion des égalités sont à choisir.
- **Repère visuel :** `max=9` ; exemple de compréhension : «tas max : 9 à la racine». Ce repère bref est inscrit dans le SVG.

### INFO-030 — Trie de préfixes
- **Fait retenu :** Un trie organise les chemins par symbole et peut terminer plusieurs clés à différents nœuds.
- **Limite :** Alphabet, encodage des chaînes et représentation des branches influent sur l’espace mémoire.
- **Repère visuel :** `cat` ; exemple de compréhension : «préfixe c → a → t (mot « cat »)». Ce repère bref est inscrit dans le SVG.

## Revue visuelle individuelle et contrôles

Les dix vignettes INFO-021 à INFO-030 ont été réexaminées séparément après le retour signalant un rendu trop générique. Chaque SVG porte maintenant un repère central propre au sujet; l’exemple associé ci-dessus a été vérifié contre son concept. Les vues ont été rendues par Chromium et examinées une par une.

Le lot passe la validation structurelle globale et l’audit du contraste et du relief à 390 px. Les rapports gardent, pour chaque fiche, son fait, sa limite, son repère et son exemple concret.
