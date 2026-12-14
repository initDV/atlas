# Rapport historique — proposition des sujets processeur

Date : 2026-12-11

> Ce rapport décrit l'état avant approbation. Rak a depuis validé le viewBox 480 × 300, la marge de sécurité de 8 %, les variantes CPU-002/025/035 et la liste des 100 sujets sous réserve de revue finale. Voir le [rapport de revue](PHASE-3-REVIEW.md).

## État de la feuille de route

- **Phase 0 : terminée.** La page d'attente est publiée.
- **Phase 1 : format, organisation et contrôle validés; style à juger sur le pilote.** Une nouvelle recommandation de rapport d'aspect est présentée ci-dessous après lecture autorisée de Lectura.
- **Phase 2 : terminée et fusionnée dans `main` via la PR 2.** Les contrôles GitHub Actions et la publication Pages ont réussi.
- **Phase 3 : liste proposée; validation de Rak attendue.** Aucun dessin n'a été réalisé. Je m'arrête ici avant toute illustration.

## Liste des 100 sujets

La liste complète est enregistrée dans [`domains/001-processeur/sujets.md`](../../domains/001-processeur/sujets.md). Elle contient 10 familles de 10 sujets chacune, avec identifiants provisoires et un périmètre précis pour éviter les doublons.

Familles :

1. Anatomie, boîtier et fabrication.
2. Circuits et unités du cœur.
3. Cycle d'instruction et pipeline.
4. Caches et mémoire proche du CPU.
5. Multicœur, threads et système d'exploitation.
6. Jeux d'instructions et familles de processeurs.
7. Bus, carte mère et périphériques.
8. Horloge, performance et consommation.
9. Chaleur, refroidissement et installation.
10. Choix, diagnostic, sécurité et notions avancées.

Aucun des 100 sujets n'a été dessiné. La liste contient notamment x86/x64, ARM, RISC-V, Intel Core/Ryzen, Apple Silicon, Snapdragon, la hiérarchie L1/L2/L3, le pipeline, le refroidissement, le dépannage Linux, Spectre/Meltdown, Moore et les processeurs quantiques.

## Lecture autorisée de Lectura, sans modification

J'ai consulté en lecture seule le dépôt public `initDV/Lectura`, au commit [`04abfea`](https://github.com/initDV/Lectura/commit/04abfea49305c4681ddae8ca8f82fbfa5c595e88). Aucun fichier de Lectura n'a été modifié.

### Ce que montre le code

- Dans la PWA, la scène Atlas mesure sa taille réelle : largeur disponible, hauteur `clamp(320px, 55dvh, 720px)`. L'Atlas occupe par défaut 66 % de la largeur de la scène et presque toute sa hauteur, avec des marges; la largeur peut varier de 30 à 78 % et la hauteur de 28 à 100 %.
- Le personnage et la zone Atlas sont recalculés par `ResizeObserver`. Le rapport de la zone change donc avec l'écran et les réglages de cadrage.
- À titre d'exemple avec les réglages par défaut : une scène de téléphone paysage d'environ 820 × 320 px donne une zone Atlas d'environ 511 × 254 px, soit un rapport proche de **2:1**. Une scène de bureau d'environ 1296 × 440 px donne environ 825 × 353 px, soit **2,34:1**. Un bureau plus haut peut rapprocher la zone de 1,6:1. Ces chiffres illustrent les formules du code; ils ne sont pas des mesures faites sur ton appareil.
- Le rendu PWA actuel dessine dans un repère de **420 × 332** (environ 1,27:1), puis le met à l'échelle par `min(largeur, hauteur)` et le centre. Il ne coupe ni ne déforme le dessin, mais laisse de l'espace non dessiné lorsque le rapport de la zone diffère.
- Pour une exportation Android paysage 16:9, le repère de composition est 960 × 540; la zone de texte/Atlas par défaut occupe 66 % de la largeur et toute la hauteur, soit environ **634 × 540** (1,17:1). Les compositions carré et portrait ont d'autres rapports.
- La capture fournie montre le choix d'un projet 16:9, mais ce rapport est celui de la composition vidéo; ce n'est pas à lui seul le rapport de la zone Atlas.

Sources de code consultées :

