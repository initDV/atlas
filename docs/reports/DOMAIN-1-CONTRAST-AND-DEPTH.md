# Domaine 1 — passe de contraste, relief et lisibilité

**Objectif :** renforcer les 100 dessins après le retour utilisateur, sans remplacer la palette cyan/ambre/rose ni les silhouettes matérielles. Les références de profondeur restent CPU-001, CPU-019 et CPU-032. La liste de similarité reste bloquante dans `tooling/validate_atlas.py`; aucune limite n’est relevée ni désactivée.

## Mesures automatiques à 390 px

Le nouveau `tooling/audit_visual_quality.py` contrôle les SVG modifiés dans chaque PR :

- chaque grande face doit avoir un dégradé à exactement trois tons (reflet, ton moyen, ombre), avec le reflet à au moins 3:1 contre le fond sombre;
- traits visibles à au moins 3.2:1 contre le fond et texte à 4.5:1;
- corps d’étiquette rendu à au moins 13.7 px dans un viewport de 390 px (les valeurs usuelles montent de 16 à 18 unités, soit 14.6 px);
- zone de scène mesurée à 390 px, dans la marge sûre, avec occupation suffisante;
- scènes revérifiées par le validateur strict, qui conserve la similarité bloquante.

`tooling/boost_visual_depth.py` applique trois tons aux surfaces volumétriques, traits renforcés, lueur légère aux arêtes principales, ombre douce sous la scène, échelle adaptée à la zone sûre et agrandissement des étiquettes. Les compositions et leurs éléments centraux sont conservés; la revue par lot vérifie les répétitions et la hiérarchie visuelle.

## Suivi des lots de 10

| Lot | Dessins | État |
|---|---|---|
| 1 | CPU-001–010 | Revu au rendu 390 px; contraste 3.2:1+, faces trois tons, étiquettes 13.8–14.6 px, ombre douce et validateur strict passent; PR [#47](https://github.com/initDV/atlas/pull/47) fusionnée, CI et Chromium mobile verts |
| 2 | CPU-011–020 | Revu à 390 px, dont la référence CPU-019; audit contrast/relief et validateur strict verts; PR [#48](https://github.com/initDV/atlas/pull/48) fusionnée, CI et Chromium mobile verts |
| 3 | CPU-021–030 | Rendu 390 px examiné; audit contrast/relief et validateur strict passent; PR [#50](https://github.com/initDV/atlas/pull/50) fusionnée, CI et Chromium mobile verts |
| 4 | CPU-031–040 | Rendus 390 px et audit strict réussis; PR [#51](https://github.com/initDV/atlas/pull/51) fusionnée après CI mobile |
| 5 | CPU-041–050 | 10 rendus/audits réussis; PR [#52](https://github.com/initDV/atlas/pull/52) fusionnée après CI Chromium mobile |
| 6 | CPU-051–060 | Rendus 390 px/audits verts; CPU-054 avec composition orbitale distincte; PR [#53](https://github.com/initDV/atlas/pull/53) fusionnée après CI mobile |
| 7 | CPU-061–070 | Rendus 390 px examinés; audit contraste/relief et validateur strict verts, 15 tests passés; PR [#54](https://github.com/initDV/atlas/pull/54) fusionnée après CI mobile |
| 8 | CPU-071–080 | Rendus 390 px examinés; audit contraste/relief et validateur strict verts; PR [#55](https://github.com/initDV/atlas/pull/55) fusionnée après CI mobile |
| 9 | CPU-081–090 | Rendus 390 px examinés; audit contraste/relief et validateur strict verts; PR [#56](https://github.com/initDV/atlas/pull/56) fusionnée après CI mobile |
| 10 | CPU-091–100 | Rendus 390 px examinés; audit contraste/relief et validateur strict verts; PR [#57](https://github.com/initDV/atlas/pull/57) fusionnée après CI mobile |

## Publication finale du pack

Après l’intégration des 100 illustrations, le workflow manuel [#57](https://github.com/initDV/atlas/actions/runs/48978025532) a reconstruit le pack et remplacé le ZIP/index de la Release de test [v0.7.0-rc.1](https://github.com/initDV/atlas/releases/tag/v0.7.0-rc.1). Validation du corpus, vérification de l’archive, téléchargement de contrôle des deux assets, comparaison octet à octet et contrôle SHA-256 : réussis.

- ZIP : [001-processeur-v0.7.0.zip](https://github.com/initDV/atlas/releases/download/v0.7.0-rc.1/001-processeur-v0.7.0.zip) — **305 168 octets** (≈298 KiB)
- Index : [packs-index.json](https://github.com/initDV/atlas/releases/download/v0.7.0-rc.1/packs-index.json)
- SHA-256 : `ada7ed890b20ea4744fe9cf307deeb1b93ea49eb49abfe06c0fa87153a4ec8d4`

Passe de domaine 1 terminée (100/100, dix lots fusionnés, CI mobile verte). Le domaine 2 reste en attente d’un accord explicite de l’utilisateur.

## Release stable v0.7.0

À la demande de l’utilisateur, le pack est publié dans la Release stable [v0.7.0](https://github.com/initDV/atlas/releases/tag/v0.7.0), marquée non-prérelease. La correction d’index complet et auto-descriptif a été intégrée par la PR [#62](https://github.com/initDV/atlas/pull/62); le workflow final [#48983474516](https://github.com/initDV/atlas/actions/runs/48983474516) a republié tous les assets stables, les a téléchargés et comparés octet à octet.

- **Adresse stable fixe du ZIP** : https://github.com/initDV/atlas/releases/latest/download/001-processeur-latest.zip
- **Adresse stable fixe de l’index** : https://github.com/initDV/atlas/releases/latest/download/packs-index.json
- Téléchargements épinglés à v0.7.0 : [ZIP versionné](https://github.com/initDV/atlas/releases/download/v0.7.0/001-processeur-v0.7.0.zip) · [index](https://github.com/initDV/atlas/releases/download/v0.7.0/packs-index.json)
- ZIP : **305 168 octets**, SHA-256 `ada7ed890b20ea4744fe9cf307deeb1b93ea49eb49abfe06c0fa87153a4ec8d4`.

L’index présente maintenant `title_fr: "Processeur"` et l’URL stable du ZIP. `catalog/packs-index.json` est identique octet à octet à l’index généré et téléversé. Empreinte SHA-256 de l’index : `d991ede1bb6b29e4576a7782fa3df1479c99aa974eb9b7bfe48cd605da2e3f9c`. Le contenu publié confirme `size_bytes: 305168` et le SHA-256 du ZIP ci-dessus. Le workflow construit un ZIP et un alias stable par domaine présent dans `catalog/domains.json`, puis inclut tous ces domaines dans le même index et la même Release. L’API confirme que v0.7.0 est la dernière Release stable et que les trois assets sont téléversés.
