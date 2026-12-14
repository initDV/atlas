# Domaine 003 — Recherche et conception du lot 08

**Lot : INFO-071 à INFO-080 — Génie logiciel et outils.** Recherche par sujet avant dessin; les rendus et la revue visuelle sont consignés après le lot.

## Références consultées et portée

- [Pro Git 2e — repository history, branches, merging and workflows](https://github.com/progit/progit2). Portée: concepts et implémentations représentés, pas une spécification universelle d’un langage, système ou service.
- [OSSU Computer Science curriculum — software engineering fundamentals](https://github.com/ossu/computer-science). Portée: concepts et implémentations représentés, pas une spécification universelle d’un langage, système ou service.

## Fiches de recherche

### INFO-071 — Historique Git
- **Fait retenu :** Un commit Git référence un instantané et des commits parents plutôt qu’un simple delta textuel.
- **Limite :** Les branches sont des références mobiles et l’historique peut être réécrit localement.
- **Repère visuel :** `parents` ; exemple de compréhension : «c1 ← c2 ← c3 (chaque commit a un parent)». Ce repère bref est inscrit dans le SVG.

### INFO-072 — Branches et fusion
- **Fait retenu :** Une fusion peut nécessiter une résolution de conflit lorsque les modifications se chevauchent.
- **Limite :** La fusion rapide, le rebase et les règles d’équipe produisent des historiques différents.
- **Repère visuel :** `branche/merge` ; exemple de compréhension : «main ──┬── feature ──┬── merge». Ce repère bref est inscrit dans le SVG.

### INFO-073 — Test unitaire
- **Fait retenu :** Un test automatisé compare le comportement observé à une attente explicite.
- **Limite :** Les doubles de test peuvent masquer des différences avec l’intégration réelle.
- **Repère visuel :** `assert=5` ; exemple de compréhension : «entrée 2,3 → assert résultat == 5». Ce repère bref est inscrit dans le SVG.

### INFO-074 — Niveaux de tests
- **Fait retenu :** Les tests d’intégration couvrent des collaborations entre composants.
- **Limite :** La frontière entre niveaux de test varie selon l’équipe.
- **Repère visuel :** `contrat` ; exemple de compréhension : «API + base + file → test de contrat». Ce repère bref est inscrit dans le SVG.

### INFO-075 — Débogueur
- **Fait retenu :** Un point d’arrêt permet de suspendre le programme dans un environnement de débogage.
- **Limite :** Les optimisations et environnements distants peuvent modifier la correspondance source-exécution.
- **Repère visuel :** `breakpoint` ; exemple de compréhension : «ligne 42 : pause ; inspecter x = 7». Ce repère bref est inscrit dans le SVG.

### INFO-076 — Intégration continue
- **Fait retenu :** Une CI exécute des étapes reproductibles sur des changements de code.
- **Limite :** Un pipeline vert ne prouve pas l’absence de défauts ni une mise en production sûre.
- **Repère visuel :** `build→test` ; exemple de compréhension : «build → lint → tests → release». Ce repère bref est inscrit dans le SVG.

### INFO-077 — Version sémantique
- **Fait retenu :** SemVer associe les changements incompatibles, fonctionnalités rétrocompatibles et corrections à des composantes de version.
- **Limite :** La promesse ne tient que si le logiciel respecte la spécification et définit son API publique.
- **Repère visuel :** `2.4.1` ; exemple de compréhension : «version = 2.4.1 (MAJOR.MINOR.PATCH)». Ce repère bref est inscrit dans le SVG.

### INFO-078 — Verrouillage des dépendances
- **Fait retenu :** Les gestionnaires utilisent des fichiers de verrouillage pour enregistrer un graphe de versions résolu.
- **Limite :** Un lockfile ne garantit ni sécurité, ni reproductibilité complète de l’environnement.
- **Repère visuel :** `lockfile` ; exemple de compréhension : «verrou : paquet 1.2.3 + empreinte». Ce repère bref est inscrit dans le SVG.

### INFO-079 — Architecture en couches
- **Fait retenu :** La séparation des responsabilités aide à structurer un système logiciel.
- **Limite :** Le nombre de couches et les règles d’appel sont des choix architecturaux.
- **Repère visuel :** `UI→service` ; exemple de compréhension : «interface → service → persistance». Ce repère bref est inscrit dans le SVG.

### INFO-080 — Contrat d’API
- **Fait retenu :** Une interface d’API spécifie la forme des échanges et les erreurs prévues.
- **Limite :** Un contrat ne fixe pas à lui seul disponibilité, sécurité ou compatibilité future.
- **Repère visuel :** `schéma` ; exemple de compréhension : «requête validée → réponse conforme au schéma». Ce repère bref est inscrit dans le SVG.

## Revue visuelle individuelle et contrôles

Les dix vignettes INFO-071 à INFO-080 ont été réexaminées séparément après le retour signalant un rendu trop générique. Chaque SVG porte maintenant un repère central propre au sujet; l’exemple associé ci-dessus a été vérifié contre son concept. Les vues ont été rendues par Chromium et examinées une par une.

Le lot passe la validation structurelle globale et l’audit du contraste et du relief à 390 px. Les rapports gardent, pour chaque fiche, son fait, sa limite, son repère et son exemple concret.
