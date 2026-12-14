# Domaine 003 — Recherche et conception du lot 02

**Lot : INFO-011 à INFO-020 — Algorithmes et contrôle.** Recherche par sujet avant dessin; les rendus et la revue visuelle sont consignés après le lot.

## Références consultées et portée

- [Trekhleb, JavaScript Algorithms — explained algorithms and data structures](https://github.com/trekhleb/javascript-algorithms). Portée: concepts et implémentations représentés, pas une spécification universelle d’un langage, système ou service.
- [Morin, Open Data Structures — textbook and complete implementations](https://github.com/patmorin/ods). Portée: concepts et implémentations représentés, pas une spécification universelle d’un langage, système ou service.

## Fiches de recherche

### INFO-011 — Séquence d’instructions
- **Fait retenu :** Une séquence rend visibles l’ordre des opérations et la dépendance des sorties aux entrées.
- **Limite :** Les étapes doivent être précisées avant de déduire coût ou comportement.
- **Repère visuel :** `étapes` ; exemple de compréhension : «entrée → étape 1 → étape 2 → résultat». Ce repère bref est inscrit dans le SVG.

### INFO-012 — Branchement conditionnel
- **Fait retenu :** Un branchement sélectionne un chemin parmi ceux définis par le programme.
- **Limite :** Les règles de vérité et les effets de bord varient selon langage et code.
- **Repère visuel :** `x<0 ?` ; exemple de compréhension : «x < 0 ? branche A : branche B». Ce repère bref est inscrit dans le SVG.

### INFO-013 — Boucle
- **Fait retenu :** Une boucle correcte possède une condition de terminaison ou une intention explicite de répétition infinie.
- **Limite :** Une condition qui ne progresse pas peut produire une boucle non terminante.
- **Repère visuel :** `i++` ; exemple de compréhension : «i = 0 → i + 1 → condition d’arrêt». Ce repère bref est inscrit dans le SVG.

### INFO-014 — Récursion
- **Fait retenu :** Une récursion a besoin d’un cas de base atteignable et d’un progrès vers celui-ci.
- **Limite :** Profondeur maximale et coût de pile dépendent de l’exécution.
- **Repère visuel :** `f(n−1)` ; exemple de compréhension : «f(3) → f(2) → base → retours». Ce repère bref est inscrit dans le SVG.

### INFO-015 — Recherche linéaire
- **Fait retenu :** Dans le pire cas, une collection non ordonnée exige de parcourir tous ses éléments.
- **Limite :** Le coût réel dépend de la position de la cible et de l’accès aux éléments.
- **Repère visuel :** `cible=2` ; exemple de compréhension : «[4, 9, 2, 7] : cible 2 à l’index 2». Ce repère bref est inscrit dans le SVG.

### INFO-016 — Recherche binaire
- **Fait retenu :** La recherche binaire réduit de moitié l’intervalle à chaque étape dans une séquence triée à accès adapté.
- **Limite :** Trier peut coûter plus que la recherche unique; indices et doublons doivent être définis.
- **Repère visuel :** `milieu=5` ; exemple de compréhension : «[1, 3, 5, 7, 9] : milieu = 5». Ce repère bref est inscrit dans le SVG.

### INFO-017 — Tri par comparaison
- **Fait retenu :** La correction du tri dépend d’un comparateur cohérent et d’un invariant respecté.
- **Limite :** Stabilité et complexité varient d’un algorithme à l’autre.
- **Repère visuel :** `tri ↑` ; exemple de compréhension : «[4, 1, 3, 2] → [1, 2, 3, 4]». Ce repère bref est inscrit dans le SVG.

### INFO-018 — Diviser pour régner
- **Fait retenu :** La méthode se prête aux problèmes dont les sous-problèmes et leur combinaison sont définis.
- **Limite :** Le coût dépend du nombre, de la taille et du coût de combinaison des sous-problèmes.
- **Repère visuel :** `n/2 → fusion` ; exemple de compréhension : «n → n/2 + n/2 → fusion». Ce repère bref est inscrit dans le SVG.

### INFO-019 — Programmation dynamique
- **Fait retenu :** Mémoïsation ou tabulation exploite la structure de sous-problèmes répétitifs.
- **Limite :** La table utile dépend de la formulation; l’approche ne rend pas tout problème plus rapide.
- **Repère visuel :** `memo[5]` ; exemple de compréhension : «memo[5] réutilisée : pas de recalcul». Ce repère bref est inscrit dans le SVG.

### INFO-020 — Complexité asymptotique
- **Fait retenu :** La notation grand O borne un ordre de croissance sous des hypothèses explicites.
- **Limite :** Elle ne prédit pas seule le temps réel ni les constantes matérielles.
- **Repère visuel :** `O(log n)` ; exemple de compréhension : «O(1) · O(log n) · O(n)». Ce repère bref est inscrit dans le SVG.

## Revue visuelle individuelle et contrôles

Les dix vignettes INFO-011 à INFO-020 ont été réexaminées séparément après le retour signalant un rendu trop générique. Chaque SVG porte maintenant un repère central propre au sujet; l’exemple associé ci-dessus a été vérifié contre son concept. Les vues ont été rendues par Chromium et examinées une par une.

Le lot passe la validation structurelle globale et l’audit du contraste et du relief à 390 px. Les rapports gardent, pour chaque fiche, son fait, sa limite, son repère et son exemple concret.
