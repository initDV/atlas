# Domaine 003 — Recherche et conception du lot 10

**Lot : INFO-091 à INFO-100 — Apprentissage automatique et données.** Recherche par sujet avant dessin; les rendus et la revue visuelle sont consignés après le lot.

## Références consultées et portée

- [Microsoft ML for Beginners — curriculum in classic machine-learning concepts](https://github.com/microsoft/ML-For-Beginners). Portée: concepts et implémentations représentés, pas une spécification universelle d’un langage, système ou service.
- [OSSU Computer Science curriculum — data, statistics and machine-learning context](https://github.com/ossu/computer-science). Portée: concepts et implémentations représentés, pas une spécification universelle d’un langage, système ou service.

## Fiches de recherche

### INFO-091 — Entraînement et test
- **Fait retenu :** Séparer les données de test de l’entraînement aide à mesurer la généralisation.
- **Limite :** Fuite de données, répartition non représentative et dépendances temporelles biaisent l’évaluation.
- **Repère visuel :** `70/15/15` ; exemple de compréhension : «train 70% | validation 15% | test 15%». Ce repère bref est inscrit dans le SVG.

### INFO-092 — Variables et cible
- **Fait retenu :** L’apprentissage supervisé relie des variables descriptives à une cible connue pendant l’entraînement.
- **Limite :** Le choix des variables peut introduire biais, fuite ou information indisponible en production.
- **Repère visuel :** `x→modèle` ; exemple de compréhension : «x = [âge, revenu, …] → modèle». Ce repère bref est inscrit dans le SVG.

### INFO-093 — Régression
- **Fait retenu :** La régression prédit une cible numérique sous un modèle et des hypothèses choisis.
- **Limite :** Une relation ajustée n’établit pas une causalité et extrapoler peut échouer.
- **Repère visuel :** `y=wx+b` ; exemple de compréhension : «nuage de points + droite y = wx + b». Ce repère bref est inscrit dans le SVG.

### INFO-094 — Classification
- **Fait retenu :** La classification prédit des catégories définies à partir de caractéristiques.
- **Limite :** La frontière et les performances dépendent des données, du modèle et du seuil.
- **Repère visuel :** `frontière` ; exemple de compréhension : «frontière sépare classe A / classe B». Ce repère bref est inscrit dans le SVG.

### INFO-095 — Arbre de décision
- **Fait retenu :** Un arbre de décision représente une suite de règles de séparation conditionnelles.
- **Limite :** Les critères, profondeur et élagage influent sur le résultat et le surapprentissage.
- **Repère visuel :** `x<3 ?` ; exemple de compréhension : «x < 3 ? → feuille gauche / feuille droite». Ce repère bref est inscrit dans le SVG.

### INFO-096 — Réseau de neurones
- **Fait retenu :** Un réseau neuronal calcule des transformations paramétrées organisées en couches.
- **Limite :** Architecture, fonction d’activation et paramètres ne sont pas universels.
- **Repère visuel :** `réseau` ; exemple de compréhension : «entrée → couche cachée → sortie». Ce repère bref est inscrit dans le SVG.

### INFO-097 — Descente de gradient
- **Fait retenu :** La méthode utilise un gradient et un pas de mise à jour pour ajuster les paramètres.
- **Limite :** Un pas mal choisi, une perte non convexe ou un gradient bruité changent la convergence.
- **Repère visuel :** `perte↓` ; exemple de compréhension : «descente : w₀ → w₁ → w₂, perte ↓». Ce repère bref est inscrit dans le SVG.

### INFO-098 — Surapprentissage
- **Fait retenu :** Un écart entre performances d’entraînement et d’évaluation peut signaler un surapprentissage.
- **Limite :** Le diagnostic dépend d’une validation sans fuite et de données représentatives.
- **Repère visuel :** `train/test` ; exemple de compréhension : «train loss ↓ ; test loss ↑». Ce repère bref est inscrit dans le SVG.

### INFO-099 — Matrice de confusion
- **Fait retenu :** La matrice de confusion présente les décomptes par couple de classe réelle et prédite.
- **Limite :** Précision, rappel et seuil sont des mesures distinctes; le choix dépend du contexte.
- **Repère visuel :** `VP FP FN VN` ; exemple de compréhension : «réel × prédit : VP, FP, FN, VN». Ce repère bref est inscrit dans le SVG.

### INFO-100 — Dérive et équité
- **Fait retenu :** La dérive de données et les écarts entre groupes exigent surveillance et analyse contextuelle.
- **Limite :** Une métrique seule ne définit pas l’équité; les données sensibles et la réglementation demandent un examen spécifique.
- **Repère visuel :** `groupes/temps` ; exemple de compréhension : «taux par groupe + dérive suivie dans le temps». Ce repère bref est inscrit dans le SVG.

## Revue visuelle individuelle et contrôles

Les dix vignettes INFO-091 à INFO-100 ont été réexaminées séparément après le retour signalant un rendu trop générique. Chaque SVG porte maintenant un repère central propre au sujet; l’exemple associé ci-dessus a été vérifié contre son concept. Les vues ont été rendues par Chromium et examinées une par une.

Le lot passe la validation structurelle globale et l’audit du contraste et du relief à 390 px. Les rapports gardent, pour chaque fiche, son fait, sa limite, son repère et son exemple concret.
