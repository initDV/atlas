# Domaine 003 — Recherche et conception du lot 01

**Lot : INFO-001 à INFO-010 — Données et représentations.** Recherche par sujet avant dessin; les rendus et la revue visuelle sont consignés après le lot.

## Références consultées et portée

- [Python documentation, floating-point tutorial — binary fraction approximation and representational limits](https://github.com/python/cpython/blob/main/Doc/tutorial/floatingpoint.rst). Portée: concepts et implémentations représentés, pas une spécification universelle d’un langage, système ou service.
- [Python documentation, Unicode guide — code points, characters, UTF encodings and byte sequences](https://github.com/python/cpython/blob/main/Doc/howto/unicode.rst). Portée: concepts et implémentations représentés, pas une spécification universelle d’un langage, système ou service.
- [Python documentation, struct module — packed fields, byte order and alignment are format/platform choices](https://github.com/python/cpython/blob/main/Doc/library/struct.rst). Portée: concepts et implémentations représentés, pas une spécification universelle d’un langage, système ou service.
- [Allen Downey, Think Python 3e — programming concepts and examples](https://github.com/AllenDowney/ThinkPython). Portée: concepts et implémentations représentés, pas une spécification universelle d’un langage, système ou service.
- [OSSU Computer Science curriculum — foundational CS subject map](https://github.com/ossu/computer-science). Portée: concepts et implémentations représentés, pas une spécification universelle d’un langage, système ou service.

## Fiches de recherche

### INFO-001 — Bits et octets
- **Fait retenu :** L’octet de huit bits est l’unité courante, mais certains protocoles et formats définissent leurs unités explicitement.
- **Limite :** Un regroupement en octet ne dit ni le sens du champ ni l’ordre de transmission.
- **Repère visuel :** `0x5A` ; exemple de compréhension : «0101 1010 = 0x5A (8 bits)». Ce repère bref est inscrit dans le SVG.

### INFO-002 — Binaire et hexadécimal
- **Fait retenu :** Chaque chiffre hexadécimal représente exactement quatre bits; le sens d’une chaîne dépend de sa largeur et de son contexte.
- **Limite :** La notation seule ne précise ni la taille d’un entier ni son signe.
- **Repère visuel :** `AC₁₆` ; exemple de compréhension : «1010 1100₂ → AC₁₆ (groupes de 4)». Ce repère bref est inscrit dans le SVG.

### INFO-003 — Entiers signés
- **Fait retenu :** En complément à deux, l’inversion des bits suivie de l’ajout de un donne l’opposé dans une largeur fixée.
- **Limite :** La largeur, les dépassements et les conversions sont propres au langage ou au format.
- **Repère visuel :** `−5 → FB` ; exemple de compréhension : «−5 → 11111011 (complément à deux, 8 bits)». Ce repère bref est inscrit dans le SVG.

### INFO-004 — Nombres flottants
- **Fait retenu :** Le format binaire IEEE 754 distingue ces champs et prévoit des valeurs particulières comme zéro signé, infini et NaN.
- **Limite :** La plupart des fractions décimales ne sont pas représentées exactement; le dessin ne promet pas une précision donnée.
- **Repère visuel :** `s|exp|frac` ; exemple de compréhension : «signe | exposant | fraction». Ce repère bref est inscrit dans le SVG.

### INFO-005 — Unicode et caractères
- **Fait retenu :** Unicode distingue le répertoire de caractères de ses formes d’encodage comme UTF-8.
- **Limite :** Un point de code n’est pas toujours un graphème visible unique; les séquences combinées existent.
- **Repère visuel :** `C3 A9` ; exemple de compréhension : «é → U+00E9 → C3 A9 en UTF-8». Ce repère bref est inscrit dans le SVG.

### INFO-006 — Valeurs booléennes
- **Fait retenu :** La logique booléenne opère sur deux valeurs abstraites; une représentation mémoire concrète n’est pas imposée par cette abstraction.
- **Limite :** Ne pas confondre valeurs logiques, bits physiques et conventions d’un langage.
- **Repère visuel :** `F ≠ V` ; exemple de compréhension : «faux ≠ vrai (deux valeurs abstraites)». Ce repère bref est inscrit dans le SVG.

### INFO-007 — Opérateurs logiques
- **Fait retenu :** Les tables de vérité définissent les résultats logiques indépendamment de leur réalisation matérielle.
- **Limite :** Les symboles choisis pour vrai/faux et la précédence dépendent du contexte.
- **Repère visuel :** `A ∧ ¬B` ; exemple de compréhension : «A ET NON B → table de vérité». Ce repère bref est inscrit dans le SVG.

### INFO-008 — Compression sans perte
- **Fait retenu :** Un codage sans perte permet une reconstruction exacte lorsque le format et les paramètres de décodage sont conservés.
- **Limite :** Le gain dépend des données et de l’algorithme; toutes les entrées ne se compressent pas.
- **Repère visuel :** `5A 3B` ; exemple de compréhension : «AAAAABBB → 5A 3B → AAAAABBB». Ce repère bref est inscrit dans le SVG.

### INFO-009 — Somme de contrôle
- **Fait retenu :** Une fonction de hachage cryptographique vise aussi une résistance aux collisions, contrairement à une simple somme de contrôle.
- **Limite :** Un résumé n’est pas une preuve d’authenticité et une empreinte courte peut entrer en collision.
- **Repère visuel :** `CRC` ; exemple de compréhension : «CRC(données) compare deux empreintes». Ce repère bref est inscrit dans le SVG.

### INFO-010 — Sérialisation
- **Fait retenu :** Le format doit définir types, délimiteurs, version et traitement des valeurs manquantes pour permettre une reconstruction fiable.
- **Limite :** Un format de sérialisation n’est pas sûr par défaut pour des données non fiables.
- **Repère visuel :** `JSON` ; exemple de compréhension : «objet → JSON/flux → objet relu». Ce repère bref est inscrit dans le SVG.

## Revue visuelle individuelle et contrôles

Les dix vignettes INFO-001 à INFO-010 ont été réexaminées séparément après le retour signalant un rendu trop générique. Chaque SVG porte maintenant un repère central propre au sujet; l’exemple associé ci-dessus a été vérifié contre son concept. Les vues ont été rendues par Chromium et examinées une par une.

Le lot passe la validation structurelle globale et l’audit du contraste et du relief à 390 px. Les rapports gardent, pour chaque fiche, son fait, sa limite, son repère et son exemple concret.
