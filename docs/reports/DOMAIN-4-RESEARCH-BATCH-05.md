# Domaine 004 — Réseaux et télécommunications : recherche du lot 05

**NET-041 à NET-050.** Les scènes sont originales et redessinées en perspective à partir des concepts ci-dessous; aucune image de référence n’est incorporée.

## Références consultées

- [IETF RFC 9846 — The Transport Layer Security (TLS) Protocol Version 1.3](https://www.rfc-editor.org/info/rfc9846/) — source technique consultée pour les mécanismes et limites du lot.
- [IETF RFC 5280 — Internet X.509 PKI Certificate and CRL Profile](https://www.rfc-editor.org/info/rfc5280/) — source technique consultée pour les mécanismes et limites du lot.
- [IETF RFC 9525 — Service Identity in TLS](https://www.rfc-editor.org/info/rfc9525/) — source technique consultée pour les mécanismes et limites du lot.
- [IETF RFC 2979 — Behavior of and Requirements for Internet Firewalls](https://www.rfc-editor.org/rfc/rfc2979) — source technique consultée pour les mécanismes et limites du lot.
- [IETF RFC 4732 — Internet Denial-of-Service Considerations](https://www.rfc-editor.org/info/rfc4732/) — source technique consultée pour les mécanismes et limites du lot.
- [IETF RFC 792 — Internet Control Message Protocol](https://www.rfc-editor.org/rfc/rfc792) — source technique consultée pour les mécanismes et limites du lot.
- [IETF RFC 4443 — ICMPv6](https://www.rfc-editor.org/rfc/rfc4443) — source technique consultée pour les mécanismes et limites du lot.
- [Wireshark — Packet capture FAQ and visibility limits](https://www.wireshark.org/faq) — source technique consultée pour les mécanismes et limites du lot.

**Actualité / portée normative :** Mise à jour normative majeure : RFC 9846 (juillet 2026) spécifie TLS 1.3 et obsolète RFC 8446. RFC 9525 traite la vérification d’identité de service; une négociation TLS seule ne remplace pas cette vérification.

## Notes sujet par sujet

### NET-041 — TLS et canal chiffré
- **Concept retenu :** TLS protège une connexion contre certaines menaces si la négociation, les certificats et les points d’extrémité sont correctement vérifiés.
- **Référence(s) directe(s) :** [RFC 9846 — TLS 1.3 (obsoletes RFC 8446)](https://www.rfc-editor.org/info/rfc9846/)
- **Vérification et limite :** TLS 1.3 est désormais spécifié par RFC 9846, qui obsolète RFC 8446; la protection dépend aussi de la validation correcte des certificats et de l’identité du pair.
- **Choix visuel original :** Le tunnel protège les données applicatives après l’établissement TLS. Repère rendu : `Client → TLS → Serveur`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-042 — Certificat et chaîne de confiance
- **Concept retenu :** les certificats lient une clé publique à des identités selon des règles de validation et des autorités de confiance.
- **Référence(s) directe(s) :** [RFC 5280 — Internet X.509 PKI Certificate Profile](https://www.rfc-editor.org/info/rfc5280/), [RFC 9525 — Service Identity in TLS](https://www.rfc-editor.org/info/rfc9525/)
- **Vérification et limite :** Une chaîne PKIX valide ne suffit pas toujours: le client doit aussi vérifier l’identité de service attendue et appliquer ses règles de confiance, validité et révocation.
- **Choix visuel original :** La validation remonte le certificat présenté vers une autorité approuvée. Repère rendu : `Racine → certificat → Identité`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-043 — Pare-feu à états
- **Concept retenu :** un pare-feu applique des règles et peut suivre l’état de connexions; sa couverture dépend du placement et de la politique.
- **Référence(s) directe(s) :** [RFC 2979 — Internet Firewall Behavior](https://www.rfc-editor.org/rfc/rfc2979)
- **Vérification et limite :** Un pare-feu à états suit des informations de flux mais le résultat dépend des règles, du point d’application et du type de trafic; ce n’est pas une garantie absolue.
- **Choix visuel original :** Le filtre laisse passer le flux conforme à la règle et bloque l’autre. Repère rendu : `Autorisé → pare-feu → Refusé`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-044 — Segmentation réseau
- **Concept retenu :** séparer des zones limite certains chemins et réduit la portée d’un incident, sans remplacer l’authentification.
- **Référence(s) directe(s) :** [IEEE 802.1Q-2022 — active Bridges and Bridged Networks standard](https://standards.ieee.org/ieee/802.1q/10323/)
- **Vérification et limite :** La segmentation limite des chemins uniquement si les frontières et politiques sont effectivement appliquées; elle ne remplace ni authentification ni autorisation.
- **Choix visuel original :** Le trafic entre zones ne passe que par le point de contrôle prévu. Repère rendu : `Zone A → segmentation → Zone B`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-045 — DDoS et saturation de capacité
- **Concept retenu :** un déni de service distribué peut épuiser des ressources réseau ou applicatives; les mitigations dépendent de la couche visée.
- **Référence(s) directe(s) :** [RFC 4732 — Internet DoS Considerations](https://www.rfc-editor.org/info/rfc4732/)
- **Vérification et limite :** Un DDoS peut viser bande passante, état réseau ou ressources applicatives; aucune mesure unique n’atténue tous les types et échelles d’attaque.
- **Choix visuel original :** Le filtrage réduit le flux abusif avant les ressources du service. Repère rendu : `Flux → DDoS → Service`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-046 — Ping et ICMP Echo
- **Concept retenu :** un échange ICMP Echo teste une réponse sur un chemin, mais ne prouve pas la disponibilité d’une application.
- **Référence(s) directe(s) :** [RFC 792 — Internet Control Message Protocol](https://www.rfc-editor.org/rfc/rfc792), [RFC 4443 — ICMPv6](https://www.rfc-editor.org/rfc/rfc4443)
- **Vérification et limite :** ICMP Echo peut être filtré ou limité; une réponse établit un résultat pour ce test réseau, pas le bon fonctionnement du service applicatif.
- **Choix visuel original :** Une requête Echo traverse le réseau et une réponse revient vers la source. Repère rendu : `Source → ICMP → Réponse`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-047 — Traceroute et TTL
- **Concept retenu :** des réponses liées à l’expiration du TTL/Hop Limit révèlent une partie du chemin, parfois incomplète ou filtrée.
- **Référence(s) directe(s) :** [RFC 792 — Internet Control Message Protocol](https://www.rfc-editor.org/rfc/rfc792), [RFC 4443 — ICMPv6](https://www.rfc-editor.org/rfc/rfc4443)
- **Vérification et limite :** Traceroute exploite l’expiration du TTL IPv4 ou Hop Limit IPv6 et des réponses ICMP; filtrage, équilibrage et chemins asymétriques peuvent masquer ou varier les sauts.
- **Choix visuel original :** Chaque sonde révèle une réponse intermédiaire quand le TTL expire. Repère rendu : `Sonde → TTL → Sauts`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-048 — Capture de paquets
- **Concept retenu :** une capture observe les trames visibles à un point de collecte et peut manquer des segments chiffrés ou des interfaces non observées.
- **Référence(s) directe(s) :** [Wireshark — Packet capture FAQ](https://www.wireshark.org/faq)
- **Vérification et limite :** Une capture ne voit que le trafic accessible au point de collecte; chiffrement, pertes, offload, filtres et interfaces non observées limitent l’interprétation.
- **Choix visuel original :** Les paquets observés au point de capture apparaissent dans l’analyseur. Repère rendu : `Interface → capture → Paquets`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-049 — Débit utile et overhead
- **Concept retenu :** en-têtes, acquittements et retransmissions réduisent le débit applicatif par rapport au débit brut du lien.
- **Référence(s) directe(s) :** [IEEE 802.3 — Ethernet working group](https://www.ieee802.org/3/), [RFC 9293 — Transmission Control Protocol](https://www.rfc-editor.org/rfc/rfc9293)
- **Vérification et limite :** Le débit utile dépend de la couche mesurée et inclut les effets des en-têtes, ACK, retransmissions et contention; il n’est pas directement le débit nominal PHY/lien.
- **Choix visuel original :** Les en-têtes et acquittements occupent une partie du débit du lien. Repère rendu : `Débit brut → overhead → Utile`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-050 — Temps de convergence réseau
- **Concept retenu :** après un changement ou une panne, les protocoles et équipements mettent un délai à stabiliser les chemins; ce délai varie selon la configuration.
- **Référence(s) directe(s) :** [RFC 1812 — Requirements for IPv4 Routers](https://www.rfc-editor.org/rfc/rfc1812), [RFC 2328 — OSPF Version 2](https://www.rfc-editor.org/rfc/rfc2328), [RFC 4271 — Border Gateway Protocol 4](https://www.rfc-editor.org/rfc/rfc4271)
- **Vérification et limite :** La convergence n’a pas de durée universelle: détection, protocole, timers, calcul et installation dans le plan de transfert déterminent le délai mesuré.
- **Choix visuel original :** Après une panne, le chemin de secours devient actif au terme de la convergence. Repère rendu : `Lien actif → bascule → Convergence`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

## Revue visuelle et contrôles

Les dix fichiers SVG du lot ont été rendus séparément en vignettes 240 × 150 et examinés individuellement. Les scènes comportent des objets isométriques originaux; aucune image externe n’est incorporée. La validation Atlas complète couvre 350 hologrammes dans 4 domaines, et l’audit 390 px de contraste et de relief passe pour les 50 SVG de ce domaine.
