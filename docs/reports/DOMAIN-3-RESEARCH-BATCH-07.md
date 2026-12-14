# Domaine 003 — Recherche et conception du lot 07

**Lot : INFO-061 à INFO-070 — Bases de données.** Recherche par sujet avant dessin; les rendus et la revue visuelle sont consignés après le lot.

## Références consultées et portée

- [SQLite — official source tree and database engine implementation](https://github.com/sqlite/sqlite). Portée: concepts et implémentations représentés, pas une spécification universelle d’un langage, système ou service.
- [Morin, Open Data Structures — trees and indexing foundations](https://github.com/patmorin/ods). Portée: concepts et implémentations représentés, pas une spécification universelle d’un langage, système ou service.

## Fiches de recherche

### INFO-061 — Modèle relationnel
- **Fait retenu :** Une relation est un ensemble de tuples sur des attributs selon le modèle relationnel.
- **Limite :** SQL et les moteurs concrets ont des règles qui dépassent la représentation abstraite.
- **Repère visuel :** `lignes×cols` ; exemple de compréhension : «Étudiant(id, nom, filière) : lignes × colonnes». Ce repère bref est inscrit dans le SVG.

### INFO-062 — Clés et références
- **Fait retenu :** Les contraintes d’intégrité référentielle peuvent empêcher des références orphelines.
- **Limite :** Nullabilité, unicité et actions de suppression dépendent du schéma et du moteur.
- **Repère visuel :** `PK(id)` ; exemple de compréhension : «PRIMARY KEY(id) : unique et non NULL». Ce repère bref est inscrit dans le SVG.

### INFO-063 — Sélection et projection
- **Fait retenu :** Sélection et projection sont des opérations de l’algèbre relationnelle.
- **Limite :** SQL ajoute ordre, null, agrégations et sémantiques propres à son dialecte.
- **Repère visuel :** `WHERE≥10` ; exemple de compréhension : «SELECT nom WHERE note ≥ 10». Ce repère bref est inscrit dans le SVG.

### INFO-064 — Jointure
- **Fait retenu :** Une jointure relie des lignes selon un prédicat défini.
- **Limite :** Valeurs nulles, doublons et types de jointure affectent le résultat.
- **Repère visuel :** `JOIN ON id` ; exemple de compréhension : «A JOIN B ON A.id = B.id». Ce repère bref est inscrit dans le SVG.

### INFO-065 — Index de base de données
- **Fait retenu :** Les index accélèrent certaines lectures selon le plan choisi et la distribution des données.
- **Limite :** Ils occupent de l’espace et ajoutent du travail aux écritures.
- **Repère visuel :** `index B-tree` ; exemple de compréhension : «clé 27 → B-tree → page de données». Ce repère bref est inscrit dans le SVG.

### INFO-066 — Arbre B
- **Fait retenu :** Les arbres B gardent les feuilles à profondeur équilibrée sous des règles de division et fusion.
- **Limite :** Paramètres de fanout et variantes diffèrent entre implémentations.
- **Repère visuel :** `multi-clés` ; exemple de compréhension : «racine [20|40] → pages enfants». Ce repère bref est inscrit dans le SVG.

### INFO-067 — Transaction
- **Fait retenu :** ACID désigne quatre propriétés visées par des systèmes transactionnels.
- **Limite :** Les niveaux d’isolation et garanties pratiques doivent être lus dans la documentation du moteur.
- **Repère visuel :** `ACID txn` ; exemple de compréhension : «BEGIN → écritures → COMMIT ou ROLLBACK». Ce repère bref est inscrit dans le SVG.

### INFO-068 — Normalisation relationnelle
- **Fait retenu :** La normalisation s’appuie sur des clés et dépendances fonctionnelles.
- **Limite :** Une décomposition doit préserver les informations utiles; les choix applicatifs varient.
- **Repère visuel :** `décomposer` ; exemple de compréhension : «Client(id, ville) → tables Client + Ville». Ce repère bref est inscrit dans le SVG.

### INFO-069 — Base orientée documents
- **Fait retenu :** Les bases documents modélisent des enregistrements structurés avec leurs propres règles d’indexation.
- **Limite :** Schéma, cohérence et transactions varient selon le moteur.
- **Repère visuel :** `JSON doc` ; exemple de compréhension : «{"id":7,"tags":["a","b"]} (document)». Ce repère bref est inscrit dans le SVG.

### INFO-070 — Magasin clé-valeur
- **Fait retenu :** La paire clé-valeur est une interface de stockage simple présente dans de nombreux systèmes.
- **Limite :** Expiration, cohérence et persistance sont propres au produit et à sa configuration.
- **Repère visuel :** `clé→valeur` ; exemple de compréhension : «"theme" → "cyan" (clé → valeur)». Ce repère bref est inscrit dans le SVG.

## Revue visuelle individuelle et contrôles

Les dix vignettes INFO-061 à INFO-070 ont été réexaminées séparément après le retour signalant un rendu trop générique. Chaque SVG porte maintenant un repère central propre au sujet; l’exemple associé ci-dessus a été vérifié contre son concept. Les vues ont été rendues par Chromium et examinées une par une.

Le lot passe la validation structurelle globale et l’audit du contraste et du relief à 390 px. Les rapports gardent, pour chaque fiche, son fait, sa limite, son repère et son exemple concret.
