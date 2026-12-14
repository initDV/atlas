# Domaine 004 — Réseaux et télécommunications : recherche du lot 04

**NET-031 à NET-040.** Les scènes sont originales et redessinées en perspective à partir des concepts ci-dessous; aucune image de référence n’est incorporée.

## Références consultées

- [IETF RFC 1034 — Domain Names: Concepts and Facilities](https://www.rfc-editor.org/rfc/rfc1034) — source technique consultée pour les mécanismes et limites du lot.
- [IETF RFC 1035 — Domain Names: Implementation and Specification](https://www.rfc-editor.org/rfc/rfc1035) — source technique consultée pour les mécanismes et limites du lot.
- [IETF RFC 7766 — DNS Transport over TCP](https://www.rfc-editor.org/rfc/rfc7766) — source technique consultée pour les mécanismes et limites du lot.
- [IETF RFC 9210 — DNS Transport over TCP: Operational Requirements](https://www.rfc-editor.org/rfc/rfc9210) — source technique consultée pour les mécanismes et limites du lot.
- [IETF RFC 2131 — Dynamic Host Configuration Protocol](https://www.rfc-editor.org/rfc/rfc2131) — source technique consultée pour les mécanismes et limites du lot.
- [IETF RFC 3022 — Traditional IP Network Address Translator](https://www.rfc-editor.org/rfc/rfc3022) — source technique consultée pour les mécanismes et limites du lot.
- [IETF RFC 9110 — HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110) — source technique consultée pour les mécanismes et limites du lot.
- [IETF RFC 9112 — HTTP/1.1](https://www.rfc-editor.org/rfc/rfc9112) — source technique consultée pour les mécanismes et limites du lot.
- [IETF RFC 9113 — HTTP/2](https://www.rfc-editor.org/rfc/rfc9113) — source technique consultée pour les mécanismes et limites du lot.
- [IETF RFC 9114 — HTTP/3](https://www.rfc-editor.org/rfc/rfc9114) — source technique consultée pour les mécanismes et limites du lot.
- [IEEE 802.11-2024 — active Wireless LAN MAC/PHY standard](https://standards.ieee.org/ieee/802.11/10548/) — source technique consultée pour les mécanismes et limites du lot.
- [3GPP — Specifications and technical reports](https://www.3gpp.org/specifications-technologies/specifications-by-series) — source technique consultée pour les mécanismes et limites du lot.

**Actualité / portée normative :** État IEEE vérifié sur la page IEEE SA : la base active WLAN est IEEE 802.11-2024, avec amendements publiés jusqu’en 2025. Les spécifications 3GPP sont organisées en séries et releases; préciser une release pour toute affirmation propre à une génération mobile.

## Notes sujet par sujet

### NET-031 — DNS et résolution de noms
- **Concept retenu :** le DNS associe des noms à des données publiées dans une hiérarchie distribuée, avec cache et durée de vie.
- **Référence(s) directe(s) :** [RFC 1034 — DNS Concepts and Facilities](https://www.rfc-editor.org/rfc/rfc1034), [RFC 1035 — DNS Implementation and Specification](https://www.rfc-editor.org/rfc/rfc1035)
- **Vérification et limite :** DNS publie différents types de données dans des zones; les réponses peuvent venir du cache et leur durée dépend des TTL, pas seulement d’une résolution nom-vers-IP.
- **Choix visuel original :** Le résolveur suit la hiérarchie DNS jusqu’à une réponse autoritaire. Repère rendu : `Client → DNS → Autorité`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-032 — Résolveur récursif et serveur faisant autorité
- **Concept retenu :** le résolveur recherche une réponse pour un client; le serveur autoritaire publie les données d’une zone.
- **Référence(s) directe(s) :** [RFC 1034 — DNS Concepts and Facilities](https://www.rfc-editor.org/rfc/rfc1034), [RFC 1035 — DNS Implementation and Specification](https://www.rfc-editor.org/rfc/rfc1035)
- **Vérification et limite :** Un résolveur récursif agit pour le client, tandis qu’un serveur autoritaire répond pour ses zones; récursivité et autorité sont des rôles distincts.
- **Choix visuel original :** Le résolveur récursif consulte la hiérarchie DNS puis répond au client avec des données obtenues de la zone faisant autorité. Repère rendu : `Client → résolveur → Autorité`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-033 — DHCP et attribution IPv4
- **Concept retenu :** DHCP peut fournir adresse et paramètres réseau via un échange de messages avec durée de bail.
- **Référence(s) directe(s) :** [RFC 2131 — Dynamic Host Configuration Protocol](https://www.rfc-editor.org/rfc/rfc2131)
- **Vérification et limite :** DORA décrit l’échange DHCPv4 initial fréquent; renouvellement, relais et états existants modifient le parcours, et DHCP n’authentifie pas à lui seul le client.
- **Choix visuel original :** Discover, Offer, Request et Acknowledge illustrent l’attribution initiale d’un bail DHCPv4. Repère rendu : `Client → DHCPv4 → Serveur`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-034 — NAT et traduction d’adresses
- **Concept retenu :** un dispositif modifie des champs de paquets selon une table; NAT n’est pas, en soi, un pare-feu.
- **Référence(s) directe(s) :** [RFC 3022 — Traditional IP Network Address Translator](https://www.rfc-editor.org/rfc/rfc3022)
- **Vérification et limite :** NAT peut traduire adresses et, dans NAPT, ports; cela ne constitue pas une politique de filtrage et ne doit pas être présenté comme un pare-feu.
- **Choix visuel original :** Un équipement traduit des adresses et éventuellement des ports selon son état de traduction. Repère rendu : `Privé → NAT/PAT → Public`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-035 — HTTP et échange requête-réponse
- **Concept retenu :** HTTP structure des requêtes et réponses applicatives; son transport sous-jacent dépend de la version.
- **Référence(s) directe(s) :** [RFC 9110 — HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110), [RFC 9112 — HTTP/1.1](https://www.rfc-editor.org/rfc/rfc9112), [RFC 9113 — HTTP/2](https://www.rfc-editor.org/rfc/rfc9113), [RFC 9114 — HTTP/3](https://www.rfc-editor.org/rfc/rfc9114)
- **Vérification et limite :** RFC 9110 décrit la sémantique HTTP, pas toutes les couches de transport et formats: HTTP/1.1, HTTP/2 et HTTP/3 ont des spécifications complémentaires.
- **Choix visuel original :** Le client envoie une requête HTTP et le serveur renvoie une réponse structurée. Repère rendu : `Requête → HTTP → Réponse`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-036 — Cellule Wi-Fi et point d’accès
- **Concept retenu :** un point d’accès relie des stations au réseau local en mode infrastructure; les échanges et fonctions dépendent du standard et de la configuration.
- **Référence(s) directe(s) :** [IEEE 802.11-2024 — active Wireless LAN MAC/PHY standard](https://standards.ieee.org/ieee/802.11/10548/)
- **Vérification et limite :** Un point d’accès relie des stations Wi-Fi à un réseau en mode infrastructure; le partage du médium est distribué et dépend du mode et de la configuration.
- **Choix visuel original :** Les stations échangent avec le point d’accès sur un canal radio partagé. Repère rendu : `Stations → point d’accès → Canal`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-037 — Canaux et largeur de canal Wi-Fi
- **Concept retenu :** les canaux occupent des bandes qui se chevauchent ou non selon la région, la bande et la norme.
- **Référence(s) directe(s) :** [IEEE 802.11-2024 — active Wireless LAN MAC/PHY standard](https://standards.ieee.org/ieee/802.11/10548/)
- **Vérification et limite :** Canaux et largeurs disponibles dépendent de la bande, du domaine réglementaire et de la génération Wi-Fi; le recouvrement représenté n’est pas universel. La référence de base actuelle est IEEE 802.11-2024, active avec amendements publiés jusqu’en 2025.
- **Choix visuel original :** Les canaux occupent le spectre selon leur largeur et leur recouvrement. Repère rendu : `Canal 1 → spectre → Canal 6`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-038 — CSMA/CA et accès radio
- **Concept retenu :** Wi-Fi coordonne l’accès au médium partagé par écoute et évitement de collisions, sans garantir l’absence de collisions.
- **Référence(s) directe(s) :** [IEEE 802.11-2024 — active Wireless LAN MAC/PHY standard](https://standards.ieee.org/ieee/802.11/10548/)
- **Vérification et limite :** L’écoute et le backoff réduisent les collisions en Wi-Fi, sans les éliminer; nœuds cachés, bruit et retransmissions restent possibles.
- **Choix visuel original :** Une station écoute le médium et attend un délai aléatoire avant de transmettre. Repère rendu : `Écoute → CSMA/CA → Attente`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-039 — Itinérance entre points d’accès
- **Concept retenu :** un client peut changer de point d’accès; le moment et la fluidité dépendent du client, du réseau et des mécanismes utilisés.
- **Référence(s) directe(s) :** [IEEE 802.11-2024 — active Wireless LAN MAC/PHY standard](https://standards.ieee.org/ieee/802.11/10548/)
- **Vérification et limite :** Le client joue généralement un rôle central dans le choix de l’AP; les mécanismes d’assistance à l’itinérance et leur disponibilité varient.
- **Choix visuel original :** Le client réassocie son lien radio à un autre point d’accès du réseau. Repère rendu : `AP 1 → itinérance → AP 2`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-040 — Réseau cellulaire et cellules
- **Concept retenu :** les stations de base desservent des zones radio qui se chevauchent; couverture et capacité dépendent du déploiement.
- **Référence(s) directe(s) :** [3GPP — specifications by series](https://www.3gpp.org/specifications-technologies/specifications-by-series)
- **Vérification et limite :** Les réseaux cellulaires diffèrent selon génération et déploiement; la portée/capacité d’une cellule et les fonctions du cœur ne sont pas constantes.
- **Choix visuel original :** La station radio relaie le trafic mobile vers le cœur de réseau. Repère rendu : `Cellule → mobile → Cœur`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

## Revue visuelle et contrôles

Les dix fichiers SVG du lot ont été rendus séparément en vignettes 240 × 150 et examinés individuellement. Les scènes comportent des objets isométriques originaux; aucune image externe n’est incorporée. La validation Atlas complète couvre 350 hologrammes dans 4 domaines, et l’audit 390 px de contraste et de relief passe pour les 50 SVG de ce domaine.
