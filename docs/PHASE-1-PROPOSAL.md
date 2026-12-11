# Phase 1 — méthode et style proposés

> Document historique : le plafond proposé de 15 360 octets a été remplacé le 2026-12-11 par un plafond strict de 200 000 octets par SVG. Voir l'état courant et le rapport de refonte.

**Décisions déjà validées par Rak :** format SVG autonome à animation intégrée, organisation avec un JSON par SVG et un manifeste par domaine, vérifications automatiques puis revue visuelle individuelle.

**Style : à évaluer.** Rak évaluera palette, volume, lisibilité et mouvement sur les 16 visuels du pilote; les 6 variantes comparent les projections.

## 1. Résultats des recherches

- SVG peut fournir un titre et une description accessibles avec `<title>` et `<desc>`. [1](https://developer.mozilla.org/en-US/docs/Web/SVG/Guides/SVG_in_HTML) [2](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/title) [3](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/desc)
- Les formes d'animation SVG et CSS permettent d'animer un trajet ou une transformation sans ressource externe. [4](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/animateMotion) [5](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/animateTransform)
- Une galerie web peut afficher l'animation ou une copie fixe tout en conservant un SVG autonome.
- GitHub Pages accepte la publication par GitHub Actions, utilisée pour la page d'attente du dépôt. [6](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages)

## 2. Style et projection proposés — à juger sur le pilote

### Volume et angle commun

Le style n'est pas encore choisi. Pour comparer objectivement les deux méthodes, le pilote contiendra trois mêmes sujets chacun en deux versions : une **projection isométrique** et une **perspective à point de fuite léger**. Les formes, couleurs, cadrage et mouvement resteront identiques entre les deux versions; seule la projection changera. Rak choisira ensuite l'angle commun de la collection.

En isométrique, l'axe vertical reste droit et les deux axes horizontaux sont inclinés à +30° et −30°; les lignes parallèles restent parallèles et les objets lointains gardent leur échelle. En perspective, les lignes de profondeur convergent vers un point de fuite commun et les éléments éloignés sont un peu plus petits. Chaque volume doit montrer face, dessus et côté, avec lumière, ombre et plans superposés. Aucun cadre holographique ne sera inclus : Lectura le dessine.

Les animations peuvent faire circuler un signal entre les plans, créer une parallaxe faible ou pivoter légèrement une pièce. Le mouvement doit renforcer la profondeur, sans masquer la forme ni la couper.

### Base de dessin et adaptation

- Après lecture autorisée du code de Lectura, Rak a validé pour le pilote `viewBox="0 0 480 300"` (16:10), comme base de coordonnées, pas comme taille d'affichage.
- Les attributs `width` et `height` fixes sont absents de l'élément racine. Le SVG garde un fond transparent et `preserveAspectRatio="xMidYMid meet"` pour préserver les proportions sans découpe.
- Marge de sécurité validée : au moins 8 % de chaque bord, soit x=38,4–441,6 et y=24–276 pour le viewBox 480 × 300. Les formes importantes et leur mouvement restent dans cette zone.
- L'application fournit les dimensions d'affichage et le cadre; le SVG ne dessine pas ce cadre.

**Résultat de l'inspection de Lectura :** sa PWA redimensionne l'Atlas en fonction de la scène et des réglages; la zone peut aller d'environ 1,6:1 à plus de 2:1 dans des exemples paysage, tandis que l'export Android paysage a une zone d'environ 1,17:1. Le rendu actuel utilise un repère interne 420 × 332 et `min(largeur, hauteur)`, donc il évite la découpe et la déformation mais peut laisser de la transparence autour du dessin.

**Limite géométrique :** aucun viewBox fixe ne peut remplir sans marge des conteneurs de rapports 1,17 à plus de 2:1, tout en gardant les proportions et sans découpe. La proposition 16:10 est un compromis paysage; les marges transparentes restent possibles si le conteneur est plus étroit ou plus large. Pour garantir zéro espace dans toutes les dimensions, Lectura devrait adapter le rapport de son emplacement au viewBox. Aucun code de Lectura n'a été modifié. Les sources et calculs sont dans le [rapport de proposition phase 3](reports/PHASE-3-PROPOSAL.md).

### Animation et réglage de Lectura

Les SVG sont animés par défaut, sans désactivation automatique selon le réglage système « réduire les animations ». L'application aura son propre réglage et pourra demander l'arrêt des animations en appliquant la classe `atlas-motion-off` à la racine du SVG rendu en ligne. Les formes animées porteront la classe `atlas-motion`; la feuille de style autonome du SVG définira son état par défaut animé et l'état fixe sous `.atlas-motion-off .atlas-motion`.

Cette convention permet à Lectura de contrôler le mouvement sans modifier les fichiers du pack. Le rendu doit être intégré comme SVG manipulable par l'application, pas seulement comme une image `img` opaque. Le comportement exact dans le futur moteur Android, puis Linux et Windows, sera testé durant la phase d'intégration, qui reste hors périmètre sans ordre explicite.

## 3. Organisation de fichiers proposée

```text
catalog/
  domains.json
  packs-index.json             # généré lors de l'assemblage
domains/
  001-processeur/
    sujets.md                  # liste proposée puis validée des sujets
    manifest.json              # version et liste des SVG/JSON
    holograms/
      cpu-001-vue-ensemble.svg
      cpu-001-vue-ensemble.json
tooling/                        # scripts sans dépendance ajoutée
tests/                          # tests et fixtures temporaires
gallery/                        # site statique et prévisualisations
.github/workflows/              # tests et publication Pages/Releases
docs/                           # décisions, rapports et feuille de route
```

Les exemples de noms ne sont pas encore des sujets approuvés. Chaque hologramme garde son SVG et un JSON compagnon; le manifeste du domaine les rassemble. Les packs générés sont destinés aux Releases, pas au dépôt source.

## 4. Métadonnées

Le JSON compagnon contient les champs `id`, `title_fr`, `domain_id`, `description_fr`, `triggers` et `svg`. Les déclencheurs sont des mots ou expressions précis, incluant les variantes réellement prononcées. La correspondance se fait sur des expressions complètes, pas au milieu d'un autre mot. Les collisions entre hologrammes sont signalées, pas réglées silencieusement.

Le manifeste contient le domaine, la version du pack et les références aux fichiers. L'index général du pack contiendra version, taille et SHA-256.

## 5. Vérifications proposées

### Automatiques

1. XML valide, racine SVG, viewBox `0 0 480 300`, absence de taille fixe à la racine et préservation des proportions. Le validateur Atlas est adapté, testé en local et fusionné dans `main` après succès d'Actions.
2. **Règle historique remplacée :** taille strictement inférieure à 200 000 octets, fond transparent, références uniquement internes, aucun script ni ressource externe.
3. IDs SVG internes et IDs d'hologramme uniques.
4. JSON complet, fichiers associés et références de domaine valides; déclencheurs sans collision.
5. Convention de mouvement animée par défaut et arrêt pilotable par l'application.
6. Pack reproductible, taille et empreinte SHA-256 consignées.

Le contrôle automatique vérifiera la présence de `viewBox`, des dimensions adaptables et de l'espace de sécurité déclaré; il ne peut pas certifier à lui seul la perspective correcte, les limites réelles d'une géométrie complexe ni un bon rendu dans Lectura. Ces points restent des contrôles visuels explicites.

### Revue visuelle individuelle

Pour chaque SVG, regarder l'animation puis l'image fixe sur la galerie et contrôler :

- le sujet est reconnaissable sans son et sa silhouette est spécifique;
- le volume est crédible : faces visibles, profondeur, lumière et ombre;
- le dessin respecte la projection retenue (isométrique ou perspective à un point de fuite léger) et n'est pas plat;
- le mouvement montre le fonctionnement et utilise la profondeur sans gêner;
- aucun élément important ne sort de la zone de sécurité et rien n'est coupé;
- l'apparence s'adapte aux aperçus téléphone et ordinateur sans déformation;
- le cadre est absent du SVG et reste réservé à Lectura.

Un échec à un de ces critères signifie que le dessin est refait avant présentation. Les 2–3 SVG employés pour les essais techniques de phase 2 seront des fixtures temporaires, non des hologrammes de la collection et non soumis à validation artistique.

## 6. État des décisions

- **Validés par Rak :** SVG animé intégré, un JSON par SVG, manifeste par domaine, validation automatique puis revue visuelle.
- **À évaluer avec Rak :** palette, lueur, détail, volume et choix entre isométrique et perspective à point de fuite léger. Le pilote contient 10 sujets ordinaires et 3 comparaisons × 2 projections, soit 16 visuels.
- **Validés par Rak :** le viewBox 16:10 de 480 × 300, la marge de sécurité de 8 %, les sujets de comparaison CPU-002/025/035 et leurs deux projections. Le validateur est fusionné dans Atlas; les 16 visuels ont été créés. Lectura reste intacte.
- **Constaté dans Lectura :** la zone terminal change de rapport selon le viewport et les réglages; elle n'a pas un rapport universel. Les calculs sont détaillés dans le rapport de proposition phase 3.
- Cette décision est archivée et supersédée : la demande de refonte du 2026-12-11 fixe le plafond strict à 200 000 octets par SVG; les anciennes mesures restent seulement des résultats historiques.
