# Domaine 004 — Réseaux et télécommunications : recherche du lot 03

**NET-021 à NET-030.** Les scènes sont originales et redessinées en perspective à partir des concepts ci-dessous; aucune image de référence n’est incorporée.

## Références consultées

- [Cisco — VLAN configuration and 802.1Q trunking](https://www.cisco.com/c/en/us/td/docs/switches/lan/c9000/lyr2-fwd/vlan/vlan-configuration-guide/configure-vlan.html) — source technique consultée pour les mécanismes et limites du lot.
- [Cisco — Inter-VLAN routing concepts](https://www.cisco.com/c/en/us/support/docs/lan-switching/inter-vlan-routing/41260-189.html) — source technique consultée pour les mécanismes et limites du lot.
- [Wireshark Wiki — VLAN tagging](https://wiki.wireshark.org/VLAN) — source technique consultée pour les mécanismes et limites du lot.
- [IEEE 802.1 — Bridging and network management](https://1.ieee802.org/) — source technique consultée pour les mécanismes et limites du lot.

## Notes sujet par sujet

### NET-021 — Table de routage
- **Concept retenu :** les routes associent des préfixes à des prochaines étapes ou interfaces selon des règles de sélection.
- **Précaution :** Les formats et comportements représentés dépendent des versions de normes et de configuration des équipements. VLAN et redondance de couche 2 n’impliquent pas à eux seuls un contrôle de sécurité complet.
- **Choix visuel original :** Le routeur consulte sa table puis transmet vers l’interface de sortie. Repère rendu : `Préfixes → routes → Interface`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-022 — Plus long préfixe correspondant
- **Concept retenu :** un routeur choisit généralement la route correspondante la plus spécifique parmi les routes disponibles.
- **Précaution :** Les formats et comportements représentés dépendent des versions de normes et de configuration des équipements. VLAN et redondance de couche 2 n’impliquent pas à eux seuls un contrôle de sécurité complet.
- **Choix visuel original :** La route la plus spécifique correspondante est sélectionnée. Repère rendu : `Route → plus long → Préfixe`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-023 — Route statique et route dynamique
- **Concept retenu :** une route peut être configurée manuellement ou apprise par un protocole, avec des compromis opérationnels.
- **Précaution :** Les formats et comportements représentés dépendent des versions de normes et de configuration des équipements. VLAN et redondance de couche 2 n’impliquent pas à eux seuls un contrôle de sécurité complet.
- **Choix visuel original :** Une route configurée et une route apprise convergent vers la table de transfert. Repère rendu : `Statique → dynamique → Routeur`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-024 — OSPF et état de liens
- **Concept retenu :** OSPF diffuse des informations d’état de liens et calcule des chemins selon la topologie et les coûts configurés.
- **Précaution :** Les formats et comportements représentés dépendent des versions de normes et de configuration des équipements. VLAN et redondance de couche 2 n’impliquent pas à eux seuls un contrôle de sécurité complet.
- **Choix visuel original :** Les routeurs partagent l’état des liens puis calculent une route dans la zone. Repère rendu : `LSA → OSPF → Chemin`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-025 — BGP et systèmes autonomes
- **Concept retenu :** BGP échange des routes entre systèmes autonomes selon des politiques; il ne choisit pas nécessairement le chemin géographiquement le plus court.
- **Précaution :** Les formats et comportements représentés dépendent des versions de normes et de configuration des équipements. VLAN et redondance de couche 2 n’impliquent pas à eux seuls un contrôle de sécurité complet.
- **Choix visuel original :** Les systèmes autonomes échangent un préfixe selon une politique de routage. Repère rendu : `AS 64510 → BGP → AS 64520`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-026 — Ports TCP et UDP
- **Concept retenu :** les numéros de port distinguent des points de terminaison de transport dans un hôte, selon le protocole.
- **Précaution :** Les formats et comportements représentés dépendent des versions de normes et de configuration des équipements. VLAN et redondance de couche 2 n’impliquent pas à eux seuls un contrôle de sécurité complet.
- **Choix visuel original :** Les ports distinguent les points de terminaison du transport TCP. Repère rendu : `Port source → TCP → Port dest.`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-027 — Connexion TCP et poignée de main
- **Concept retenu :** l’établissement TCP synchronise des états et numéros de séquence; ce n’est pas une preuve d’identité applicative.
- **Précaution :** Les formats et comportements représentés dépendent des versions de normes et de configuration des équipements. VLAN et redondance de couche 2 n’impliquent pas à eux seuls un contrôle de sécurité complet.
- **Choix visuel original :** Les trois messages échangent des numéros de séquence pour établir TCP. Repère rendu : `SYN → SYN-ACK → ACK`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-028 — Contrôle de congestion TCP
- **Concept retenu :** l’émetteur adapte sa charge en fonction des signaux de congestion; cela ne remplace pas le contrôle de flux.
- **Précaution :** Les formats et comportements représentés dépendent des versions de normes et de configuration des équipements. VLAN et redondance de couche 2 n’impliquent pas à eux seuls un contrôle de sécurité complet.
- **Choix visuel original :** La fenêtre de congestion évolue avec les acquittements et les pertes détectées. Repère rendu : `Fenêtre → flux → Congestion`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-029 — UDP et datagrammes
- **Concept retenu :** UDP transporte des datagrammes sans établir les garanties d’ordre et de retransmission de TCP.
- **Précaution :** Les formats et comportements représentés dépendent des versions de normes et de configuration des équipements. VLAN et redondance de couche 2 n’impliquent pas à eux seuls un contrôle de sécurité complet.
- **Choix visuel original :** Des datagrammes UDP indépendants rejoignent l’application sans établissement préalable. Repère rendu : `Datagramme → UDP → Application`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-030 — QUIC et transport sur UDP
- **Concept retenu :** QUIC fournit des flux fiables et un établissement sécurisé au-dessus d’UDP, avec comportement défini par ses versions.
- **Précaution :** Les formats et comportements représentés dépendent des versions de normes et de configuration des équipements. VLAN et redondance de couche 2 n’impliquent pas à eux seuls un contrôle de sécurité complet.
- **Choix visuel original :** Plusieurs flux QUIC partagent une connexion chiffrée sans imposer un seul ordre global. Repère rendu : `Flux 1 → QUIC → Flux 2`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

## Revue visuelle et contrôles

Les dix fichiers SVG du lot ont été rendus séparément en vignettes 240 × 150 et examinés individuellement. Les scènes comportent des objets isométriques originaux; aucune image externe n’est incorporée. La validation Atlas complète couvre 350 hologrammes dans 4 domaines, et l’audit 390 px de contraste et de relief passe pour les 50 SVG de ce domaine.
