# Feuille de route Atlas de Lectura

Les phases restent séquentielles. Les validations reçues autorisent la phase 3; la revue finale des 100 sujets est terminée. Le pilote comporte 10 sujets ordinaires et 6 variantes de projection; le style sera évalué sur ces 16 visuels.

| Phase | Contenu | État |
|---|---|---|
| 0 | Installer le dépôt, sa documentation, GitHub Actions et Pages | Terminée; page d'attente publiée et vérifiée |
| 1 | Rechercher et proposer le format, les informations, le style et les contrôles | Format validé : viewBox 480 × 300 (16:10), marge sûre de 8 %; style à juger sur le pilote |
| 2 | Écrire et tester les scripts sur 2 ou 3 SVG temporaires | Terminée; cinq tests locaux et GitHub Actions réussis; rapport remis |
| 3 | Réaliser un pilote de 10 hologrammes et 6 variantes de projection après revue des 100 sujets | Terminé; 16 visuels publiés dans la galerie Pages; revue et mesures rapportées |
| 4 | Terminer le domaine processeur en lots validés, puis produire pack et index | Terminée; pack v0.7.0, index et Release de test v0.7.0-rc.1 — voir le rapport final |
| 5 | Traiter les domaines l’un après l’autre avec recherche, listes, pilotes et lots validés | Les cinq domaines existants sont publiés pour Lectura dans la Release stable v0.7.3 : cinq catalogues, 400 hologrammes, `weight: 1`, icônes, miniatures et index SHA-256. PR #79 fusionnée; contrôle WCAG et construction des packs vérifiés. L’application Lectura reste à intégrer par son agent. L’utilisateur a choisi les thèmes 006 Santé et corps humain, 007 Histoire et civilisations, 008 Géographie et cartographie, 009 Économie et finances personnelles, 010 Arts, design et musique, à raison de 50 sujets chacun. La liste Santé 006 est terminée et intégrée au catalogue de publication. Les domaines 006 Santé et 007 Histoire sont publiés. Le domaine 008 Géographie et cartographie est achevé sur la branche active : GEO-001 à GEO-050 documentés en cinq recherches préalables, illustrés de SVG originaux et métadonnées JSON. L’ensemble a passé la validation Atlas (550 hologrammes dans 8 domaines), audits visuels 390 px/contraste/profondeur et flashs ≤3/s, ainsi que 35 tests unitaires. Les catalogues, packs, index d’assets, icône, galeries et miniatures ont été générés et contrôlés localement. Il reste l’intégration à `main` et la publication de la Release par le workflow de publication. Voir `docs/reports/DOMAIN-8-PROGRESS.md` et les rapports `DOMAIN-8-RESEARCH-BATCH-*.md`. Pour 006, SAN-001 à SAN-050 sont documentés et illustrés par des SVG originaux; les rapports de recherche préalable sont les lots 01 à 11 dans `docs/reports/DOMAIN-6-RESEARCH-BATCH-*.md`. Le suivi de 007 est dans `docs/reports/DOMAIN-7-TOPICS.md` et ses rapports `DOMAIN-7-RESEARCH-BATCH-*.md`. |
| 6 | Intégrer à Lectura sur ordre explicite, Android d'abord puis Linux et Windows | Hors périmètre actuel |

## Règles de livraison

- Un rapport en français simple à la fin de chaque phase ou lot.
- Chaque rapport précise le fait, le reste à faire, les échecs, le nombre de dessins refaits, les liens et la validation attendue.
- Les packs sont destinés aux Releases, pas au dépôt source.
- Les visuels doivent être contrôlés individuellement; les tests automatiques ne remplacent pas la revue pédagogique et graphique.
- Le SVG de production utilise un viewBox `0 0 480 300` (16:10) sans dimensions fixes, un fond transparent, une marge de sécurité de 8 % et un contrôle d'animation pilotable par Lectura.
- La projection isométrique et la perspective à point de fuite léger sont comparées pendant le pilote.
