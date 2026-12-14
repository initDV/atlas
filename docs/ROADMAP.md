# Feuille de route Atlas de Lectura

Les phases restent séquentielles. Les validations reçues autorisent la phase 3; la revue finale des 100 sujets est terminée. Le pilote comporte 10 sujets ordinaires et 6 variantes de projection; le style sera évalué sur ces 16 visuels.

| Phase | Contenu | État |
|---|---|---|
| 0 | Installer le dépôt, sa documentation, GitHub Actions et Pages | Terminée; page d'attente publiée et vérifiée |
| 1 | Rechercher et proposer le format, les informations, le style et les contrôles | Format validé : viewBox 480 × 300 (16:10), marge sûre de 8 %; style à juger sur le pilote |
| 2 | Écrire et tester les scripts sur 2 ou 3 SVG temporaires | Terminée; cinq tests locaux et GitHub Actions réussis; rapport remis |
| 3 | Réaliser un pilote de 10 hologrammes et 6 variantes de projection après revue des 100 sujets | Terminé; 16 visuels publiés dans la galerie Pages; revue et mesures rapportées |
| 4 | Terminer le domaine processeur en lots validés, puis produire pack et index | Terminée; pack v0.7.0, index et Release de test v0.7.0-rc.1 — voir le rapport final |
| 5 | Traiter les autres domaines un par un, avec recherches, listes, pilotes et lots validés | Les cinq domaines existants sont préparés : cinq catalogues Lectura, 400 hologrammes validés, icônes, 400 miniatures PNG 240×150 transparentes, cinq packs ZIP et index SHA-256. 002 Électronique (100 sujets) est ajouté au catalogue de préparation. Le paquet de transfert est `dist/LECTURA-READY-5-DOMAINS.zip`; voir `docs/LECTURA-ASSETS-HANDOFF.md`. L’application Lectura n’est pas modifiée et les assets n’ont pas encore été publiés dans une Release stable. Les nouveaux domaines proposés (006–010) sont reportés; aucune sélection n’est actée. |
| 6 | Intégrer à Lectura sur ordre explicite, Android d'abord puis Linux et Windows | Hors périmètre actuel |

## Règles de livraison

- Un rapport en français simple à la fin de chaque phase ou lot.
- Chaque rapport précise le fait, le reste à faire, les échecs, le nombre de dessins refaits, les liens et la validation attendue.
- Les packs sont destinés aux Releases, pas au dépôt source.
- Les visuels doivent être contrôlés individuellement; les tests automatiques ne remplacent pas la revue pédagogique et graphique.
- Le SVG de production utilise un viewBox `0 0 480 300` (16:10) sans dimensions fixes, un fond transparent, une marge de sécurité de 8 % et un contrôle d'animation pilotable par Lectura.
- La projection isométrique et la perspective à point de fuite léger sont comparées pendant le pilote.
