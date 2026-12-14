# Feuille de route Atlas de Lectura

Les phases restent séquentielles. Les validations reçues autorisent la phase 3; la revue finale des 100 sujets est terminée. Le pilote comporte 10 sujets ordinaires et 6 variantes de projection; le style sera évalué sur ces 16 visuels.

| Phase | Contenu | État |
|---|---|---|
| 0 | Installer le dépôt, sa documentation, GitHub Actions et Pages | Terminée; page d'attente publiée et vérifiée |
| 1 | Rechercher et proposer le format, les informations, le style et les contrôles | Format validé : viewBox 480 × 300 (16:10), marge sûre de 8 %; style à juger sur le pilote |
| 2 | Écrire et tester les scripts sur 2 ou 3 SVG temporaires | Terminée; cinq tests locaux et GitHub Actions réussis; rapport remis |
| 3 | Réaliser un pilote de 10 hologrammes et 6 variantes de projection après revue des 100 sujets | Terminé; 16 visuels publiés dans la galerie Pages; revue et mesures rapportées |
| 4 | Terminer le domaine processeur en lots validés, puis produire pack et index | Terminée; pack v0.7.0, index et Release de test v0.7.0-rc.1 — voir le rapport final |
| 5 | Traiter les autres domaines un par un, avec recherches, listes, pilotes et lots validés | 002 Matériel électronique et 003 Informatique disposent chacun de 100 sujets dans leurs catalogues séparés. Le domaine 003 comprend 10 lots recherchés, 100 paires SVG/JSON, validation automatique, revue visuelle image par image par séries de cinq et rapports de lot; galerie distincte prête pour Pages (`https://initdv.github.io/atlas/003-informatique/`, activée lors du déploiement de cette PR). 004 Réseaux et télécommunications est autorisé; 50 sujets et 50 paires SVG/JSON originales en perspective sont préparés dans `domains/004-reseaux/`. Cinq rapports de recherche couvrent les sujets et références consultées; les 50 vignettes ont été examinées individuellement. Validation Atlas et audit contraste/relief réussis. Le catalogue public, l’index des packs v0.1.0 et les galeries séparées sont prêts dans la branche; le déploiement GitHub Pages attend la fusion. Aucune intégration à Lectura n’est en cours. 005 Cybersécurité et protection des systèmes a été autorisé; 50 sujets et cinq rapports sont préparés. Après retour indiquant que la première série d’illustrations était trop générique et proche des domaines voisins, les 50 scènes ont été redessinées avec une grammaire éditoriale 2D dédiée et des compositions spécifiques à chaque sujet, sans blocs isométriques répétés. La validation Atlas complète (400 visuels dans cinq domaines), l’audit strict contraste/relief des 50 SVG et la génération de la galerie passent. La PR Pages reste en brouillon jusqu’à revue humaine des nouveaux visuels; le pack/index de distribution stable viendra séparément. |
| 6 | Intégrer à Lectura sur ordre explicite, Android d'abord puis Linux et Windows | Hors périmètre actuel |

## Règles de livraison

- Un rapport en français simple à la fin de chaque phase ou lot.
- Chaque rapport précise le fait, le reste à faire, les échecs, le nombre de dessins refaits, les liens et la validation attendue.
- Les packs sont destinés aux Releases, pas au dépôt source.
- Les visuels doivent être contrôlés individuellement; les tests automatiques ne remplacent pas la revue pédagogique et graphique.
- Le SVG de production utilise un viewBox `0 0 480 300` (16:10) sans dimensions fixes, un fond transparent, une marge de sécurité de 8 % et un contrôle d'animation pilotable par Lectura.
- La projection isométrique et la perspective à point de fuite léger sont comparées pendant le pilote.
