# Revue corrective de qualité visuelle — Domaine 1

Date : 2026-12-11

## Motif

Le retour utilisateur sur la galerie publiée (captures de `?v=56`) signalait que de nombreux hologrammes paraissaient vides et ne répondaient pas à la demande. Le constat était juste : plusieurs lots récents utilisaient surtout des boîtes et flèches 2D, sans profondeur ni formes reconnaissables du matériel. La validation SVG, les tests et la CI ne prouvent pas la conformité visuelle ou pédagogique.

## Correction réalisée

Une reprise a remplacé **30 SVG** des lots 02–04 par des scènes isométriques spécifiques à leur sujet : processeur et fichier de registres, ALU et flags, unité flottante, fetch/décodage, pipeline, caches, TLB, cœurs/clusters, ordonnanceur, changement de contexte, interruptions, atomiques et NUMA. Les nouveaux dessins utilisent des composants 3D, substrats, banques, files ou chemins de données adaptés au sujet plutôt que des boîtes de flux interchangeables.

Actifs repris : CPU-014–018, CPU-020–024, CPU-026–028, CPU-030–031, CPU-033–034, CPU-036–038, CPU-040–041 et CPU-043–050. Les 26 autres actifs (pilote et lot 01) n'ont pas été modifiés dans cette reprise.

Les 30 nouveaux rendus ont été produits à 960×600 et examinés en planches visuelles regroupées par quatre. Les libellés restent sur la grille existante; les animations suggèrent les trajets, transferts ou états du mécanisme. La validation accepte 56 SVG; les dix tests unitaires passent. CI Chromium mobile réussie dans le run `48854765432`. La PR [#15](https://github.com/initDV/atlas/pull/15) a été fusionnée. Pages a d'abord échoué faute d'artefact `github-pages`; le rerun du run `48854765419` a réussi. La galerie publiée `https://initdv.github.io/atlas/?v=56-visualfix` a été consultée et confirme les 56 cartes, dont les 30 entrées corrigées.

## Critères maintenus

Pour chaque actif repris :

1. Le visuel illustre le concept précis du titre, sans être un diagramme générique interchangeable.
2. Une forme dominante et des détails signifiants remplissent la scène; pas de zones vides accidentelles ou d'éléments minuscules illisibles dans la carte.
3. La profondeur isométrique / l'aspect holographique est cohérent avec la direction artistique du pilote, tout en restant pédagogique.
4. Les libellés expliquent le mécanisme et ne se substituent pas au dessin.
5. L'animation révèle une étape, un trajet ou un changement d'état utile.

## Suite de travail

La correction et sa publication sont terminées. La prochaine étape est CPU-051–060 selon la recherche déjà documentée dans `DOMAIN-1-RESEARCH-BATCH-05.md`, en appliquant d'emblée les critères visuels ci-dessus. Lectura reste inchangé; aucun sujet du domaine 2.

Cette revue corrige les actifs signalés dans les lots 02–04; elle ne signifie pas que le pack domaine 1 de 100 actifs est achevé. La galerie publiée contient encore 56 actifs; le workspace en contient 66 après la génération locale du lot 05, dont les dix restent à publier.
