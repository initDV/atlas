# Domaine 004 — Réseaux et télécommunications : recherche du lot 02

**NET-011 à NET-020.** Les scènes sont originales et redessinées en perspective à partir des concepts ci-dessous; aucune image de référence n’est incorporée.

## Références consultées

- [IEEE 802.3 — Ethernet working group](https://www.ieee802.org/3/) — source technique consultée pour les mécanismes et limites du lot.
- [IEEE 802.1Q-2022 — active Bridges and Bridged Networks standard (amended through 2025)](https://standards.ieee.org/ieee/802.1q/10323/) — source technique consultée pour les mécanismes et limites du lot.
- [IEEE 802.1AX-2020 — active Link Aggregation standard (amendment 802.1AXdz-2025)](https://standards.ieee.org/ieee/802.1AX/6768/) — source technique consultée pour les mécanismes et limites du lot.
- [IETF RFC 4632 — Classless Inter-domain Routing (CIDR)](https://www.rfc-editor.org/rfc/rfc4632) — source technique consultée pour les mécanismes et limites du lot.
- [IETF RFC 791 — Internet Protocol (IPv4)](https://www.rfc-editor.org/rfc/rfc791) — source technique consultée pour les mécanismes et limites du lot.
- [IETF RFC 8200 — Internet Protocol, Version 6](https://www.rfc-editor.org/rfc/rfc8200) — source technique consultée pour les mécanismes et limites du lot.
- [IETF RFC 826 — Address Resolution Protocol](https://www.rfc-editor.org/rfc/rfc826) — source technique consultée pour les mécanismes et limites du lot.
- [IETF RFC 4861 — Neighbor Discovery for IPv6](https://www.rfc-editor.org/rfc/rfc4861) — source technique consultée pour les mécanismes et limites du lot.

**Actualité / portée normative :** État IEEE vérifié sur les pages IEEE SA : IEEE 802.1Q-2022 est actif avec amendements jusqu’à 802.1Qdy-2025; IEEE 802.1AX-2020 est actif et répertorie l’amendement 802.1AXdz-2025.

## Notes sujet par sujet

### NET-011 — Trame Ethernet
- **Concept retenu :** les adresses MAC, le type/longueur et les données structurent une trame locale avec contrôle d’intégrité.
- **Référence(s) directe(s) :** [IEEE 802.3 — Ethernet working group](https://www.ieee802.org/3/)
- **Vérification et limite :** Les formats de trame Ethernet dépendent de l’encapsulation (Ethernet II ou IEEE 802.3); le FCS n’est pas toujours visible au point de capture.
- **Choix visuel original :** La trame passe de l’adresse source au contrôle d’intégrité de fin. Repère rendu : `Trame → MAC → FCS`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-012 — Commutateur et apprentissage MAC
- **Concept retenu :** un commutateur apprend les adresses sources et transfère les trames selon sa table et le domaine de diffusion.
- **Référence(s) directe(s) :** [IEEE 802.1Q-2022 — active Bridges and Bridged Networks standard](https://standards.ieee.org/ieee/802.1q/10323/)
- **Vérification et limite :** L’apprentissage MAC se fait dans un domaine de pont/VLAN; les destinations inconnues et diffusions peuvent être inondées selon la configuration.
- **Choix visuel original :** Le commutateur apprend la source puis transmet la trame vers le port appris. Repère rendu : `Entrée → table MAC → Sortie`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-013 — VLAN 802.1Q
- **Concept retenu :** une étiquette associe une trame à un VLAN sur les liens configurés pour transporter plusieurs VLAN.
- **Référence(s) directe(s) :** [IEEE 802.1Q-2022 — active Bridges and Bridged Networks standard](https://standards.ieee.org/ieee/802.1q/10323/)
- **Vérification et limite :** Une étiquette 802.1Q apparaît selon le type de port et la configuration; un VLAN sépare des domaines de couche 2 mais n’est pas à lui seul une barrière de sécurité.
- **Choix visuel original :** Deux domaines VLAN restent séparés sur le lien étiqueté. Repère rendu : `VLAN 10 → 802.1Q → VLAN 20`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-014 — Spanning Tree
- **Concept retenu :** une famille de protocoles bloque certains chemins redondants pour obtenir une topologie logique sans boucle de couche 2.
- **Référence(s) directe(s) :** [IEEE 802.1Q-2022 — active Bridges and Bridged Networks standard](https://standards.ieee.org/ieee/802.1q/10323/)
- **Vérification et limite :** STP désigne une famille (notamment STP/RSTP/MSTP); le port bloqué et le temps de convergence varient selon la variante et la topologie. Référence IEEE de base : 802.1Q-2022, active avec amendements publiés jusqu’en 2025.
- **Choix visuel original :** Le protocole bloque un lien redondant pour supprimer la boucle de couche 2. Repère rendu : `Chemin actif → STP → Secours`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-015 — Agrégation de liens
- **Concept retenu :** plusieurs liens physiques peuvent être regroupés logiquement; répartition et résilience dépendent du protocole et du hachage.
- **Référence(s) directe(s) :** [IEEE 802.1AX-2020 — active Link Aggregation standard](https://standards.ieee.org/ieee/802.1AX/6768/)
- **Vérification et limite :** Un groupe LAG ne garantit pas qu’un flux unique utilise la somme des débits; la distribution par flux et les conditions de compatibilité sont déterminantes. IEEE 802.1AX-2020 reste actif avec amendement 802.1AXdz-2025.
- **Choix visuel original :** Plusieurs liaisons physiques forment un groupe logique redondant. Repère rendu : `Liens → agrégation → Groupe`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-016 — Préfixe CIDR
- **Concept retenu :** la longueur de préfixe distingue les bits réseau des bits hôte sans dépendre de classes historiques.
- **Référence(s) directe(s) :** [RFC 4632 — Classless Inter-domain Routing](https://www.rfc-editor.org/rfc/rfc4632)
- **Vérification et limite :** CIDR exprime une longueur de préfixe; l’interprétation réseau/hôte dépend du contexte et ne rétablit pas les classes IPv4 historiques.
- **Choix visuel original :** Le préfixe sépare les bits réseau des bits hôte dans le sous-réseau. Repère rendu : `Préfixe → CIDR → Hôtes`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-017 — Sous-réseau IPv4
- **Concept retenu :** un préfixe découpe un espace d’adresses en sous-réseaux; capacité et adresses réservées dépendent du contexte.
- **Référence(s) directe(s) :** [RFC 791 — Internet Protocol (IPv4)](https://www.rfc-editor.org/rfc/rfc791)
- **Vérification et limite :** Le nombre d’adresses IPv4 utilisables varie selon le préfixe et les règles; /31 et /32 ont des usages particuliers.
- **Choix visuel original :** Les hôtes locaux gardent leur trafic local et envoient le trafic distant à la passerelle. Repère rendu : `Sous-réseau → IPv4 → Routeur`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-018 — Passerelle par défaut
- **Concept retenu :** un hôte envoie à son routeur les paquets destinés à des réseaux qu’il ne connaît pas localement.
- **Référence(s) directe(s) :** [RFC 1122 — Requirements for Internet Hosts](https://www.rfc-editor.org/rfc/rfc1122), [RFC 1812 — Requirements for IPv4 Routers](https://www.rfc-editor.org/rfc/rfc1812)
- **Vérification et limite :** La passerelle par défaut est utilisée pour les destinations jugées hors lien; la décision dépend du masque/préfixe et des routes locales.
- **Choix visuel original :** Un paquet destiné au réseau extérieur traverse la passerelle par défaut. Repère rendu : `LAN → passerelle → WAN`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-019 — Paquet IPv6
- **Concept retenu :** IPv6 utilise des adresses de 128 bits et un en-tête de base avec des extensions définies séparément.
- **Référence(s) directe(s) :** [RFC 8200 — Internet Protocol, Version 6](https://www.rfc-editor.org/rfc/rfc8200)
- **Vérification et limite :** RFC 8200 définit des adresses IPv6 de 128 bits et un en-tête de base; les en-têtes d’extension éventuels suivent celui-ci. Le schéma a été corrigé pour montrer un paquet, et non NDP.
- **Choix visuel original :** Un paquet IPv6 transporte des adresses de 128 bits et peut être suivi d’en-têtes d’extension. Repère rendu : `IPv6 → en-tête → Extensions`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-020 — Neighbor Discovery
- **Concept retenu :** IPv6 utilise ICMPv6 Neighbor Discovery pour découvrir des voisins et certaines fonctions de configuration de lien.
- **Référence(s) directe(s) :** [RFC 4861 — Neighbor Discovery for IPv6](https://www.rfc-editor.org/rfc/rfc4861)
- **Vérification et limite :** Neighbor Discovery utilise ICMPv6 pour résoudre les voisins et découvrir des routeurs/préfixes; il remplace plusieurs fonctions IPv4, pas seulement ARP.
- **Choix visuel original :** Une sollicitation de voisin multicast reçoit une annonce IPv6 sur le lien local. Repère rendu : `Solicit. → NDP → Annonce`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

## Revue visuelle et contrôles

Les dix fichiers SVG du lot ont été rendus séparément en vignettes 240 × 150 et examinés individuellement. Les scènes comportent des objets isométriques originaux; aucune image externe n’est incorporée. La validation Atlas complète couvre 350 hologrammes dans 4 domaines, et l’audit 390 px de contraste et de relief passe pour les 50 SVG de ce domaine.
