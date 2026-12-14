# Domaine 004 — Réseaux et télécommunications : recherche du lot 04

**NET-031 à NET-040.** Les scènes sont originales et redessinées en perspective à partir des concepts ci-dessous; aucune image de référence n’est incorporée.

## Références consultées

- [IETF RFC 2328 — OSPF Version 2](https://www.rfc-editor.org/rfc/rfc2328) — source technique consultée pour les mécanismes et limites du lot.
- [IETF RFC 4271 — Border Gateway Protocol 4](https://www.rfc-editor.org/rfc/rfc4271) — source technique consultée pour les mécanismes et limites du lot.
- [IETF RFC 9293 — Transmission Control Protocol](https://www.rfc-editor.org/rfc/rfc9293) — source technique consultée pour les mécanismes et limites du lot.
- [IETF RFC 768 — User Datagram Protocol](https://www.rfc-editor.org/rfc/rfc768) — source technique consultée pour les mécanismes et limites du lot.

## Notes sujet par sujet

### NET-031 — DNS et résolution de noms
- **Concept retenu :** le DNS associe des noms à des données publiées dans une hiérarchie distribuée, avec cache et durée de vie.
- **Précaution :** L’adressage et le routage sont illustrés avec des exemples pédagogiques. Les routes effectivement retenues dépendent des tables disponibles, politiques, métriques et états locaux.
- **Choix visuel original :** Le résolveur suit la hiérarchie DNS jusqu’à une réponse autoritaire. Repère rendu : `Client → DNS → Autorité`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-032 — Résolveur récursif et serveur faisant autorité
- **Concept retenu :** le résolveur recherche une réponse pour un client; le serveur autoritaire publie les données d’une zone.
- **Précaution :** L’adressage et le routage sont illustrés avec des exemples pédagogiques. Les routes effectivement retenues dépendent des tables disponibles, politiques, métriques et états locaux.
- **Choix visuel original :** Les différents types DNS publient adresse IPv4, adresse IPv6 ou alias. Repère rendu : `A → AAAA → CNAME`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-033 — DHCP et attribution IPv4
- **Concept retenu :** DHCP peut fournir adresse et paramètres réseau via un échange de messages avec durée de bail.
- **Précaution :** L’adressage et le routage sont illustrés avec des exemples pédagogiques. Les routes effectivement retenues dépendent des tables disponibles, politiques, métriques et états locaux.
- **Choix visuel original :** Le résolveur récursif interroge les serveurs jusqu’à la zone faisant autorité. Repère rendu : `Récursif → résolution → Autoritaire`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-034 — NAT et traduction d’adresses
- **Concept retenu :** un dispositif modifie des champs de paquets selon une table; NAT n’est pas, en soi, un pare-feu.
- **Précaution :** L’adressage et le routage sont illustrés avec des exemples pédagogiques. Les routes effectivement retenues dépendent des tables disponibles, politiques, métriques et états locaux.
- **Choix visuel original :** Discover, Offer, Request et Acknowledge illustrent l’attribution DHCPv4 d’un bail. Repère rendu : `Découverte → DORA → Bail`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-035 — HTTP et échange requête-réponse
- **Concept retenu :** HTTP structure des requêtes et réponses applicatives; son transport sous-jacent dépend de la version.
- **Précaution :** L’adressage et le routage sont illustrés avec des exemples pédagogiques. Les routes effectivement retenues dépendent des tables disponibles, politiques, métriques et états locaux.
- **Choix visuel original :** Le client envoie une requête HTTP et le serveur renvoie une réponse structurée. Repère rendu : `Requête → HTTP → Réponse`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-036 — Cellule Wi-Fi et point d’accès
- **Concept retenu :** un point d’accès coordonne des stations sur un réseau sans fil local selon le mode et la configuration.
- **Précaution :** L’adressage et le routage sont illustrés avec des exemples pédagogiques. Les routes effectivement retenues dépendent des tables disponibles, politiques, métriques et états locaux.
- **Choix visuel original :** Les stations échangent avec le point d’accès sur un canal radio partagé. Repère rendu : `Stations → point d’accès → Canal`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-037 — Canaux et largeur de canal Wi-Fi
- **Concept retenu :** les canaux occupent des bandes qui se chevauchent ou non selon la région, la bande et la norme.
- **Précaution :** L’adressage et le routage sont illustrés avec des exemples pédagogiques. Les routes effectivement retenues dépendent des tables disponibles, politiques, métriques et états locaux.
- **Choix visuel original :** Les canaux occupent le spectre selon leur largeur et leur recouvrement. Repère rendu : `Canal 1 → spectre → Canal 6`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-038 — CSMA/CA et accès radio
- **Concept retenu :** Wi-Fi coordonne l’accès au médium partagé par écoute et évitement de collisions, sans garantir l’absence de collisions.
- **Précaution :** L’adressage et le routage sont illustrés avec des exemples pédagogiques. Les routes effectivement retenues dépendent des tables disponibles, politiques, métriques et états locaux.
- **Choix visuel original :** Une station écoute le médium et attend un délai aléatoire avant de transmettre. Repère rendu : `Écoute → CSMA/CA → Attente`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-039 — Itinérance entre points d’accès
- **Concept retenu :** un client peut changer de point d’accès; le moment et la fluidité dépendent du client, du réseau et des mécanismes utilisés.
- **Précaution :** L’adressage et le routage sont illustrés avec des exemples pédagogiques. Les routes effectivement retenues dépendent des tables disponibles, politiques, métriques et états locaux.
- **Choix visuel original :** Le client réassocie son lien radio à un autre point d’accès du réseau. Repère rendu : `AP 1 → itinérance → AP 2`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-040 — Réseau cellulaire et cellules
- **Concept retenu :** les stations de base desservent des zones radio qui se chevauchent; couverture et capacité dépendent du déploiement.
- **Précaution :** L’adressage et le routage sont illustrés avec des exemples pédagogiques. Les routes effectivement retenues dépendent des tables disponibles, politiques, métriques et états locaux.
- **Choix visuel original :** La station radio relaie le trafic mobile vers le cœur de réseau. Repère rendu : `Cellule → mobile → Cœur`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

## Revue visuelle et contrôles

Les dix fichiers SVG du lot ont été rendus séparément en vignettes 240 × 150 et examinés individuellement. Les scènes comportent des objets isométriques originaux; aucune image externe n’est incorporée. La validation Atlas complète couvre 350 hologrammes dans 4 domaines, et l’audit 390 px de contraste et de relief passe pour les 50 SVG de ce domaine.
