# Revue corrective de qualité visuelle — Domaine 1

Date : 2026-12-11

## Motif

Le retour utilisateur sur la galerie publiée (captures de `?v=56`) signalait que de nombreux hologrammes paraissaient vides et ne répondaient pas à la demande. Le constat était juste : plusieurs lots récents utilisaient surtout des boîtes et flèches 2D, sans profondeur ni formes reconnaissables du matériel. La validation SVG, les tests et la CI ne prouvent pas la conformité visuelle ou pédagogique.

## Correction réalisée

Une reprise a remplacé **30 SVG** des lots 02–04 par des scènes isométriques spécifiques à leur sujet : processeur et fichier de registres, ALU et flags, unité flottante, fetch/décodage, pipeline, caches, TLB, cœurs/clusters, ordonnanceur, changement de contexte, interruptions, atomiques et NUMA. Les nouveaux dessins utilisent des composants 3D, substrats, banques, files ou chemins de données adaptés au sujet plutôt que des boîtes de flux interchangeables.

Actifs repris : CPU-014–018, CPU-020–024, CPU-026–028, CPU-030–031, CPU-033–034, CPU-036–038, CPU-040–041 et CPU-043–050. Les 26 autres actifs (pilote et lot 01) n'ont pas été modifiés dans cette reprise.

Les 30 nouveaux rendus ont été produits à 960×600 et examinés en planches visuelles regroupées par quatre. Les libellés restent sur la grille existante; les anims suggèrent les trajets, transferts ou états du mécanisme. La validation du manifeste accepte toujours 56 SVG; les dix tests unitaires passent et `git diff --check` est propre.

## Critères maintenus

Pour chaque actif repris :

1. Le visuel illustre le concept précis du titre, sans être un diagramme générique interchangeable.
2. Une forme dominante et des détails signifiants remplissent la scène; pas de zones vides accidentelles ou d'éléments minuscules illisibles dans la carte.
3. La profondeur isométrique / l'aspect holographique est cohérent avec la direction artistique du pilote, tout en restant pédagogique.
4. Les libellés expliquent le mécanisme et ne se substituent pas au dessin.
5. L'animation révèle une étape, un trajet ou un changement d'état utile.

## Suite de travail

1. Soumettre les corrections à la CI et à Chromium mobile, fusionner et publier la galerie.
2. Vérifier la galerie en ligne après le déploiement, notamment les 30 entrées reprises et la disposition finale des cartes.
3. Reprendre CPU-051–060 après la publication validée, en appliquant d'emblée les mêmes critères visuels. Lectura reste inchangé; aucun sujet du domaine 2.

Cette revue corrige les actifs signalés dans les lots 02–04; elle ne signifie pas que le pack domaine 1 de 100 actifs est achevé. Le compte actuel reste de 56 actifs, dont 30 ont été corrigés dans cette reprise.
