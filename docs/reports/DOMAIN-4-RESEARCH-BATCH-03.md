# Domaine 004 — Réseaux et télécommunications : recherche du lot 03

**NET-021 à NET-030.** Les scènes sont originales et redessinées en perspective à partir des concepts ci-dessous; aucune image de référence n’est incorporée.

## Références consultées

- [IETF RFC 1812 — Requirements for IPv4 Routers](https://www.rfc-editor.org/rfc/rfc1812) — source technique consultée pour les mécanismes et limites du lot.
- [IETF RFC 2328 — OSPF Version 2](https://www.rfc-editor.org/rfc/rfc2328) — source technique consultée pour les mécanismes et limites du lot.
- [IETF RFC 4271 — Border Gateway Protocol 4](https://www.rfc-editor.org/rfc/rfc4271) — source technique consultée pour les mécanismes et limites du lot.
- [IETF RFC 6335 — Service Name and Transport Protocol Port Number Registry](https://www.rfc-editor.org/rfc/rfc6335) — source technique consultée pour les mécanismes et limites du lot.
- [IETF RFC 9293 — Transmission Control Protocol](https://www.rfc-editor.org/rfc/rfc9293) — source technique consultée pour les mécanismes et limites du lot.
- [IETF RFC 5681 — TCP Congestion Control](https://www.rfc-editor.org/rfc/rfc5681) — source technique consultée pour les mécanismes et limites du lot.
- [IETF RFC 9438 — CUBIC for Fast and Long-Distance Networks (updates RFC 5681)](https://www.rfc-editor.org/info/rfc9438/) — source technique consultée pour les mécanismes et limites du lot.
- [IETF RFC 768 — User Datagram Protocol](https://www.rfc-editor.org/rfc/rfc768) — source technique consultée pour les mécanismes et limites du lot.
- [IETF RFC 9000 — QUIC: A UDP-Based Multiplexed and Secure Transport](https://www.rfc-editor.org/rfc/rfc9000) — source technique consultée pour les mécanismes et limites du lot.

**Actualité / portée normative :** Pour le contrôle de congestion, RFC 9438 (CUBIC) est un standard qui met à jour RFC 5681; les algorithmes effectivement utilisés dépendent de l’implémentation.

## Notes sujet par sujet

### NET-021 — Table de routage
- **Concept retenu :** les routes associent des préfixes à des prochaines étapes ou interfaces selon des règles de sélection.
- **Référence(s) directe(s) :** [RFC 1812 — Requirements for IPv4 Routers](https://www.rfc-editor.org/rfc/rfc1812)
- **Vérification et limite :** Une table de routage contient des routes candidates; la décision de transfert dépend aussi des politiques, de la sélection de route et de l’état de l’interface.
- **Choix visuel original :** Le routeur consulte sa table puis transmet vers l’interface de sortie. Repère rendu : `Préfixes → routes → Interface`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-022 — Plus long préfixe correspondant
- **Concept retenu :** un routeur choisit généralement la route correspondante la plus spécifique parmi les routes disponibles.
- **Référence(s) directe(s) :** [RFC 1812 — Requirements for IPv4 Routers](https://www.rfc-editor.org/rfc/rfc1812)
- **Vérification et limite :** Le plus long préfixe choisit la route la plus spécifique parmi les routes applicables dans la table de transfert considérée; la politique peut réduire les candidates.
- **Choix visuel original :** La route la plus spécifique correspondante est sélectionnée. Repère rendu : `Route → plus long → Préfixe`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-023 — Route statique et route dynamique
- **Concept retenu :** une route peut être configurée manuellement ou apprise par un protocole, avec des compromis opérationnels.
- **Référence(s) directe(s) :** [RFC 1812 — Requirements for IPv4 Routers](https://www.rfc-editor.org/rfc/rfc1812)
- **Vérification et limite :** Une route apprise dynamiquement n’est pas nécessairement préférée à une route statique; préférence administrative, métriques et politique dépendent du système.
- **Choix visuel original :** Une route configurée et une route apprise convergent vers la table de transfert. Repère rendu : `Statique → dynamique → Routeur`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-024 — OSPF et état de liens
- **Concept retenu :** OSPF diffuse des informations d’état de liens et calcule des chemins selon la topologie et les coûts configurés.
- **Référence(s) directe(s) :** [RFC 2328 — OSPF Version 2](https://www.rfc-editor.org/rfc/rfc2328)
- **Vérification et limite :** RFC 2328 spécifie OSPFv2; les LSAs sont propagées dans une portée définie, et les coûts/aires influencent le calcul. Les versions d’OSPF ne sont pas interchangeables.
- **Choix visuel original :** Les routeurs partagent l’état des liens puis calculent une route dans la zone. Repère rendu : `LSA → OSPF → Chemin`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-025 — BGP et systèmes autonomes
- **Concept retenu :** BGP échange des routes entre systèmes autonomes selon des politiques; il ne choisit pas nécessairement le chemin géographiquement le plus court.
- **Référence(s) directe(s) :** [RFC 4271 — Border Gateway Protocol 4](https://www.rfc-editor.org/rfc/rfc4271)
- **Vérification et limite :** BGP-4 échange des annonces de préfixes entre pairs et la sélection est fortement pilotée par la politique; le chemin retenu n’est pas une distance géographique minimale.
- **Choix visuel original :** Les systèmes autonomes échangent un préfixe selon une politique de routage. Repère rendu : `AS 64510 → BGP → AS 64520`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-026 — Ports TCP et UDP
- **Concept retenu :** les numéros de port distinguent des points de terminaison de transport dans un hôte, selon le protocole.
- **Référence(s) directe(s) :** [RFC 9293 — Transmission Control Protocol](https://www.rfc-editor.org/rfc/rfc9293), [RFC 768 — User Datagram Protocol](https://www.rfc-editor.org/rfc/rfc768), [RFC 6335 — Transport Protocol Port Number Registry](https://www.rfc-editor.org/rfc/rfc6335)
- **Vérification et limite :** Les ports identifient des points d’accès de transport et sont interprétés avec le protocole (TCP ou UDP); ils ne constituent pas à eux seuls l’identité complète d’une application.
- **Choix visuel original :** Les ports distinguent les points de terminaison du transport TCP. Repère rendu : `Port source → TCP → Port dest.`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-027 — Connexion TCP et poignée de main
- **Concept retenu :** l’établissement TCP synchronise des états et numéros de séquence; ce n’est pas une preuve d’identité applicative.
- **Référence(s) directe(s) :** [RFC 9293 — Transmission Control Protocol](https://www.rfc-editor.org/rfc/rfc9293)
- **Vérification et limite :** La poignée de main TCP en trois temps établit l’état TCP et synchronise les numéros initiaux; elle n’authentifie pas l’utilisateur ni le service applicatif.
- **Choix visuel original :** Les trois messages échangent des numéros de séquence pour établir TCP. Repère rendu : `SYN → SYN-ACK → ACK`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-028 — Contrôle de congestion TCP
- **Concept retenu :** l’émetteur adapte sa charge en fonction des signaux de congestion; cela ne remplace pas le contrôle de flux.
- **Référence(s) directe(s) :** [RFC 5681 — TCP Congestion Control](https://www.rfc-editor.org/rfc/rfc5681), [RFC 9438 — CUBIC (updates RFC 5681)](https://www.rfc-editor.org/info/rfc9438/)
- **Vérification et limite :** Contrôle de congestion (charge injectée dans le réseau) et contrôle de flux (capacité du récepteur) sont deux mécanismes distincts.
- **Choix visuel original :** La fenêtre de congestion évolue avec les acquittements et les pertes détectées. Repère rendu : `Fenêtre → flux → Congestion`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-029 — UDP et datagrammes
- **Concept retenu :** UDP transporte des datagrammes sans établir les garanties d’ordre et de retransmission de TCP.
- **Référence(s) directe(s) :** [RFC 768 — User Datagram Protocol](https://www.rfc-editor.org/rfc/rfc768)
- **Vérification et limite :** UDP n’assure pas ordre, retransmission ni livraison; une application peut toutefois ajouter elle-même des garanties au-dessus d’UDP.
- **Choix visuel original :** Des datagrammes UDP indépendants rejoignent l’application sans établissement préalable. Repère rendu : `Datagramme → UDP → Application`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-030 — QUIC et transport sur UDP
- **Concept retenu :** QUIC fournit des flux fiables et un établissement sécurisé au-dessus d’UDP, avec comportement défini par ses versions.
- **Référence(s) directe(s) :** [RFC 9000 — QUIC](https://www.rfc-editor.org/rfc/rfc9000)
- **Vérification et limite :** QUIC transporte des flux ordonnés indépendants dans une connexion sécurisée intégrant TLS; l’ordre est par flux, pas global entre tous les flux.
- **Choix visuel original :** Plusieurs flux QUIC partagent une connexion chiffrée sans imposer un seul ordre global. Repère rendu : `Flux 1 → QUIC → Flux 2`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

## Revue visuelle et contrôles

Les dix fichiers SVG du lot ont été rendus séparément en vignettes 240 × 150 et examinés individuellement. Les scènes comportent des objets isométriques originaux; aucune image externe n’est incorporée. La validation Atlas complète couvre 350 hologrammes dans 4 domaines, et l’audit 390 px de contraste et de relief passe pour les 50 SVG de ce domaine.
