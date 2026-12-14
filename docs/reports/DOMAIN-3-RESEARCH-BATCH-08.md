# Domaine 003 — Recherche et conception du lot 08

**Lot : INFO-071 à INFO-080 — Génie logiciel et outils.** Recherche par sujet avant dessin; les rendus et la revue visuelle sont consignés après le lot.

## Références consultées et portée

- [Pro Git 2e — repository history, branches, merging and workflows](https://github.com/progit/progit2). Portée: concepts et implémentations représentés, pas une spécification universelle d’un langage, système ou service.
- [OSSU Computer Science curriculum — software engineering fundamentals](https://github.com/ossu/computer-science). Portée: concepts et implémentations représentés, pas une spécification universelle d’un langage, système ou service.

## Fiches de recherche

### INFO-071 — Historique Git
- **Fait retenu :** Un commit Git référence un instantané et des commits parents plutôt qu’un simple delta textuel.
- **Limite :** Les branches sont des références mobiles et l’historique peut être réécrit localement.
- **Dessin :** scène isométrique originale avec faces et composants distincts; les libellés nomment les éléments et le chemin animé montre le lien fonctionnel.

### INFO-072 — Branches et fusion
- **Fait retenu :** Une fusion peut nécessiter une résolution de conflit lorsque les modifications se chevauchent.
- **Limite :** La fusion rapide, le rebase et les règles d’équipe produisent des historiques différents.
- **Dessin :** scène isométrique originale avec faces et composants distincts; les libellés nomment les éléments et le chemin animé montre le lien fonctionnel.

### INFO-073 — Test unitaire
- **Fait retenu :** Un test automatisé compare le comportement observé à une attente explicite.
- **Limite :** Les doubles de test peuvent masquer des différences avec l’intégration réelle.
- **Dessin :** scène isométrique originale avec faces et composants distincts; les libellés nomment les éléments et le chemin animé montre le lien fonctionnel.

### INFO-074 — Niveaux de tests
- **Fait retenu :** Les tests d’intégration couvrent des collaborations entre composants.
- **Limite :** La frontière entre niveaux de test varie selon l’équipe.
- **Dessin :** scène isométrique originale avec faces et composants distincts; les libellés nomment les éléments et le chemin animé montre le lien fonctionnel.

### INFO-075 — Débogueur
- **Fait retenu :** Un point d’arrêt permet de suspendre le programme dans un environnement de débogage.
- **Limite :** Les optimisations et environnements distants peuvent modifier la correspondance source-exécution.
- **Dessin :** scène isométrique originale avec faces et composants distincts; les libellés nomment les éléments et le chemin animé montre le lien fonctionnel.

### INFO-076 — Intégration continue
- **Fait retenu :** Une CI exécute des étapes reproductibles sur des changements de code.
- **Limite :** Un pipeline vert ne prouve pas l’absence de défauts ni une mise en production sûre.
- **Dessin :** scène isométrique originale avec faces et composants distincts; les libellés nomment les éléments et le chemin animé montre le lien fonctionnel.

### INFO-077 — Version sémantique
- **Fait retenu :** SemVer associe les changements incompatibles, fonctionnalités rétrocompatibles et corrections à des composantes de version.
- **Limite :** La promesse ne tient que si le logiciel respecte la spécification et définit son API publique.
- **Dessin :** scène isométrique originale avec faces et composants distincts; les libellés nomment les éléments et le chemin animé montre le lien fonctionnel.

### INFO-078 — Verrouillage des dépendances
- **Fait retenu :** Les gestionnaires utilisent des fichiers de verrouillage pour enregistrer un graphe de versions résolu.
- **Limite :** Un lockfile ne garantit ni sécurité, ni reproductibilité complète de l’environnement.
- **Dessin :** scène isométrique originale avec faces et composants distincts; les libellés nomment les éléments et le chemin animé montre le lien fonctionnel.

### INFO-079 — Architecture en couches
- **Fait retenu :** La séparation des responsabilités aide à structurer un système logiciel.
- **Limite :** Le nombre de couches et les règles d’appel sont des choix architecturaux.
- **Dessin :** scène isométrique originale avec faces et composants distincts; les libellés nomment les éléments et le chemin animé montre le lien fonctionnel.

### INFO-080 — Contrat d’API
- **Fait retenu :** Une interface d’API spécifie la forme des échanges et les erreurs prévues.
- **Limite :** Un contrat ne fixe pas à lui seul disponibilité, sécurité ou compatibilité future.
- **Dessin :** scène isométrique originale avec faces et composants distincts; les libellés nomment les éléments et le chemin animé montre le lien fonctionnel.

## Revue et validation du lot

- **Revue visuelle :** INFO-071 à INFO-075 puis INFO-076 à INFO-080, affichés et contrôlés individuellement en séries de cinq.
- **Retouches :** aucune après revue finale; l’historique Git, le pipeline, le débogueur et les séparations d’architecture sont reconnaissables et distincts.
- **Validation :** validateur global réussi (300 hologrammes, 3 domaines); audit visuel réussi sur les dix SVG du lot.
- **Blocage restant :** aucun.
