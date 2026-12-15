# Rapport final — Domaine 006, Santé et corps humain

**Résultat : 50/50 hologrammes terminés sur la branche de la PR #80.** SAN-001 à SAN-050 possèdent chacun une entrée au manifeste, un SVG original, des métadonnées, des déclencheurs de recherche et un lien vers un rapport de recherche factuelle/visuelle préalable.

## Livrables par lot

| Lot | Sujets | Rapport de recherche |
|---|---:|---|
| 01 | SAN-001 | `DOMAIN-6-RESEARCH-BATCH-01.md` |
| 02 | SAN-002–006 | `DOMAIN-6-RESEARCH-BATCH-02.md` |
| 03 | SAN-007–011 | `DOMAIN-6-RESEARCH-BATCH-03.md` |
| 04 | SAN-012–016 | `DOMAIN-6-RESEARCH-BATCH-04.md` |
| 05 | SAN-017–021 | `DOMAIN-6-RESEARCH-BATCH-05.md` |
| 06 | SAN-022–026 | `DOMAIN-6-RESEARCH-BATCH-06.md` |
| 07 | SAN-027–031 | `DOMAIN-6-RESEARCH-BATCH-07.md` |
| 08 | SAN-032–036 | `DOMAIN-6-RESEARCH-BATCH-08.md` |
| 09 | SAN-037–040 | `DOMAIN-6-RESEARCH-BATCH-09.md` |
| 10 | SAN-041–045 | `DOMAIN-6-RESEARCH-BATCH-10.md` |
| 11 | SAN-046–050 | `DOMAIN-6-RESEARCH-BATCH-11.md` |

Les 35 nouveaux sujets SAN-017–050 ont été créés en sept lots de cinq sujets (le lot 09 contient les quatre derniers sujets SAN-037–040). Chaque lot dispose de son propre générateur dans `tooling/generate_domain_006_batch_05.py` à `tooling/generate_domain_006_batch_11.py`.

## Méthode et contrôle pédagogique

Avant chaque lot, le rapport consigne les faits vérifiés, les références documentaires/visuelles, l'intention de composition, les simplifications et les limites. Les références servent à vérifier les mécanismes, l'anatomie ou les conventions de représentation; aucun visuel tiers n'est incorporé ou calqué.

Les scènes couvrent l'organisation et la physiologie, la nutrition et le sommeil, la prévention, l'épidémiologie, les déterminants sociaux et la décision partagée. Les SVG utilisent des compositions propres aux sujets, des volumes et de la perspective/isométrie; les informations importantes sont également visibles sans devoir lire les légendes. Les dessins restent pédagogiques, schématiques et non diagnostiques. Ils ne donnent pas de conseil médical individualisé, de prescription ou de promesse de résultat.

## Vérifications locales du domaine complet

- Manifeste : 50 identifiants uniques, SAN-001 à SAN-050 sans trou.
- `python tooling/validate_atlas.py` : **450 hologrammes contrôlés** dans six domaines.
- `python tooling/audit_visual_quality.py domains/006-sante/holograms/san-*.svg` : audit de contraste à 390 px et de relief réussi pour **50/50 SVG**.
- `python tooling/check_flashes.py domains/006-sante` : aucune animation à plus de **3 flashs/s** dans les 50 SVG.
- `.venv/bin/python -m unittest discover -s tests -v` : **35 tests unitaires réussis**.
- `git diff --check` : réussi.

Les contrôles de sécurité/qualité Atlas vérifient également la marge, le format, les polices, la taille des libellés, les collisions, la présence du relief, la diversité de composition et le budget d'animation.

## État de livraison

Le manifeste Santé référence les onze rapports et les 50 paires SVG/métadonnées. README, liste des sujets et feuille de route sont actualisés. Les fichiers temporaires d'installation et les rendus de contrôle restent hors du suivi Git. Le dossier non suivi préexistant `image-search/` n'est pas inclus.

**Aucune Release n'a été créée ou publiée.** La validation CI de la PR #80 est lancée après le push final; consulter les checks PR avant fusion.
