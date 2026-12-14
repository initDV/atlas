# Domaine 004 — Réseaux et télécommunications : recherche du lot 05

**NET-041 à NET-050.** Les scènes sont originales et redessinées en perspective à partir des concepts ci-dessous; aucune image de référence n’est incorporée.

## Références consultées

- [IETF RFC 9000 — QUIC: A UDP-Based Multiplexed and Secure Transport](https://www.rfc-editor.org/rfc/rfc9000) — source technique consultée pour les mécanismes et limites du lot.
- [IETF RFC 1034 — Domain Names: Concepts and Facilities](https://www.rfc-editor.org/rfc/rfc1034) — source technique consultée pour les mécanismes et limites du lot.
- [IETF RFC 2131 — Dynamic Host Configuration Protocol](https://www.rfc-editor.org/rfc/rfc2131) — source technique consultée pour les mécanismes et limites du lot.
- [IETF RFC 8446 — TLS 1.3](https://www.rfc-editor.org/rfc/rfc8446) — source technique consultée pour les mécanismes et limites du lot.
- [Wireshark — Packet capture FAQ and visibility limits](https://www.wireshark.org/faq) — source technique consultée pour les mécanismes et limites du lot.

## Notes sujet par sujet

### NET-041 — TLS et canal chiffré
- **Concept retenu :** TLS protège une connexion contre certaines menaces si la négociation, les certificats et les points d’extrémité sont correctement vérifiés.
- **Précaution :** Les services et mécanismes ne promettent pas à eux seuls sécurité, disponibilité ou performances. DNS, DHCP, WLAN et outils d’observation dépendent du réseau et de la configuration.
- **Choix visuel original :** Le tunnel protège les données applicatives après l’établissement TLS. Repère rendu : `Client → TLS → Serveur`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-042 — Certificat et chaîne de confiance
- **Concept retenu :** les certificats lient une clé publique à des identités selon des règles de validation et des autorités de confiance.
- **Précaution :** Les services et mécanismes ne promettent pas à eux seuls sécurité, disponibilité ou performances. DNS, DHCP, WLAN et outils d’observation dépendent du réseau et de la configuration.
- **Choix visuel original :** La validation remonte le certificat présenté vers une autorité approuvée. Repère rendu : `Racine → certificat → Identité`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-043 — Pare-feu à états
- **Concept retenu :** un pare-feu applique des règles et peut suivre l’état de connexions; sa couverture dépend du placement et de la politique.
- **Précaution :** Les services et mécanismes ne promettent pas à eux seuls sécurité, disponibilité ou performances. DNS, DHCP, WLAN et outils d’observation dépendent du réseau et de la configuration.
- **Choix visuel original :** Le filtre laisse passer le flux conforme à la règle et bloque l’autre. Repère rendu : `Autorisé → pare-feu → Refusé`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-044 — Segmentation réseau
- **Concept retenu :** séparer des zones limite certains chemins et réduit la portée d’un incident, sans remplacer l’authentification.
- **Précaution :** Les services et mécanismes ne promettent pas à eux seuls sécurité, disponibilité ou performances. DNS, DHCP, WLAN et outils d’observation dépendent du réseau et de la configuration.
- **Choix visuel original :** Le trafic entre zones ne passe que par le point de contrôle prévu. Repère rendu : `Zone A → segmentation → Zone B`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-045 — DDoS et saturation de capacité
- **Concept retenu :** un déni de service distribué peut épuiser des ressources réseau ou applicatives; les mitigations dépendent de la couche visée.
- **Précaution :** Les services et mécanismes ne promettent pas à eux seuls sécurité, disponibilité ou performances. DNS, DHCP, WLAN et outils d’observation dépendent du réseau et de la configuration.
- **Choix visuel original :** Le filtrage réduit le flux abusif avant les ressources du service. Repère rendu : `Flux → DDoS → Service`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-046 — Ping et ICMP Echo
- **Concept retenu :** un échange ICMP Echo teste une réponse sur un chemin, mais ne prouve pas la disponibilité d’une application.
- **Précaution :** Les services et mécanismes ne promettent pas à eux seuls sécurité, disponibilité ou performances. DNS, DHCP, WLAN et outils d’observation dépendent du réseau et de la configuration.
- **Choix visuel original :** Une requête Echo traverse le réseau et une réponse revient vers la source. Repère rendu : `Source → ICMP → Réponse`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-047 — Traceroute et TTL
- **Concept retenu :** des réponses liées à l’expiration du TTL/Hop Limit révèlent une partie du chemin, parfois incomplète ou filtrée.
- **Précaution :** Les services et mécanismes ne promettent pas à eux seuls sécurité, disponibilité ou performances. DNS, DHCP, WLAN et outils d’observation dépendent du réseau et de la configuration.
- **Choix visuel original :** Chaque sonde révèle une réponse intermédiaire quand le TTL expire. Repère rendu : `Sonde → TTL → Sauts`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-048 — Capture de paquets
- **Concept retenu :** une capture observe les trames visibles à un point de collecte et peut manquer des segments chiffrés ou des interfaces non observées.
- **Précaution :** Les services et mécanismes ne promettent pas à eux seuls sécurité, disponibilité ou performances. DNS, DHCP, WLAN et outils d’observation dépendent du réseau et de la configuration.
- **Choix visuel original :** Les paquets observés au point de capture apparaissent dans l’analyseur. Repère rendu : `Interface → capture → Paquets`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-049 — Débit utile et overhead
- **Concept retenu :** en-têtes, acquittements et retransmissions réduisent le débit applicatif par rapport au débit brut du lien.
- **Précaution :** Les services et mécanismes ne promettent pas à eux seuls sécurité, disponibilité ou performances. DNS, DHCP, WLAN et outils d’observation dépendent du réseau et de la configuration.
- **Choix visuel original :** Les en-têtes et acquittements occupent une partie du débit du lien. Repère rendu : `Débit brut → overhead → Utile`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-050 — Temps de convergence réseau
- **Concept retenu :** après un changement ou une panne, les protocoles et équipements mettent un délai à stabiliser les chemins; ce délai varie selon la configuration.
- **Précaution :** Les services et mécanismes ne promettent pas à eux seuls sécurité, disponibilité ou performances. DNS, DHCP, WLAN et outils d’observation dépendent du réseau et de la configuration.
- **Choix visuel original :** Après une panne, le chemin de secours devient actif au terme de la convergence. Repère rendu : `Lien actif → bascule → Convergence`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

## Revue visuelle et contrôles

Les dix fichiers SVG du lot ont été rendus séparément en vignettes 240 × 150 et examinés individuellement. Les scènes comportent des objets isométriques originaux; aucune image externe n’est incorporée. La validation Atlas complète couvre 350 hologrammes dans 4 domaines, et l’audit 390 px de contraste et de relief passe pour les 50 SVG de ce domaine.
