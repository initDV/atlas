# Résultats — refonte du pilote processeur

Date : 2026-12-11

> **Note de reprise (PR #8 ouverte, non fusionnée au moment de la rédaction).** Le pilote a été régénéré en isométrie uniquement; les trois versions en perspective ont été retirées et les détails restent isométriques. Chaque SVG a trois libellés courts de 16 unités. `python3 tooling/validate_atlas.py` accepte 16 visuels; la suite mise à jour passe **10/10 tests**. Les aperçus statiques ont été rendus et examinés séparément. Chromium ne peut pas être exécuté localement car le binaire manque `libnspr4.so` et `libnss3.so`, mais la CI de la [PR #8](https://github.com/initDV/atlas/pull/8) a réussi les contrôles navigateur pour les 16 SVG et la galerie au viewport mobile 390 × 844; captures dans le [run 48841910465](https://github.com/initDV/atlas/actions/runs/48841910465). Poids locaux : minimum **6 381 octets**, maximum **20 916 octets**, total brut **193 507 octets** pour les 16 SVG. La galerie locale a été générée; fusion et vérification Pages restent à confirmer. L'état détaillé est dans [`DOMAIN-1-COMPLETION-STATUS.md`](DOMAIN-1-COMPLETION-STATUS.md).
Périmètre : uniquement les 16 visuels du pilote. Aucun des 84 autres dessins n'a été créé.

## Résumé

**16/16 SVG ont été refaits** après la recherche individuelle consignée dans [`PHASE-3-REDESIGN-RESEARCH.md`](PHASE-3-REDESIGN-RESEARCH.md). Le cyan holographique et les projections approuvées sont conservés; les scènes ont été réorientées vers des composants reconnaissables, avec courts libellés français, polices système et signaux animés explicatifs. Les métadonnées et le manifeste pointent vers le rapport de recherche.

## Contrôles et navigateur

- Validateur Atlas : **16 SVG acceptés**; XML, géométrie dans la zone sûre, libellés, police système, mouvement et références sont contrôlés.
- Plafond strict : **200 000 octets par SVG**. Plus petit : **10 723 octets**; plus grand : **23 854 octets**. Aucun SVG ne dépasse le plafond.
- Tests locaux : **9 tests réussis**.
- Galerie générée : 16 aperçus animés, chacun avec commande lecture/arrêt, plus un contrôle global et une image fixe.
- Chromium réel dans GitHub Actions : **16/16 animations CSS observées actives puis arrêtées individuellement**; au moins quatre étiquettes vérifiées dans chaque SVG; contrôles de la galerie exercés au viewport mobile **390 × 844**.
- Captures des 16 SVG et de la galerie conservées comme artefact `atlas-browser-previews` du workflow [48836052001](https://github.com/initDV/atlas/actions/runs/48836052001) pour une durée de sept jours. Le sandbox ne peut pas récupérer cet artefact depuis son stockage d'objets externe; aucun examen visuel subjectif de ces captures n'est revendiqué dans ce rapport.

## Poids du pack

### Pack réel de 16

Le pack ZIP produit par `tooling/build_packs.py` à partir des fichiers réels du pilote pèse **45 662 octets** (44,6 Kio). Les 16 SVG sources totalisent **235 443 octets** avant compression; minimum 10 723 et maximum 23 854 octets.

### Scénario extrapolé à 100

Un ZIP expérimental à 100 entrées a été mesuré à **265 444 octets** (**0,253 Mio**) après compression DEFLATE niveau 9. Les 100 entrées SVG de cette simulation réutilisent en boucle les 16 sources du pilote; les métadonnées sont synthétiques. Ce n'est **pas un pack de 100 dessins originaux** ni une mesure de cent dessins indépendants. Les sources SVG brutes simulées totalisent 1 473 127 octets. Le résultat suggère qu'un pack de 100 SVG du gabarit actuel serait modeste sur mobile, mais ne prédit pas les coûts d'illustrations futures plus denses ou différentes.

## Publication

La PR [#6](https://github.com/initDV/atlas/pull/6) est fusionnée. Les contrôles post-fusion ont réussi — [validation et Chromium](https://github.com/initDV/atlas/actions/runs/48836497764), puis [déploiement GitHub Pages](https://github.com/initDV/atlas/actions/runs/48836497733). La galerie est en ligne à [initdv.github.io/atlas](https://initdv.github.io/atlas/). Aucun lot au-delà du pilote n'a été commencé; les anciens poids et comptes des rapports de pilote précédents restent des données historiques, pas des résultats de la présente refonte.