- [CSS de la scène et de la zone Atlas](https://github.com/initDV/Lectura/blob/04abfea49305c4681ddae8ca8f82fbfa5c595e88/src/ui/styles/scene.css#L1-L27)
- [Calcul de cadrage Atlas](https://github.com/initDV/Lectura/blob/04abfea49305c4681ddae8ca8f82fbfa5c595e88/src/modules/scene-framing.js#L41-L49)
- [Mesure responsive de la scène](https://github.com/initDV/Lectura/blob/04abfea49305c4681ddae8ca8f82fbfa5c595e88/src/ui/scene.js#L96-L111)
- [Repère et mise à l'échelle du dessin PWA](https://github.com/initDV/Lectura/blob/04abfea49305c4681ddae8ca8f82fbfa5c595e88/src/modules/atlas/projection.js#L20-L55)
- [Formats d'exportation Android](https://github.com/initDV/Lectura/blob/04abfea49305c4681ddae8ca8f82fbfa5c595e88/android/src/io/github/initdv/lectura/SceneLayout.java#L44-L50)
- [Taille de la zone Android et ajustement du dessin](https://github.com/initDV/Lectura/blob/04abfea49305c4681ddae8ca8f82fbfa5c595e88/android/src/io/github/initdv/lectura/SceneLayout.java#L82-L102) [Rendu qui garde les proportions](https://github.com/initDV/Lectura/blob/04abfea49305c4681ddae8ca8f82fbfa5c595e88/android/src/io/github/initdv/lectura/AtlasProjection.java#L22-L25)

## Recommandation de format — à valider

**Oui, un viewBox un peu plus large qu'un carré convient mieux aux usages paysage.** Ma recommandation pour le pilote est `viewBox="0 0 480 300"`, soit **16:10**, avec fond transparent, sans `width` ni `height` fixes, et `preserveAspectRatio="xMidYMid meet"`.

Le rapport 16:10 est un compromis : il utilise mieux la zone paysage de la PWA qu'un carré et reste moins extrême qu'un 16:9 ou un 2:1, qui se réduirait davantage dans la zone Android paysage. Je propose de garder une marge de sécurité de **8 %** sur chaque bord : dessin important dans x=38–442 et y=24–276. La zone centrale garde la forme principale; les détails animés restent eux aussi dans cette marge.

**Limite : aucun viewBox fixe ne peut remplir sans marge toutes les zones observées, dont les rapports vont d'environ 1,17 à plus de 2:1, sans couper ou déformer le dessin.** Le comportement actuel de Lectura privilégie justement l'absence de découpe et de déformation; les espaces restants sont transparents et montrent le fond de la scène. Une garantie stricte de zéro espace demanderait que l'application adapte le rapport de son emplacement au viewBox. Je ne touche pas à cette mise en page.

Les outils de phase 2, déjà dans `main`, contrôlent encore le viewBox carré 480 × 480 validé auparavant. Si tu valides le 16:10, je modifierai le validateur de l'Atlas avant les dessins, dans une PR dédiée. Je ne change pas cette règle sans ton accord.

## Comparaison de projections prévue pour le pilote

Je propose que les six dessins supplémentaires soient trois sujets comparés en deux rendus du même contenu :

- CPU-002 : coupe en couches du boîtier, du substrat et du die;
- CPU-025 : pipeline en cinq étapes;
- CPU-035 : trajet d'un défaut dans L1, L2, L3 puis la RAM.

Pour chacun : une projection isométrique sans point de fuite, et une perspective à **un point de fuite léger**, les mêmes formes, couleurs et mouvements dans les deux versions. Ces six visuels s'ajouteront aux 10 sujets ordinaires du pilote : **16 dessins de pilote**, mais toujours 100 sujets de domaine. Aucun dessin n'est encore commencé. Je préparerai le pilote seulement après validation de la liste et du rapport d'aspect.

## Bilan et validation attendue

- Dessins de production créés : **0**; dessins refaits : **0**.
- Dossiers Lectura consultés : lecture seule; modifications : **0**.
- Phase 2 : fusionnée dans `main` par la [PR 2](https://github.com/initDV/atlas/pull/2); [vérifications Actions réussies](https://github.com/initDV/atlas/actions/runs/48789830800), [publication Pages réussie](https://github.com/initDV/atlas/actions/runs/48789830665).

Merci de valider ou corriger :

1. la liste des 100 sujets et ses familles;
2. le viewBox 16:10 `480 × 300` et sa marge de sécurité de 8 %;
3. les trois sujets retenus pour les six variantes de projection.

J'attends ton accord avant tout dessin. Si tu choisis le 16:10, je mettrai d'abord à jour le validateur de l'Atlas; je ne modifierai toujours pas Lectura.
