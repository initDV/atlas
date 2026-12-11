# Rapport — phase 2 : outils

Date : 2026-12-11

## Où nous en sommes

- **Phase 0 : terminée.** La page d'attente a été fusionnée dans `main`, publiée et vérifiée.
- **Phase 1 : validée en partie.** Format, organisation et contrôle validés par Rak. Le style reste à juger sur le pilote de 10 hologrammes.
- **Phase 2 : terminée.** Les outils sont testés localement et par GitHub Actions.
- **Phase 3 : en attente.** Elle commence par la liste de 100 sujets du domaine processeur, puis le pilote de 10.

## Ce qui a été fait

1. `validate_atlas.py` contrôle XML, namespaces SVG, limite de 15 360 octets, viewBox carré 480 × 480, absence de largeur et hauteur fixes à la racine, transparence, marge de sécurité de 8 %, géométrie simple, références externes, événements/scripts, IDs et métadonnées. Il vérifie aussi que l'animation est active par défaut et peut être arrêtée avec la classe d'application `atlas-motion-off`.
2. `build_packs.py` assemble un ZIP autonome par domaine, de manière reproductible. Il écrit un index avec version, taille et SHA-256.
3. `build_gallery.py` génère une galerie autonome, avec le SVG animé et une copie fixe pour juger le tracé. Le bouton de la galerie active ou réduit les animations; le fichier de production reste animé par défaut.
4. Le workflow Pages a été étendu pour générer la galerie depuis les dossiers de domaines. Un workflow de vérification lance les tests et valide les contenus.
5. Trois enregistrements SVG temporaires ont servi aux tests de bout en bout : validation, ZIP, index et galerie. Ce sont des fixtures techniques, pas des hologrammes, pas des dessins de production et pas des propositions de style.

## Résultats des tests

- Tests unitaires : **5 réussis**.
- GitHub Actions : **réussi**, [exécution de vérification](https://github.com/initDV/atlas/actions/runs/48785450460).
- Validation des dossiers de production : **0 hologramme contrôlé**, car aucun hologramme de production n'existe encore.
- Assemblage réel de packs de production : **0 pack** pour la même raison. L'assemblage et le SHA-256 ont été testés sur les trois fixtures temporaires; les deux générations produisent la même empreinte.
- Aucun paquet ou outil externe n'a été installé.
- Dessins de production créés : **0**. Dessins refaits : **0**.

## Format, adaptation et affichage dans Lectura

La règle intégrée est : viewBox carré servant de coordonnées, pas de taille d'affichage; pas de `width` ou `height` fixe à la racine; fond transparent; proportions préservées sans découpe; dessin dans une marge centrale. L'application fournit la taille et le cadre. Le réglage de mouvement doit appartenir à Lectura; l'animation du SVG reste active par défaut et la classe `atlas-motion-off` fournit le contrôle technique.

**Je ne peux pas confirmer le rendu réel dans la zone terminal de Lectura**, car son code et les dimensions de cette zone ne sont pas dans ce dépôt et je ne l'ai pas modifiée. Il y a aussi une contrainte géométrique : un carré dans un rectangle non carré ne peut pas remplir le rectangle sans espace transparent, découpe ou déformation. Pour ne rien couper ni déformer, Lectura devra adapter le conteneur au carré ou placer l'illustration dans la zone disponible en préservant son rapport. Le fond transparent révélera alors le terminal, mais certaines marges de l'illustration peuvent rester sans trait.

Je ne recommande pas encore de remplacer le repère carré par un viewBox paysage : le rapport réel de la zone n'est pas connu. Une fois ses dimensions ou une capture disponibles, le rapport d'aspect pourra être mesuré. Si la zone est durablement large, un viewBox paysage correspondant mieux à cette zone sera plus efficace qu'un carré, mais ce serait une décision de format à valider avant les dessins de production.

## Projection 3D proposée

Pour garder un angle de vue commun, je propose une projection isométrique fixe : axe vertical droit, deux axes horizontaux à +30° et −30°, échelle identique sur les axes. Les faces, ombres, lumières et couches de profondeur porteront le volume; l'animation pourra déplacer un signal entre les plans ou créer une parallaxe légère.

C'est une proposition à juger sur le pilote, pas une validation du style. Aucun format supérieur à 15 360 octets n'est proposé : les fixtures techniques ne permettent pas de juger le poids d'un dessin 3D détaillé. Le pilote mesurera les tailles réelles; si la limite gêne la qualité, je présenterai les mesures avant toute modification.

## Limites des contrôles automatiques

Le validateur contrôle les géométries simples et des commandes de chemins courantes en coordonnées absolues. Les marges d'animation complexes, les rotations CSS et l'impression de volume restent à vérifier à l'œil dans la galerie. Les tests automatiques ne certifient pas qu'un dessin est original, exact ou visuellement 3D. Tout hologramme plat, coupé ou mal adapté doit être refait avant présentation.

## Liens

- [Galerie publiée — page d'attente actuelle](https://initdv.github.io/atlas/)
- [État d'avancement](../STATUS.md)
- [Feuille de route](../ROADMAP.md)
- [Proposition de style et de méthode](../PHASE-1-PROPOSAL.md)
- [Validateur](../../tooling/validate_atlas.py)
- [Assemblage des packs](../../tooling/build_packs.py)
- [Générateur de galerie](../../tooling/build_gallery.py)
- [Tests automatisés](../../tests/test_tooling.py)
- [Workflow de vérification](../../.github/workflows/validate.yml)
- [Workflow GitHub Pages](../../.github/workflows/pages.yml)

## Ce qui reste à faire

- Confirmer ultérieurement, à partir des dimensions ou d'une capture, comment la zone terminal de Lectura affiche un carré en paysage sur téléphone et ordinateur.
- Présenter la liste de 100 sujets processeur en phase 3.
- Produire le pilote de 10 seulement après validation de la liste; Rak jugera alors la projection et le style.
- Ne pas commencer les autres lots avant validation du pilote.
