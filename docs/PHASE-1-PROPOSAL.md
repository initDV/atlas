# Phase 1 — proposition de méthode et de style

**Statut : proposition à valider par Rak.** Aucun hologramme n'a été dessiné. Rien dans cette proposition ne vaut validation définitive.

## 1. Résultats des recherches

- Les SVG peuvent porter leur nom et leur description accessibles avec `<title>` et `<desc>`. Une description courte et une description plus longue améliorent la compréhension par les lecteurs d'écran. [1](https://developer.mozilla.org/en-US/docs/Web/SVG/Guides/SVG_in_HTML) [2](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/title) [3](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/desc)
- SVG dispose de formes d'animation natives comme le déplacement le long d'un tracé et les transformations. Elles permettent d'animer une pièce ou un trajet de données sans image ni script externe. [4](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/animateMotion) [5](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/animateTransform)
- Les préférences de réduction des mouvements doivent être prises en compte. MDN recommande de réduire ou retirer les mouvements non essentiels lorsque le système de l'utilisateur le demande. [6](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Media_queries/Using_for_accessibility)
- GitHub Pages accepte une publication par GitHub Actions avec un artefact statique et des permissions limitées à la publication. Le workflow adapté est préparé dans le dépôt. [7](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages) [8](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site)

## 2. Style visuel commun proposé

### Aspect

- Une illustration technique originale, sur fond transparent, lisible sur fond sombre dans Lectura.
- Un tracé lumineux net, inspiré d'un schéma d'oscilloscope ou d'une projection technique, mais sans décor de grille qui détourne l'attention.
- Palette commune : cyan clair pour les contours et chemins principaux, bleu pour les pièces secondaires, ambre pour les flux ou états actifs, rouge réservé à la chaleur, à l'erreur ou au danger. Les couleurs restent identiques dans leur sens d'un hologramme à l'autre.
- Traits arrondis, détails simplifiés pour la petite taille, contours principaux sensiblement plus épais que les traits secondaires. Pas de texte décoratif, de carte-titre rectangulaire ou de mot utilisé à la place du dessin.
- Une lueur discrète seulement si elle ne brouille pas la forme. Pas de flou obligatoire : la pièce doit rester claire en image fixe.

### Format et animation proposés

- `viewBox` carré `0 0 480 480`, sans largeur/hauteur imposée, pour que l'intégrateur choisisse la taille.
- Un SVG autonome par hologramme, inférieur à **15 360 octets** (15 Kio), sans polices, images, scripts ni autres ressources externes.
- Animation en CSS intégrée au SVG, avec `prefers-reduced-motion` pour figer les mouvements non essentiels. Durées calmes, sans clignotement rapide.
- Chaque animation doit montrer le phénomène qui définit son sujet : par exemple le trajet d'une instruction, une ligne de données, un cycle mécanique ou une montée de chaleur. Une simple pulsation générique ne compte pas.
- Une image fixe doit rester compréhensible lorsque l'animation est arrêtée ou lorsque l'utilisateur préfère moins de mouvement.

Les effets visuels et l'animation ne sont pas encore gravés dans le marbre. La phase 2 devra vérifier le rendu d'un même SVG animé et figé dans la galerie web. La future intégration native à Lectura n'est pas incluse dans cette validation.

## 3. Organisation des fichiers proposée

```text
catalog/
  domains.json                 # les 100 domaines et leur ordre stable
domains/
  001-processeur/
    topics.json                # liste validée des sujets du domaine
    manifest.json              # index versionné du pack et de ses hologrammes
    holograms/
      cpu-001-vue-ensemble.svg
      cpu-001-vue-ensemble.json
tooling/                        # scripts autonomes, sans dépendances ajoutées
gallery/                        # site statique et fiches de prévisualisation
.github/workflows/              # validation et publication Pages/Releases
docs/                           # décisions, rapports et feuille de route
```

Les exemples de noms indiquent seulement la proposition de rangement ; aucun identifiant de contenu n'est encore attribué. Chaque hologramme garde son fichier SVG et un petit fichier JSON compagnon. Le manifeste de domaine les rassemble pour construire la galerie et le pack hors ligne. Les packs générés ne sont pas conservés dans le dépôt : ils sont joints aux Releases.

## 4. Informations de chaque hologramme proposées

Le JSON compagnon contiendrait exactement les données utiles à l'application et à la galerie :

- `id` : identifiant stable et unique, jamais réutilisé ;
- `title_fr` : titre court en français ;
- `domain_id` : identifiant du domaine ;
- `description_fr` : phrase concise qui explique ce que le dessin représente ;
- `triggers` : liste de mots ou expressions précis, avec variantes réellement prononcées, par exemple « processeur » et « CPU » ;
- `svg` : nom du fichier associé.

Le manifeste ajouterait la version du pack, l'identifiant du domaine, la liste des hologrammes et leurs empreintes. Pour éviter des déclenchements trop larges, les expressions seraient comparées comme des mots ou expressions complètes, sans correspondance à l'intérieur d'un mot. Les collisions de déclencheurs entre hologrammes seraient signalées pour arbitrage, plutôt que résolues automatiquement.

## 5. Méthode de vérification proposée

### Contrôles automatiques

1. Lire chaque SVG comme XML et confirmer sa structure SVG.
2. Refuser un fichier qui atteint ou dépasse 15 360 octets.
3. Refuser script, événement HTML, `foreignObject`, police intégrée et toute ressource ou référence externe ; seules les références internes au même SVG sont admises.
4. Vérifier l'unicité des identifiants SVG internes, des identifiants d'hologramme et des noms de fichiers.
5. Vérifier les champs requis, les liens JSON/SVG, les références de domaine et les collisions de déclencheurs.
6. Construire le pack de manière reproductible, puis calculer sa taille et son SHA-256 pour l'index général.

### Revue humaine obligatoire

Pour chaque hologramme, regarder successivement l'animation et l'image fixe sur la galerie, puis cocher une fiche :

- dessin reconnaissable sans le son et directement lié au sujet ;
- forme et fonctionnement représentés correctement ;
- composition propre à ce sujet, et non un gabarit dont seul le titre change ;
- mouvement qui explique le phénomène, sans simple pulsation décorative ;
- traits et détails encore lisibles sur téléphone ;
- aucune ressource externe, aucun texte nécessaire pour comprendre l'image.

Un échec à l'un de ces points signifie que le dessin est refait avant présentation. Les contrôles automatiques seuls ne peuvent pas certifier l'originalité, la justesse pédagogique ou la qualité du mouvement.

## 6. Décisions demandées

Merci de valider ou corriger ces quatre éléments avant la phase 2 :

1. l'aspect technique cyan/bleu avec ambre et rouge réservés à des rôles précis ;
2. le format carré 480 × 480, fond transparent et animation intégrée au SVG ;
3. l'organisation proposée, avec un JSON compagnon par SVG et un manifeste par domaine ;
4. les contrôles automatiques et la fiche de revue visuelle individuelle.

Après validation, la phase 2 mettra ces conventions à l'épreuve sur seulement 2 ou 3 hologrammes d'essai, avant tout lot de production.
