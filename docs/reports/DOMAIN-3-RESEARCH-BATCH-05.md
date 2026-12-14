# Domaine 003 — Recherche et conception du lot 05

**Lot : INFO-041 à INFO-050 — Programmation et langages.** Recherche par sujet avant dessin; les rendus et la revue visuelle sont consignés après le lot.

## Références consultées et portée

- [Bob Nystrom, Crafting Interpreters — parsing, ASTs, interpreters and bytecode VM](https://github.com/munificent/craftinginterpreters). Portée: concepts et implémentations représentés, pas une spécification universelle d’un langage, système ou service.
- [Allen Downey, Think Python — variables, functions and iteration](https://github.com/AllenDowney/ThinkPython). Portée: concepts et implémentations représentés, pas une spécification universelle d’un langage, système ou service.

## Fiches de recherche

### INFO-041 — Types de données
- **Fait retenu :** Les systèmes de types statiques et dynamiques diffèrent dans le moment de vérification.
- **Limite :** Une représentation d’un type ne garantit pas à elle seule l’absence d’erreurs.
- **Dessin :** scène isométrique originale avec faces et composants distincts; les libellés nomment les éléments et le chemin animé montre le lien fonctionnel.

### INFO-042 — Portée lexicale
- **Fait retenu :** Dans une portée lexicale, la visibilité suit la structure du code source.
- **Limite :** Portée, durée de vie et visibilité ne sont pas des notions identiques.
- **Dessin :** scène isométrique originale avec faces et composants distincts; les libellés nomment les éléments et le chemin animé montre le lien fonctionnel.

### INFO-043 — Appel de fonction
- **Fait retenu :** Les appels imbriqués nécessitent de préserver les contextes actifs jusqu’à leur retour.
- **Limite :** Convention d’appel, pile et optimisation dépendent de l’environnement.
- **Dessin :** scène isométrique originale avec faces et composants distincts; les libellés nomment les éléments et le chemin animé montre le lien fonctionnel.

### INFO-044 — Pile de récursion
- **Fait retenu :** Une pile d’appels représente les contextes d’exécution actifs dans de nombreuses implémentations.
- **Limite :** L’optimisation de récursion terminale n’est pas garantie par tous les langages.
- **Dessin :** scène isométrique originale avec faces et composants distincts; les libellés nomment les éléments et le chemin animé montre le lien fonctionnel.

### INFO-045 — Fermeture lexicale
- **Fait retenu :** Une fermeture conserve l’accès à des variables de son environnement lexical selon les règles du langage.
- **Limite :** Durée de vie et mutabilité des captures varient selon les langages.
- **Dessin :** scène isométrique originale avec faces et composants distincts; les libellés nomment les éléments et le chemin animé montre le lien fonctionnel.

### INFO-046 — Module logiciel
- **Fait retenu :** Une interface de module délimite les éléments exposés et les dépendances qu’il consomme.
- **Limite :** Visibilité, liaison et chargement sont propres au langage et à l’outil.
- **Dessin :** scène isométrique originale avec faces et composants distincts; les libellés nomment les éléments et le chemin animé montre le lien fonctionnel.

### INFO-047 — Exceptions
- **Fait retenu :** La propagation s’arrête lorsqu’un gestionnaire correspondant la prend en charge.
- **Limite :** Les erreurs récupérables et fatales, ainsi que les types d’exception, varient.
- **Dessin :** scène isométrique originale avec faces et composants distincts; les libellés nomment les éléments et le chemin animé montre le lien fonctionnel.

### INFO-048 — Itérateur
- **Fait retenu :** Un itérateur expose un protocole de parcours séquentiel défini par son langage.
- **Limite :** Un itérateur peut être consommable une seule fois ou porter des effets de bord.
- **Dessin :** scène isométrique originale avec faces et composants distincts; les libellés nomment les éléments et le chemin animé montre le lien fonctionnel.

### INFO-049 — Compilateur et interpréteur
- **Fait retenu :** Compilateurs et interpréteurs peuvent se combiner dans une même chaîne d’exécution.
- **Limite :** La distinction ne se réduit pas toujours à un binaire contre une exécution ligne par ligne.
- **Dessin :** scène isométrique originale avec faces et composants distincts; les libellés nomment les éléments et le chemin animé montre le lien fonctionnel.

### INFO-050 — Machine virtuelle
- **Fait retenu :** Une machine virtuelle définit un modèle d’instructions et d’état abstrait.
- **Limite :** Sécurité, performances et compatibilité dépendent de l’implémentation.
- **Dessin :** scène isométrique originale avec faces et composants distincts; les libellés nomment les éléments et le chemin animé montre le lien fonctionnel.

## Revue et validation du lot

- **Revue visuelle :** INFO-041 à INFO-045 puis INFO-046 à INFO-050, examinés individuellement en deux séries de cinq.
- **Retouches :** aucune reprise finale; les scènes montrent typage, portée, appels, piles, fermetures, modules, exceptions, itérateurs, traduction et bytecode avec des compositions distinctes.
- **Validation :** validateur global réussi (300 hologrammes, 3 domaines); audit visuel réussi sur les dix SVG du lot.
- **Blocage restant :** aucun.
