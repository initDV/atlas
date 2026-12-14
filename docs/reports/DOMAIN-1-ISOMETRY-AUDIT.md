# Domaine 1 — audit visuel de l’isométrie

**Date :** 2026-12-11  
**Périmètre :** CPU-001 à CPU-100, fichiers SVG de `domains/001-processeur/holograms/`.

## Verdict

La revue raster des 100 scènes, recoupée avec leur géométrie SVG, identifie **39 hologrammes à reprendre** : deux dans les 60 premiers, puis 37 parmi CPU-061–100. Les 61–100 n’avaient pas été acceptés visuellement par la validation précédente; son succès technique ne vaut donc pas approbation esthétique.

### À reprendre

- **Dans CPU-001–060 : CPU-037, CPU-056.** Leur plaque de fond a une perspective, mais le sujet principal est une grille de rectangles frontaux sans volume suffisamment visible; la scène ne satisfait pas le critère demandé pour le sujet principal.
- **Dans CPU-061–100 :** les SVG à reprendre sont ceux listés ci-dessous, regroupés en intervalles CPU-061–063, CPU-065–072, CPU-074–086 et CPU-088–100 :

  **CPU-061, CPU-062, CPU-063, CPU-065, CPU-066, CPU-067, CPU-068, CPU-069, CPU-070, CPU-071, CPU-072, CPU-074, CPU-075, CPU-076, CPU-077, CPU-078, CPU-079, CPU-080, CPU-081, CPU-082, CPU-083, CPU-084, CPU-085, CPU-086, CPU-088, CPU-089, CPU-090, CPU-091, CPU-092, CPU-093, CPU-094, CPU-095, CPU-096, CPU-097, CPU-098, CPU-099 et CPU-100.**

  Ces scènes utilisent principalement des rectangles, traits, cercles et schémas frontaux; les polygones isométriques de composants sont absents ou insuffisants. CPU-090 n’a que deux polygones et ne montre pas un ensemble de faces formant un composant volumétrique.

### Contrôle des autres numéros

- **CPU-001–036, CPU-038–055, CPU-057–060 :** la revue de la planche raster et l’inspection des formes montrent une scène ou un sujet avec des volumes/isométrie cohérents avec les références fournies; aucun autre candidat évident à la reprise visuelle n’a été retenu dans cet ensemble.
- **CPU-064, CPU-073, CPU-087 :** conservés. Contrairement aux diagrammes plats voisins, ils montrent des éléments matériels en volume sur une plaque isométrique (mémoire/canaux, cœur turbo, refroidissement thermique).
- Les cinq références demandées — **CPU-001, CPU-019, CPU-032, CPU-058 et CPU-059** — ont été relues. Elles illustrent le langage visuel de plaque, composants en perspective, arêtes latérales et accents lumineux attendu; CPU-058/059 donnent notamment des exemples clairs de composants à plusieurs faces.

## Méthode et limite

Les 100 SVG ont été rendus en vignettes pour une revue comparative, puis recoupés avec les éléments polygonaux et les faces reliées visibles dans les fichiers. L’absence de `<polygon>` seule n’a pas servi de verdict : CPU-064/073/087, par exemple, sont isométriques malgré une géométrie différente. Les nombres de polygones ne prouvent pas à eux seuls la qualité de volume, d’éclairage ou la taille du sujet.

Cet audit tranche le périmètre des **39 reprises visuelles**; il ne prétend pas que ces SVG plats sont techniquement non conformes à l’ancien validateur, ni que leurs animations/ombres sont validées. Le validateur doit être renforcé pour qu’une illustration plate ne puisse plus passer sous le seul prétexte qu’elle n’active pas les contrôles isométriques.

## Suite du travail

Reprendre les 39 SVG par lots de cinq, avec validation des scènes marquées et des faces suivant les axes isométriques à ±30° et verticaux, en conservant les critères de volume, ombres cohérentes, sujet principal grand, lisibilité à 390 px et animation pertinente. Ensuite seulement : pack/index du domaine 1, Release de test, mesures réelles et rapport final. Domaine 2 et Lectura restent hors périmètre.
