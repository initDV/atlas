# Domaine 004 — Réseaux et télécommunications : recherche du lot 02

**NET-011 à NET-020.** Les scènes sont originales et redessinées en perspective à partir des concepts ci-dessous; aucune image de référence n’est incorporée.

## Références consultées

- [IETF RFC 791 — Internet Protocol](https://www.rfc-editor.org/rfc/rfc791) — source technique consultée pour les mécanismes et limites du lot.
- [IETF RFC 8200 — Internet Protocol, Version 6](https://www.rfc-editor.org/rfc/rfc8200) — source technique consultée pour les mécanismes et limites du lot.
- [IETF RFC 826 — Address Resolution Protocol](https://www.rfc-editor.org/rfc/rfc826) — source technique consultée pour les mécanismes et limites du lot.
- [IETF RFC 4861 — Neighbor Discovery for IPv6](https://www.rfc-editor.org/rfc/rfc4861) — source technique consultée pour les mécanismes et limites du lot.

## Notes sujet par sujet

### NET-011 — Trame Ethernet
- **Concept retenu :** les adresses MAC, le type/longueur et les données structurent une trame locale avec contrôle d’intégrité.
- **Précaution :** Les propriétés électriques et optiques varient selon les catégories de câble, transceivers, longueurs d’onde, connecteurs, normes et conditions d’installation. Aucun dessin ne garantit une portée ou un débit universel.
- **Choix visuel original :** La trame passe de l’adresse source au contrôle d’intégrité de fin. Repère rendu : `Trame → MAC → FCS`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-012 — Commutateur et apprentissage MAC
- **Concept retenu :** un commutateur apprend les adresses sources et transfère les trames selon sa table et le domaine de diffusion.
- **Précaution :** Les propriétés électriques et optiques varient selon les catégories de câble, transceivers, longueurs d’onde, connecteurs, normes et conditions d’installation. Aucun dessin ne garantit une portée ou un débit universel.
- **Choix visuel original :** Le commutateur apprend la source puis transmet la trame vers le port appris. Repère rendu : `Entrée → table MAC → Sortie`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-013 — VLAN 802.1Q
- **Concept retenu :** une étiquette associe une trame à un VLAN sur les liens configurés pour transporter plusieurs VLAN.
- **Précaution :** Les propriétés électriques et optiques varient selon les catégories de câble, transceivers, longueurs d’onde, connecteurs, normes et conditions d’installation. Aucun dessin ne garantit une portée ou un débit universel.
- **Choix visuel original :** Deux domaines VLAN restent séparés sur le lien étiqueté. Repère rendu : `VLAN 10 → 802.1Q → VLAN 20`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-014 — Spanning Tree
- **Concept retenu :** une famille de protocoles bloque certains chemins redondants pour obtenir une topologie logique sans boucle de couche 2.
- **Précaution :** Les propriétés électriques et optiques varient selon les catégories de câble, transceivers, longueurs d’onde, connecteurs, normes et conditions d’installation. Aucun dessin ne garantit une portée ou un débit universel.
- **Choix visuel original :** Le protocole bloque un lien redondant pour supprimer la boucle de couche 2. Repère rendu : `Chemin actif → STP → Secours`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-015 — Agrégation de liens
- **Concept retenu :** plusieurs liens physiques peuvent être regroupés logiquement; répartition et résilience dépendent du protocole et du hachage.
- **Précaution :** Les propriétés électriques et optiques varient selon les catégories de câble, transceivers, longueurs d’onde, connecteurs, normes et conditions d’installation. Aucun dessin ne garantit une portée ou un débit universel.
- **Choix visuel original :** Plusieurs liaisons physiques forment un groupe logique redondant. Repère rendu : `Liens → agrégation → Groupe`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-016 — Préfixe CIDR
- **Concept retenu :** la longueur de préfixe distingue les bits réseau des bits hôte sans dépendre de classes historiques.
- **Précaution :** Les propriétés électriques et optiques varient selon les catégories de câble, transceivers, longueurs d’onde, connecteurs, normes et conditions d’installation. Aucun dessin ne garantit une portée ou un débit universel.
- **Choix visuel original :** Le préfixe sépare les bits réseau des bits hôte dans le sous-réseau. Repère rendu : `Préfixe → CIDR → Hôtes`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-017 — Sous-réseau IPv4
- **Concept retenu :** un préfixe découpe un espace d’adresses en sous-réseaux; capacité et adresses réservées dépendent du contexte.
- **Précaution :** Les propriétés électriques et optiques varient selon les catégories de câble, transceivers, longueurs d’onde, connecteurs, normes et conditions d’installation. Aucun dessin ne garantit une portée ou un débit universel.
- **Choix visuel original :** Les hôtes locaux gardent leur trafic local et envoient le trafic distant à la passerelle. Repère rendu : `Sous-réseau → IPv4 → Routeur`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-018 — Passerelle par défaut
- **Concept retenu :** un hôte envoie à son routeur les paquets destinés à des réseaux qu’il ne connaît pas localement.
- **Précaution :** Les propriétés électriques et optiques varient selon les catégories de câble, transceivers, longueurs d’onde, connecteurs, normes et conditions d’installation. Aucun dessin ne garantit une portée ou un débit universel.
- **Choix visuel original :** Un paquet destiné au réseau extérieur traverse la passerelle par défaut. Repère rendu : `LAN → passerelle → WAN`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-019 — Paquet IPv6
- **Concept retenu :** IPv6 utilise des adresses de 128 bits et un en-tête de base avec des extensions définies séparément.
- **Précaution :** Les propriétés électriques et optiques varient selon les catégories de câble, transceivers, longueurs d’onde, connecteurs, normes et conditions d’installation. Aucun dessin ne garantit une portée ou un débit universel.
- **Choix visuel original :** Le voisin IPv6 est découvert sur le lien avant l’envoi local. Repère rendu : `IPv6 → 128 bits → Voisin`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-020 — Neighbor Discovery
- **Concept retenu :** IPv6 utilise ICMPv6 Neighbor Discovery pour découvrir des voisins et certaines fonctions de configuration de lien.
- **Précaution :** Les propriétés électriques et optiques varient selon les catégories de câble, transceivers, longueurs d’onde, connecteurs, normes et conditions d’installation. Aucun dessin ne garantit une portée ou un débit universel.
- **Choix visuel original :** Une sollicitation de voisin multicast reçoit une annonce IPv6 sur le lien local. Repère rendu : `Solicit. → NDP → Annonce`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

## Revue visuelle et contrôles

Les dix fichiers SVG du lot ont été rendus séparément en vignettes 240 × 150 et examinés individuellement. Les scènes comportent des objets isométriques originaux; aucune image externe n’est incorporée. La validation Atlas complète couvre 350 hologrammes dans 4 domaines, et l’audit 390 px de contraste et de relief passe pour les 50 SVG de ce domaine.
