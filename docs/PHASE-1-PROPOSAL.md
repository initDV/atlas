# Phase 1 — méthode et style proposés

**Décisions déjà validées par Rak :** format SVG autonome à animation intégrée, organisation avec un JSON par SVG et un manifeste par domaine, vérifications automatiques puis revue visuelle individuelle.

**Style : pas encore validé.** Rak évaluera le style sur le pilote de 10 hologrammes. Aucun dessin de production ne sera fait avant ce pilote.

## 1. Résultats des recherches

- SVG peut fournir un titre et une description accessibles avec `<title>` et `<desc>`. [1](https://developer.mozilla.org/en-US/docs/Web/SVG/Guides/SVG_in_HTML) [2](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/title) [3](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/desc)
- Les formes d'animation SVG et CSS permettent d'animer un trajet ou une transformation sans ressource externe. [4](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/animateMotion) [5](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/animateTransform)
- Une galerie web peut afficher l'animation ou une copie fixe tout en conservant un SVG autonome.
- GitHub Pages accepte la publication par GitHub Actions, utilisée pour la page d'attente du dépôt. [6](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages)

## 2. Style et projection proposés — à juger sur le pilote

### Volume et angle commun

Je propose une **projection isométrique à angle fixe** pour toute la collection : axe vertical droit, deux axes horizontaux inclinés à +30° et −30°, mêmes échelles apparentes pour les trois axes. Les lignes parallèles restent parallèles : c'est une projection axonométrique, pas une perspective photographique à points de fuite. Elle convient aux schémas SVG, se construit avec des chemins légers et maintient le même angle de caméra entre les sujets.

Chaque volume aurait des faces distinctes (face avant, dessus, côté), un contour et une ombre légère, ainsi que des couches séparées en profondeur. Des dégradés SVG internes peuvent suggérer lumière et ombre; les arêtes et silhouettes doivent porter l'essentiel du relief, afin que le dessin reste lisible en image fixe. Aucun cadre holographique ne sera inclus : Lectura le dessine.

Les animations proposées restent modestes : circulation sur des chemins situés dans plusieurs plans, parallaxe faible entre couches, ou pivot léger d'un élément. Le mouvement ne doit ni cacher la forme ni la couper.

### Base de dessin et adaptation

- `viewBox="0 0 480 480"` est une **base de coordonnées**, pas une taille d'affichage.
- Les attributs `width` et `height` fixes sont absents de l'élément racine. Le SVG a un fond transparent et `preserveAspectRatio="xMidYMid meet"` pour préserver les proportions sans découpe.
- Le contenu important reste dans une marge centrale de sécurité proposée de 8 % de chaque côté. Les lignes d'animation et les rotations doivent également rester à l'intérieur.
- L'application fournit les dimensions d'affichage et le cadre; le SVG ne dessine pas ce cadre.

**Limite géométrique à ne pas masquer :** un carré affiché dans un rectangle non carré ne peut pas, à lui seul, remplir toute la surface sans soit laisser de l'espace, soit être coupé, soit être déformé. `meet` évite la découpe et la déformation, mais peut laisser une zone transparente dans un conteneur plus large ou plus haut. Pour garantir « aucune bande vide et aucune découpe », le conteneur de Lectura doit adapter la taille et le placement du SVG à la zone disponible, ou son rapport largeur/hauteur doit correspondre au contenu. Le code et les dimensions de la zone terminal de Lectura ne sont pas dans ce dépôt; le rendu réel sur téléphone et ordinateur n'a donc pas pu être vérifié ici. La galerie testera plusieurs rapports d'affichage, mais ne remplacera pas une vérification dans Lectura.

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
    topics.json                # liste validée des sujets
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

1. XML valide, racine SVG, `viewBox` carré, absence de taille fixe à la racine et préservation des proportions.
2. Taille strictement inférieure à 15 360 octets, fond transparent, références uniquement internes, aucun script ni ressource externe.
3. IDs SVG internes et IDs d'hologramme uniques.
4. JSON complet, fichiers associés et références de domaine valides; déclencheurs sans collision.
5. Convention de mouvement animée par défaut et arrêt pilotable par l'application.
6. Pack reproductible, taille et empreinte SHA-256 consignées.

Le contrôle automatique vérifiera la présence de `viewBox`, des dimensions adaptables et de l'espace de sécurité déclaré; il ne peut pas certifier à lui seul la perspective correcte, les limites réelles d'une géométrie complexe ni un bon rendu dans Lectura. Ces points restent des contrôles visuels explicites.

### Revue visuelle individuelle

Pour chaque SVG, regarder l'animation puis l'image fixe sur la galerie et contrôler :

- le sujet est reconnaissable sans son et sa silhouette est spécifique;
- le volume est crédible : faces visibles, profondeur, lumière et ombre;
- le dessin respecte l'angle isométrique commun et n'est pas plat;
- le mouvement montre le fonctionnement et utilise la profondeur sans gêner;
- aucun élément important ne sort de la zone de sécurité et rien n'est coupé;
- l'apparence s'adapte aux aperçus téléphone et ordinateur sans déformation;
- le cadre est absent du SVG et reste réservé à Lectura.

Un échec à un de ces critères signifie que le dessin est refait avant présentation. Les 2–3 SVG employés pour les essais techniques de phase 2 seront des fixtures temporaires, non des hologrammes de la collection et non soumis à validation artistique.

## 6. État des décisions

- **Validés par Rak :** SVG animé intégré, un JSON par SVG, manifeste par domaine, validation automatique puis revue visuelle.
- **À évaluer sur le pilote de 10 :** palette, lueur, quantité de détail et style de volume. La projection isométrique à angle fixe ci-dessus est la proposition à juger.
- **À vérifier plus tard dans Lectura :** dimensions et rapport de la zone terminal, rendu sans bande ni découpe, commandes du réglage d'animation dans les moteurs de l'application.
- La limite de 15 360 octets reste proposée comme contrainte ferme pour les essais. Aucune donnée ne montre encore qu'elle empêche un dessin volumique compact; si les essais atteignent la limite, le rapport donnera les tailles mesurées avant toute proposition de hausse.
