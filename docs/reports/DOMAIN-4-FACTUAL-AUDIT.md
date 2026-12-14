# Domaine 004 — Synthèse de la revue factuelle et normative

**Revue au 11 décembre 2026 — 50 sujets, NET-001 à NET-050.**

## Résultat

Les 50 entrées ont été confrontées individuellement entre le titre et le résumé dans `sujets.md`, les métadonnées JSON (titre, description, déclencheur et animation), les repères de l’illustration SVG et les sources directes. Les cinq rapports ci-dessous conservent, pour chacun des sujets, le concept retenu, une ou plusieurs références directes et une précision ou limite technique. Les illustrations ont également été revues quant à leur correspondance avec le sujet; les corrections ci-dessous ont été appliquées.

## Incohérences trouvées et corrigées

- **NET-009 — Fibre monomode/multimode :** l’illustration montrait une fibre générique et ne distinguait pas les deux modes. Elle compare maintenant un trajet représenté rectiligne et plusieurs trajets dans la fibre multimode; les repères et l’animation ont été précisés. La portée reste dépendante de la fibre et des optiques compatibles.
- **NET-019 — Paquet IPv6 :** l’illustration montrait par erreur un échange Neighbor Discovery. Elle représente maintenant un paquet avec en-tête IPv6, en-tête d’extension et données; l’animation a été rectifiée.
- **NET-032 à NET-034 :** les visuels DNS A/AAAA/CNAME, résolution itérative et DORA étaient décalés d’un sujet par rapport aux titres. Ils ont été réalignés respectivement sur **résolveur récursif/autorité DNS**, **attribution DHCPv4 (DORA)** et **traduction NAT/PAT**. Métadonnées et descriptions d’animation sont synchronisées.
- **NET-036 — Point d’accès Wi-Fi :** « coordonne les stations » était trop catégorique pour décrire les mécanismes d’accès distribué; le résumé parle maintenant de liaison des stations au réseau en mode infrastructure.
- **Rapports de recherche :** les références des lots 04 et 05 étaient attribuées à des sujets différents de ceux qu’elles documentaient, et plusieurs précautions étaient des avertissements génériques hors sujet. Les références sont maintenant regroupées par sujets réels et chaque fiche contient une référence directe ainsi qu’une limite propre au concept.

## Actualité normative vérifiée

- **TLS 1.3 :** le RFC Editor indique que **RFC 9846 (juillet 2026)** spécifie TLS 1.3 et **obsolète RFC 8446**. RFC 9525 complète ce sujet pour la vérification de l’identité du service. Le rapport ne présente donc plus RFC 8446 comme référence actuelle.
- **IEEE pontage/VLAN :** la page IEEE SA indique **IEEE 802.1Q-2022** actif, avec amendements publiés jusqu’à **802.1Qdy-2025**.
- **IEEE agrégation :** la page IEEE SA indique **IEEE 802.1AX-2020** actif et répertorie **802.1AXdz-2025**.
- **IEEE WLAN :** la page IEEE SA indique **IEEE 802.11-2024** actif et recense des amendements jusqu’à **802.11bk-2025**.
- **TCP congestion :** RFC 9438 spécifie CUBIC et met à jour RFC 5681; les algorithmes présents restent dépendants des implémentations.
- **HTTP :** RFC 9110 est utilisé pour la sémantique commune, avec RFC 9112, 9113 et 9114 pour distinguer HTTP/1.1, HTTP/2 et HTTP/3.
- **Réseaux cellulaires :** les références 3GPP sont organisées par séries et releases; les rapports signalent qu’une affirmation propre à une génération doit nommer la release pertinente plutôt que supposer une spécification unique.

Les documents de base cités sont des points d’ancrage pour les notions représentées, non une liste exhaustive de toutes les extensions, profils, errata ou règles réglementaires propres à un déploiement. Les rapports mentionnent les cas où la configuration, la version, la région ou l’implémentation change le résultat.

## Rapports individuels

- [Lot 01 — NET-001 à NET-010](DOMAIN-4-RESEARCH-BATCH-01.md)
- [Lot 02 — NET-011 à NET-020](DOMAIN-4-RESEARCH-BATCH-02.md)
- [Lot 03 — NET-021 à NET-030](DOMAIN-4-RESEARCH-BATCH-03.md)
- [Lot 04 — NET-031 à NET-040](DOMAIN-4-RESEARCH-BATCH-04.md)
- [Lot 05 — NET-041 à NET-050](DOMAIN-4-RESEARCH-BATCH-05.md)

## Contrôles après corrections

- `python tooling/validate_atlas.py` — 400 hologrammes dans 5 domaines.
- `python tooling/build_domain_catalogs.py --check` — 5 catalogues vérifiés.
- `python tooling/audit_visual_quality.py domains/004-reseaux/holograms/*.svg` — les 50 SVG passent le contrôle de contraste à 390 px et de relief; les SVG retouchés ont été contrôlés de nouveau.
- Vérification des références des 50 fiches : identifiants consécutifs, métadonnées et SVG associés, 10 fiches et au moins une référence directe dans chaque rapport.
