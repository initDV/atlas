# Domaine 003 — Recherche et conception du lot 05

**Lot : INFO-041 à INFO-050 — Programmation et langages.** Recherche par sujet avant dessin; les rendus et la revue visuelle sont consignés après le lot.

## Références consultées et portée

- [Bob Nystrom, Crafting Interpreters — parsing, ASTs, interpreters and bytecode VM](https://github.com/munificent/craftinginterpreters). Portée: concepts et implémentations représentés, pas une spécification universelle d’un langage, système ou service.
- [Allen Downey, Think Python — variables, functions and iteration](https://github.com/AllenDowney/ThinkPython). Portée: concepts et implémentations représentés, pas une spécification universelle d’un langage, système ou service.

## Fiches de recherche

### INFO-041 — Types de données
- **Fait retenu :** Les systèmes de types statiques et dynamiques diffèrent dans le moment de vérification.
- **Limite :** Une représentation d’un type ne garantit pas à elle seule l’absence d’erreurs.
- **Repère visuel :** `int ≠ str` ; exemple de compréhension : «42 : entier ; « 42 » : chaîne». Ce repère bref est inscrit dans le SVG.

### INFO-042 — Portée lexicale
- **Fait retenu :** Dans une portée lexicale, la visibilité suit la structure du code source.
- **Limite :** Portée, durée de vie et visibilité ne sont pas des notions identiques.
- **Repère visuel :** `scope` ; exemple de compréhension : «global → fonction → bloc imbriqué». Ce repère bref est inscrit dans le SVG.

### INFO-043 — Appel de fonction
- **Fait retenu :** Les appels imbriqués nécessitent de préserver les contextes actifs jusqu’à leur retour.
- **Limite :** Convention d’appel, pile et optimisation dépendent de l’environnement.
- **Repère visuel :** `call/return` ; exemple de compréhension : «appel f(x) → cadre → valeur retournée». Ce repère bref est inscrit dans le SVG.

### INFO-044 — Pile de récursion
- **Fait retenu :** Une pile d’appels représente les contextes d’exécution actifs dans de nombreuses implémentations.
- **Limite :** L’optimisation de récursion terminale n’est pas garantie par tous les langages.
- **Repère visuel :** `cas de base` ; exemple de compréhension : «f(n) → f(n−1) → cas de base». Ce repère bref est inscrit dans le SVG.

### INFO-045 — Fermeture lexicale
- **Fait retenu :** Une fermeture conserve l’accès à des variables de son environnement lexical selon les règles du langage.
- **Limite :** Durée de vie et mutabilité des captures varient selon les langages.
- **Repère visuel :** `x capturé` ; exemple de compréhension : «fermeture = fonction + x capturé». Ce repère bref est inscrit dans le SVG.

### INFO-046 — Module logiciel
- **Fait retenu :** Une interface de module délimite les éléments exposés et les dépendances qu’il consomme.
- **Limite :** Visibilité, liaison et chargement sont propres au langage et à l’outil.
- **Repère visuel :** `API` ; exemple de compréhension : «module expose API ; cache l’implémentation». Ce repère bref est inscrit dans le SVG.

### INFO-047 — Exceptions
- **Fait retenu :** La propagation s’arrête lorsqu’un gestionnaire correspondant la prend en charge.
- **Limite :** Les erreurs récupérables et fatales, ainsi que les types d’exception, varient.
- **Repère visuel :** `throw/catch` ; exemple de compréhension : «throw E → catch E → reprise contrôlée». Ce repère bref est inscrit dans le SVG.

### INFO-048 — Itérateur
- **Fait retenu :** Un itérateur expose un protocole de parcours séquentiel défini par son langage.
- **Limite :** Un itérateur peut être consommable une seule fois ou porter des effets de bord.
- **Repère visuel :** `next()` ; exemple de compréhension : «next() → élément → done=true». Ce repère bref est inscrit dans le SVG.

### INFO-049 — Compilateur et interpréteur
- **Fait retenu :** Compilateurs et interpréteurs peuvent se combiner dans une même chaîne d’exécution.
- **Limite :** La distinction ne se réduit pas toujours à un binaire contre une exécution ligne par ligne.
- **Repère visuel :** `AST→code` ; exemple de compréhension : «source → AST → IR → code machine». Ce repère bref est inscrit dans le SVG.

### INFO-050 — Machine virtuelle
- **Fait retenu :** Une machine virtuelle définit un modèle d’instructions et d’état abstrait.
- **Limite :** Sécurité, performances et compatibilité dépendent de l’implémentation.
- **Repère visuel :** `PUSH/ADD` ; exemple de compréhension : «PUSH 2 ; PUSH 3 ; ADD → 5». Ce repère bref est inscrit dans le SVG.

## Revue visuelle individuelle et contrôles

Les dix vignettes INFO-041 à INFO-050 ont été réexaminées séparément après le retour signalant un rendu trop générique. Chaque SVG porte maintenant un repère central propre au sujet; l’exemple associé ci-dessus a été vérifié contre son concept. Les vues ont été rendues par Chromium et examinées une par une.

Le lot passe la validation structurelle globale et l’audit du contraste et du relief à 390 px. Les rapports gardent, pour chaque fiche, son fait, sa limite, son repère et son exemple concret.
