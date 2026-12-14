# Domaine 003 — Recherche et conception du lot 07

**Lot : INFO-061 à INFO-070 — Bases de données.** Recherche par sujet avant dessin; les rendus et la revue visuelle sont consignés après le lot.

## Références consultées et portée

- [SQLite — official source tree and database engine implementation](https://github.com/sqlite/sqlite). Portée: concepts et implémentations représentés, pas une spécification universelle d’un langage, système ou service.
- [Morin, Open Data Structures — trees and indexing foundations](https://github.com/patmorin/ods). Portée: concepts et implémentations représentés, pas une spécification universelle d’un langage, système ou service.

## Fiches de recherche

### INFO-061 — Modèle relationnel
- **Fait retenu :** Une relation est un ensemble de tuples sur des attributs selon le modèle relationnel.
- **Limite :** SQL et les moteurs concrets ont des règles qui dépassent la représentation abstraite.
- **Dessin :** scène isométrique originale avec faces et composants distincts; les libellés nomment les éléments et le chemin animé montre le lien fonctionnel.

### INFO-062 — Clés et références
- **Fait retenu :** Les contraintes d’intégrité référentielle peuvent empêcher des références orphelines.
- **Limite :** Nullabilité, unicité et actions de suppression dépendent du schéma et du moteur.
- **Dessin :** scène isométrique originale avec faces et composants distincts; les libellés nomment les éléments et le chemin animé montre le lien fonctionnel.

### INFO-063 — Sélection et projection
- **Fait retenu :** Sélection et projection sont des opérations de l’algèbre relationnelle.
- **Limite :** SQL ajoute ordre, null, agrégations et sémantiques propres à son dialecte.
- **Dessin :** scène isométrique originale avec faces et composants distincts; les libellés nomment les éléments et le chemin animé montre le lien fonctionnel.

### INFO-064 — Jointure
- **Fait retenu :** Une jointure relie des lignes selon un prédicat défini.
- **Limite :** Valeurs nulles, doublons et types de jointure affectent le résultat.
- **Dessin :** scène isométrique originale avec faces et composants distincts; les libellés nomment les éléments et le chemin animé montre le lien fonctionnel.

### INFO-065 — Index de base de données
- **Fait retenu :** Les index accélèrent certaines lectures selon le plan choisi et la distribution des données.
- **Limite :** Ils occupent de l’espace et ajoutent du travail aux écritures.
- **Dessin :** scène isométrique originale avec faces et composants distincts; les libellés nomment les éléments et le chemin animé montre le lien fonctionnel.

### INFO-066 — Arbre B
- **Fait retenu :** Les arbres B gardent les feuilles à profondeur équilibrée sous des règles de division et fusion.
- **Limite :** Paramètres de fanout et variantes diffèrent entre implémentations.
- **Dessin :** scène isométrique originale avec faces et composants distincts; les libellés nomment les éléments et le chemin animé montre le lien fonctionnel.

### INFO-067 — Transaction
- **Fait retenu :** ACID désigne quatre propriétés visées par des systèmes transactionnels.
- **Limite :** Les niveaux d’isolation et garanties pratiques doivent être lus dans la documentation du moteur.
- **Dessin :** scène isométrique originale avec faces et composants distincts; les libellés nomment les éléments et le chemin animé montre le lien fonctionnel.

### INFO-068 — Normalisation relationnelle
- **Fait retenu :** La normalisation s’appuie sur des clés et dépendances fonctionnelles.
- **Limite :** Une décomposition doit préserver les informations utiles; les choix applicatifs varient.
- **Dessin :** scène isométrique originale avec faces et composants distincts; les libellés nomment les éléments et le chemin animé montre le lien fonctionnel.

### INFO-069 — Base orientée documents
- **Fait retenu :** Les bases documents modélisent des enregistrements structurés avec leurs propres règles d’indexation.
- **Limite :** Schéma, cohérence et transactions varient selon le moteur.
- **Dessin :** scène isométrique originale avec faces et composants distincts; les libellés nomment les éléments et le chemin animé montre le lien fonctionnel.

### INFO-070 — Magasin clé-valeur
- **Fait retenu :** La paire clé-valeur est une interface de stockage simple présente dans de nombreux systèmes.
- **Limite :** Expiration, cohérence et persistance sont propres au produit et à sa configuration.
- **Dessin :** scène isométrique originale avec faces et composants distincts; les libellés nomment les éléments et le chemin animé montre le lien fonctionnel.

## Revue et validation du lot

- **Revue visuelle :** INFO-061 à INFO-065 puis INFO-066 à INFO-070, chaque dessin affiché séparément en deux séries de cinq.
- **Retouches :** aucune reprise après revue; tables, clés, filtrage, jointure, index, transaction, normalisation, documents et clé-valeur gardent des compositions différenciées.
- **Validation :** validateur global réussi (300 hologrammes, 3 domaines); audit visuel réussi sur les dix SVG du lot.
- **Blocage restant :** aucun.
