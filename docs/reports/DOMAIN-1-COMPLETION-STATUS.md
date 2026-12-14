# État de réalisation — Domaine 1 : processeur

Mis à jour : 2026-12-12

> **ÉTAT ACTUEL — 2026-12-12 : domaine 1 terminé.** Les 100 hologrammes sont validés; les 39 reprises approuvées sont fusionnées (PR #31–38); l’audit a identifié et les lots A–G ont harmonisé 35/35 dessins additionnels (PR #39–45). Validateur strict 100/100, suite 13/13, galerie générée. Pack reproductible `001-processeur-v0.7.0.zip` (243 519 octets, SHA-256 `bc8f897a764d7a84b0a4f68c0bac88f8b65d1f8359d75f49396ff0b5a2eb546a`), index dans [`catalog/packs-index.json`](../../catalog/packs-index.json) et inventaire dans [`catalog/domains.json`](../../catalog/domains.json). Voir le [rapport final](DOMAIN-1-FINAL-REPORT.md) et l’[audit de cohérence](DOMAIN-1-VISUAL-COHERENCE-REVIEW.md). Domaine 2 et Lectura hors périmètre.

> **État historique (ne vaut pas acceptation visuelle) :** après PR #28, le manifeste contient 100 hologrammes actifs et les contrôles techniques antérieurs étaient verts. **État au 2026-12-12 après PR #28 : terminé.** Le manifeste contient **100 hologrammes actifs**, couvrant les 100 sujets distincts. À partir des 63 actifs validés avant ces lots, **37 nouvelles paires SVG/JSON** ont été ajoutées (lots 02 à 09); CPU-064 et CPU-073 étaient déjà présents, et le dernier lot a donc été limité aux deux sujets restants pour atteindre exactement 100. Les cinq reprises autorisées (CPU-048, CPU-049, CPU-023, CPU-036 et CPU-024) sont incluses dans les 63 préexistants; les 19 autres reprises sont dispensées. Aucun défaut technique ni doublon visuel évident restant n'a été identifié. **Résultat : 100/100 actifs fusionnés; 0 sujets restants.** Lots fusionnés : CPU-061/062/063/065/066 — [PR #21](https://github.com/initDV/atlas/pull/21), recherche [rapport 02](DOMAIN-1-RESEARCH-LOT-02.md); CPU-067–071 — [PR #22](https://github.com/initDV/atlas/pull/22), [rapport 03](DOMAIN-1-RESEARCH-LOT-03.md); CPU-072/074/075/076/077 — [PR #23](https://github.com/initDV/atlas/pull/23), [rapport 04](DOMAIN-1-RESEARCH-LOT-04.md); CPU-078–082 — [PR #24](https://github.com/initDV/atlas/pull/24), [rapport 05](DOMAIN-1-RESEARCH-LOT-05.md); CPU-083/084/085/086/088 — [PR #25](https://github.com/initDV/atlas/pull/25), [rapport 06](DOMAIN-1-RESEARCH-LOT-06.md); CPU-089–093 — [PR #26](https://github.com/initDV/atlas/pull/26), [rapport 07](DOMAIN-1-RESEARCH-LOT-07.md); CPU-094–098 — [PR #27](https://github.com/initDV/atlas/pull/27), [rapport 08](DOMAIN-1-RESEARCH-LOT-08.md); CPU-099/100 — [PR #28](https://github.com/initDV/atlas/pull/28), merge `1e49f288d294b8f32b6783c26aeec4c92eba5f0f`, [rapport 09](DOMAIN-1-RESEARCH-LOT-09.md). Validation Atlas finale (100), `python -m unittest discover -s tests -v` (12/12), galerie et contrôles CI/Chromium mobile 390×844 réussis ([workflow 48964230955](https://github.com/initDV/atlas/actions/runs/48964230955)). `pytest` n'est pas installé; les tests du dépôt ont été exécutés avec `unittest`. Domaine 2 non commencé; Lectura inchangé. Domaine 2 non commencé; Lectura inchangé. Les 10 anciens brouillons non conformes restent archivés hors PR; Domaine 2 non commencé; Lectura inchangé.

## Autorisation et périmètre

L'utilisateur autorise l'achèvement autonome de **100 hologrammes au total** pour le domaine 1, en lots stricts de **5**, sans validation intermédiaire. Chaque lot est recherché, dessiné, revu, contrôlé, fusionné dans `main`, puis inscrit dans ce rapport avant tout travail sur le lot suivant. Aucun sujet du domaine 2 ne doit être commencé. Lectura reste inchangé.

## État exact

- **Pilote corrigé : 16/16 terminés, testés, fusionnés et publiés.** Les perspectives ont été supprimées; toutes les vues sont isométriques. [PR #8](https://github.com/initDV/atlas/pull/8), fusionnée le 2026-12-11. Les tests et le contrôle Chromium de CI ont réussi. Le premier essai Pages a échoué, le rerun a réussi, puis la galerie a été vérifiée en ligne : https://initdv.github.io/atlas/. Run CI : [48841910465](https://github.com/initDV/atlas/actions/runs/48841910465), publication Pages : [48842310390](https://github.com/initDV/atlas/actions/runs/48842310390).
- **Lot 01 CPU-003 à CPU-012 : 10/10 générés, examinés, testés, fusionnés et publiés.** Recherche dédiée avant dessin dans [`DOMAIN-1-RESEARCH-BATCH-01.md`](DOMAIN-1-RESEARCH-BATCH-01.md). Les 10 PNG d'aperçu statique ont été examinés un par un; 4 sujets ont été corrigés après la première revue : libellés raccourcis pour CPU-008 et CPU-010, retrait de cadres parasites sur CPU-005, mappage des six threads vers trois cœurs clarifié sur CPU-012. [PR #9](https://github.com/initDV/atlas/pull/9) fusionnée le 2026-12-11.
- **Validations du lot 01 :** `python3 tooling/validate_atlas.py` accepte **26 SVG**; `python3 -m unittest discover -s tests -v` réussit avec **10 tests**; CI Chromium réussie au viewport 390×844 ([run 48843464599](https://github.com/initDV/atlas/actions/runs/48843464599)) et Pages publié/vérifié ([run 48843691259](https://github.com/initDV/atlas/actions/runs/48843691259)). La galerie en ligne contient les 26 entrées.
- **Lot 02 CPU-014 à CPU-018, CPU-020 à CPU-024 : 10/10 générés, examinés, testés, fusionnés et publiés.** Recherche dédiée avant dessin dans [`DOMAIN-1-RESEARCH-BATCH-02.md`](DOMAIN-1-RESEARCH-BATCH-02.md). Les 10 PNG Resvg finaux ont été examinés individuellement à 960×600; aucune reprise de contenu n'a été nécessaire après revue.
- **Validations du lot 02 :** validateur accepte **36 SVG**; suite locale de **10 tests** réussie; Chromium mobile CI réussi ([PR run 48844834477](https://github.com/initDV/atlas/actions/runs/48844834477), [main run 48845047786](https://github.com/initDV/atlas/actions/runs/48845047786)). [PR #10](https://github.com/initDV/atlas/pull/10) fusionnée le 2026-12-11; Pages déployé ([run 48845047678](https://github.com/initDV/atlas/actions/runs/48845047678)). La galerie vérifiée avec cache busting affiche CPU-014 à CPU-024, en omettant CPU-019 déjà présent.
- **Lot 03 CPU-026 à CPU-038 (hors CPU-029, CPU-032 et CPU-035 déjà pilotes) : 10/10 générés, examinés, fusionnés et publiés.** Recherche dédiée avant dessin dans [`DOMAIN-1-RESEARCH-BATCH-03.md`](DOMAIN-1-RESEARCH-BATCH-03.md). PR #12; Chromium mobile CI, CI `main` et Pages réussis.
- **Lot 04 CPU-040, CPU-041 et CPU-043 à CPU-050 (CPU-042 déjà pilote) : 10/10 générés, examinés, fusionnés et publiés.** Recherche dédiée consignée avant dessin dans [`DOMAIN-1-RESEARCH-BATCH-04.md`](DOMAIN-1-RESEARCH-BATCH-04.md). [PR #13](https://github.com/initDV/atlas/pull/13) fusionnée le 2026-12-11; Chromium CI, CI `main` et Pages réussis ([run 48847364565](https://github.com/initDV/atlas/actions/runs/48847364565), [run 48847364594](https://github.com/initDV/atlas/actions/runs/48847364594)). Dix rendus Resvg revus individuellement à 960×600.
- **Validations locales lot 04 :** validateur accepte **56 SVG**; galerie locale générée pour 56 actifs; 10 tests réussis; `git diff --check` propre. Galerie publiée vérifiée à https://initdv.github.io/atlas/?v=56.
- **Tailles lot 02 :** 3 938 à 8 166 octets, total 55 394 octets. **Tailles lot 03 :** 5 476 à 8 081 octets, total 65 887 octets. Le lot 04 et le cumul des 56 SVG sont suivis par le manifeste et les fichiers générés; plafond strict de 200 000 octets par fichier respecté.
- **État courant : 100/100 actifs dans le manifeste; 0 reste à produire.** Pack, index et Release de test détaillés dans le rapport final.
- **Périmètre du lot 02 :** CPU-019 est sauté car déjà présent dans le pilote; les 10 sujets du lot recherché sont CPU-014 à CPU-018 et CPU-020 à CPU-024.

## Journal des lots

| Lot | Sujets / actifs | Recherche préalable | État des dessins | Validateur / tests | Revue individuelle et navigateur | PR / fusion / Pages |
|---|---|---|---|---|---|---|
| Pilote corrigé | 16 actifs | Recherche du pilote antérieure disponible | 16/16 terminés | Validateur + 10 tests réussis | 16 aperçus statiques examinés; Chromium CI réussi à 390×844 | PR #8 fusionnée; Pages vérifié après rerun |
| 01 | CPU-003 à CPU-012, 10 actifs | Terminée et documentée | 10/10 générés; 4 SVG ayant reçu une reprise après aperçu | Validateur accepte 26 au total; 10 tests passent | 10 aperçus statiques examinés; Chromium CI réussi | PR #9 fusionnée; Pages vérifié |
| 02 | CPU-014 à CPU-018, CPU-020 à CPU-024 | Terminée et documentée avant dessin | 10/10 générés; 0 reprise après revue | Validateur accepte 36 au total; 10 tests passent | 10 aperçus Resvg examinés; Chromium CI réussi | PR #10 fusionnée; Pages vérifié |
| 03 | CPU-026–028, 030–031, 033–034, 036–038 | Terminée et documentée avant dessin | 10/10 générés; 0 reprise après revue | Validateur accepte 46 au total; 10 tests passent | 10 aperçus Resvg examinés; Chromium mobile CI réussi | PR #12 fusionnée; CI `main` et Pages réussis |
| 04 | CPU-040, 041, 043–050 (CPU-042 déjà pilote) | Terminée et documentée avant dessin | 10/10 générés; aucune reprise après revue | Validateur accepte 56 au total; 10 tests passent | 10 aperçus Resvg examinés à 960×600; Chromium mobile CI réussi | PR #13 fusionnée; CI `main`, Pages et galerie vérifiés |
| 05 | CPU-051–060 | Recherche documentée avant dessin dans [`DOMAIN-1-RESEARCH-BATCH-05.md`](DOMAIN-1-RESEARCH-BATCH-05.md) | 10/10 générés | Validateur 66 actifs; 10 tests passent | 10 rendus 960×600 examinés; Chromium mobile CI réussi | PR #16 fusionnée; CI `main`, Pages et galerie vérifiés |
| 06+ | À définir parmi les sujets restants | Pas commencé | 0 | Pas exécuté | Pas exécuté | Pas commencé |

## Revue corrective déclenchée par le retour utilisateur

Le 2026-12-11, l'utilisateur a signalé que beaucoup de visuels publiés paraissaient vides et ne répondaient pas à la demande. Le retour a identifié un vrai écart : plusieurs SVG des lots 02–04 étaient des schémas de boîtes et flèches, sans profondeur isométrique suffisante. La reprise corrective a redessiné 30 actifs; voir [`DOMAIN-1-VISUAL-QUALITY-REVIEW.md`](DOMAIN-1-VISUAL-QUALITY-REVIEW.md). Les autres 26 actifs restent inchangés.

Après la reprise visuelle de 30 SVG, le lot 05 a ajouté dix sujets. Le total **66/100 est publié**. La PR [#16](https://github.com/initDV/atlas/pull/16) est fusionnée; validation 66 SVG et 10 tests réussis, Chromium mobile `48855944145` et Pages `48855944061` réussis. Galerie publiée consultée à https://initdv.github.io/atlas/?v=66-batch05.

## Audit visuel complet des actifs publiés — 2026-12-11

Les 66 entrées du manifeste ont maintenant été rendues individuellement en PNG à 960×600 et regardées une par une. La correspondance suit l'ordre du manifeste, **pas** la numérotation CPU. Aucune reprise de dessin n'a encore été faite pendant cet audit.

### Résultat de tri

- **Compositions à redessiner (24 actifs) :** CPU-026, CPU-027, CPU-028, CPU-030, CPU-031, CPU-033 et tous les actifs CPU-043 à CPU-060. Les six premiers sont les entrées génériques de la plage que l'utilisateur a signalée, après exclusion des références positives CPU-029 et CPU-032. Pour CPU-043–060, l'examen confirme un langage visuel trop répétitif : petits blocs/boîtes et trajets en pointillés sur la même plateforme, sans grande forme principale assez spécifique au sujet. La diversité des couleurs et des libellés ne suffit pas à différencier ces compositions.
- **Références positives conservées comme modèles de qualité :** CPU-001, CPU-007, CPU-010, CPU-011, CPU-019, CPU-029 et CPU-032. La composition CPU-007 est conservée; sa légende reste dans les limites du SVG, mais sa taille devra être confirmée à 390 px avec les autres légendes.
- **Lisibilité mobile à revalider :** les SVG déclarent des polices de 16 unités; les rendus 960 px ne suffisent pas à prouver la lisibilité à 390 px. Les limites géométriques du validateur ne montrent pas de débordement des légendes CPU-007, CPU-009 ou CPU-025; leur texte n'est donc pas listé comme tronqué. Tester leur taille réelle au viewport mobile avant de conclure.
- **Variantes d'un même sujet à résoudre avant de compter des sujets uniques :** deux actifs CPU-002, deux CPU-025 et deux CPU-035. Les paires CPU-025 et CPU-035 sont particulièrement proches dans leur structure et leur idée; pour CPU-002, les deux scènes package sont différentes (vue/coupe), mais restent un seul numéro de sujet. Les 66 actifs publiés correspondent donc à **63 numéros CPU distincts**, pas à 66 sujets distincts. Les numéros CPU-001 à CPU-060 sont tous présents (avec ces trois répétitions); CPU-064, CPU-073 et CPU-087 complètent le manifeste. Dans la plage 061–066, seul CPU-064 existe : CPU-061, 062, 063, 065 et 066 sont absents.
- **Déclencheurs non conformes repérés :** `isométrique` dans CPU-002, CPU-025 et CPU-035; `exemple`, `capacité` et `placement` dans CPU-043; `placement` dans CPU-046. Le contrôle animation/voix-à-voix n'est pas établi par un examen de PNG statiques; le code actuel réutilise seulement deux familles de styles d'animation, ce qui ne démontre pas une animation explicative distincte pour chacun des 66 sujets.
- **Contrôle de ressemblance ajouté au validateur :** signatures géométriques simplifiées (grille d'occupation, sans textes ni plinthe), seuil d'avertissement 0,95; il passe sur toute la collection et signale six paires à revue humaine. CPU-035/CPU-035-detail est un doublon visuel confirmé; CPU-048/049 partagent aussi une structure très proche et sont déjà dans la plage à redessiner. Les quatre autres avertissements (CPU-023/057, CPU-036/053, CPU-024/052, CPU-016/024) ont des sujets et organisations visibles différents à l'examen des PNG; ils restent des alertes de similarité grossière, pas des verdicts de conformité. Ce contrôle est consultatif et non sémantique : il ne remplace pas l'examen humain. Résultat courant : `python3 tooling/validate_atlas.py` accepte 66 SVG avec six avertissements; `python3 -m unittest discover -s tests -v` passe 11 tests.

### Liste exacte des actifs à reprendre

| Priorité | Identifiants | Motif observé |
|---|---|---|
| Redessin de composition | CPU-026, 027, 028, 030, 031, 033 | Forme dominante trop abstraite/générique; schémas de blocs réutilisant le même plateau et des pointillés |
| Redessin de composition | CPU-043 à CPU-060 (043, 044, 045, 046, 047, 048, 049, 050, 051, 052, 053, 054, 055, 056, 057, 058, 059, 060) | Plage explicitement signalée comme générique; scène centrale et grammaire de composition insuffisamment distinctes |
| Révision de variantes/doublons | CPU-002 (2 actifs), CPU-025 (2 actifs), CPU-035 (2 actifs) | Un même sujet est compté plusieurs fois; différencier radicalement ou remplacer une variante par un sujet inédit |
| Revalidation mobile | CPU-007, CPU-009, CPU-025 | Légendes dans la zone du SVG selon le validateur; lisibilité effective à 390 px encore à vérifier |
| Métadonnées de déclencheurs | CPU-002, CPU-025, CPU-035, CPU-043, CPU-046 | Retirer les termes techniques interdits; reformuler en expressions naturelles, uniques |

Les références positives CPU-029 et CPU-032 ne sont **pas** dans la liste de redessin. Les autres actifs examinés (CPU-001–025 hors variantes notées, CPU-029, CPU-032, CPU-034–042, CPU-064, CPU-073 et CPU-087) ne sont pas dans la liste de reprise visuelle prioritaire à ce stade. Leur acceptation graphique n'exempte pas les futurs contrôles automatiques de ressemblance et de lisibilité.

### Suivi de la revue par lots d'examen

| Entrées du manifeste revues | Sujets correspondants | Résultat consigné |
|---|---|---|
| 01–10 | CPU-001, 013, 019, 029, 032, 039, 042, 064, 073, 087 | Revue faite; quatre des sept références positives sont dans cette tranche (CPU-007/010/011 sont plus loin); voir la réserve CPU-009 ci-dessus |
| 11–20 | CPU-002 (2 variantes), 003–006, 025 (2 variantes), 035 (2 variantes) | Revue faite; variantes et similitudes CPU-025/035 notées, légende CPU-025 à revérifier sur téléphone |
| 21–30 | CPU-007–012, 014–017 | Revue faite; CPU-007 positif avec réserve de légende; aucun redessin complet dans cette tranche |
| 31–40 | CPU-018, 020–024, 026–028, 030 | Revue faite; CPU-026–028/030 à redessiner |
| 41–50 | CPU-031, 033–034, 036–038, 040–041, 043–044 | Revue faite; CPU-031/033 et CPU-043/044 à redessiner |
| 51–60 | CPU-045–050 | Revue faite; toute la tranche à redessiner; déclencheur CPU-046 à revoir |
| 61–66 | CPU-051–060 | Revue faite; toute la tranche à redessiner |

### Reprise

1. Le contrôle géométrique consultatif est en place; examiner ses six paires averties et améliorer sa précision sans masquer les vrais doublons. Le convertir en blocage uniquement après avoir réduit les faux positifs et ajouté des tests pour compositions répétées et distinctes.
2. Reprendre les 24 compositions prioritaires et résoudre les variantes CPU-002/025/035, avec une vraie grande forme reconnaissable, des structures différentes, une animation informative par dessin, des titres/légendes mobiles lisibles et des déclencheurs uniques/naturels.
3. Travailler exclusivement par lots de 5 : recherche préalable, dessin isométrique, examen de chaque rendu, corrections, contrôles, PR et fusion, puis mise à jour de ce rapport. Ne jamais commencer le lot suivant avant la fusion et l'état à jour du précédent.
4. Créer ensuite les actifs restants jusqu'à 100 **actifs publiés**, en donnant la priorité à des numéros de sujets réellement nouveaux. Aucun dessin n'a été repris et le domaine 2 n'a pas commencé; Lectura reste inchangé.
