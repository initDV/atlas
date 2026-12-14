# Domaine 004 — Réseaux et télécommunications : recherche du lot 01

**NET-001 à NET-010.** Les scènes sont originales et redessinées en perspective à partir des concepts ci-dessous; aucune image de référence n’est incorporée.

## Références consultées

- [IETF RFC 1122 — Requirements for Internet Hosts](https://www.rfc-editor.org/rfc/rfc1122) — source technique consultée pour les mécanismes et limites du lot.
- [IETF RFC 3439 — Some Internet Architectural Guidelines](https://www.rfc-editor.org/rfc/rfc3439) — source technique consultée pour les mécanismes et limites du lot.
- [IETF RFC 791 — Internet Protocol (IPv4)](https://www.rfc-editor.org/rfc/rfc791) — source technique consultée pour les mécanismes et limites du lot.
- [IETF RFC 7679 — A One-Way Delay Metric for IPPM](https://www.rfc-editor.org/info/rfc7679/) — source technique consultée pour les mécanismes et limites du lot.
- [IETF RFC 3393 — IP Packet Delay Variation Metric](https://www.rfc-editor.org/info/rfc3393/) — source technique consultée pour les mécanismes et limites du lot.
- [IEEE 802.3 — Ethernet working group](https://www.ieee802.org/3/) — source technique consultée pour les mécanismes et limites du lot.
- [ITU-T G.652 — Characteristics of a single-mode optical fibre](https://www.itu.int/rec/T-REC-G.652/en) — source technique consultée pour les mécanismes et limites du lot.

**Actualité / portée normative :** Les propriétés matérielles dépendent des caractéristiques de l’édition et du profil appliqués; la référence ITU-T G.652 est une recommandation pour fibre monomode, pas pour tous les supports optiques.

## Notes sujet par sujet

### NET-001 — Réseau de paquets
- **Concept retenu :** des données sont découpées en unités transmises entre hôtes à travers un réseau partagé.
- **Référence(s) directe(s) :** [RFC 791 — Internet Protocol (IPv4)](https://www.rfc-editor.org/rfc/rfc791), [RFC 1122 — Requirements for Internet Hosts](https://www.rfc-editor.org/rfc/rfc1122)
- **Vérification et limite :** Le schéma de paquets décrit un modèle de transfert; les mécanismes précis de segmentation, routage et traitement dépendent des protocoles utilisés.
- **Choix visuel original :** Les paquets traversent plusieurs routeurs vers un hôte de destination. Repère rendu : `Hôtes → paquets → Routeurs`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-002 — Suite TCP/IP
- **Concept retenu :** les protocoles Internet sont souvent regroupés en couches liaison, Internet, transport et application.
- **Référence(s) directe(s) :** [RFC 1122 — Requirements for Internet Hosts](https://www.rfc-editor.org/rfc/rfc1122)
- **Vérification et limite :** Les quatre couches TCP/IP sont un modèle pédagogique, pas une correspondance universelle et stricte avec chaque fonction des modèles OSI.
- **Choix visuel original :** Les couches d’une suite TCP/IP s’illuminent de bas en haut. Repère rendu : `Liaison → TCP/IP → Application`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-003 — Encapsulation et désencapsulation
- **Concept retenu :** chaque couche ajoute ou retire des informations de contrôle autour des données selon le protocole.
- **Référence(s) directe(s) :** [RFC 1122 — Requirements for Internet Hosts](https://www.rfc-editor.org/rfc/rfc1122)
- **Vérification et limite :** L’encapsulation varie selon les couches et protocoles traversés; toutes les couches n’ajoutent pas nécessairement un en-tête à chaque paquet.
- **Choix visuel original :** Les en-têtes s’ajoutent autour des données puis se retirent à l’arrivée. Repère rendu : `Données → en-têtes → Trame`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-004 — Topologie maillée
- **Concept retenu :** des liaisons entre plusieurs nœuds offrent des chemins alternatifs, avec un coût et une complexité propres au maillage.
- **Référence(s) directe(s) :** [RFC 3439 — Internet Architectural Guidelines](https://www.rfc-editor.org/rfc/rfc3439)
- **Vérification et limite :** Un maillage offre des chemins alternatifs, mais la détection de panne, la sélection de route et le basculement ne sont pas automatiques sans mécanisme adapté.
- **Choix visuel original :** Un chemin de secours s’allume entre des nœuds interconnectés. Repère rendu : `Nœuds → maillage → Chemins`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-005 — Débit, bande passante, latence et gigue
- **Concept retenu :** ces mesures décrivent des propriétés différentes et ne doivent pas être confondues.
- **Référence(s) directe(s) :** [RFC 3439 — Internet Architectural Guidelines](https://www.rfc-editor.org/rfc/rfc3439)
- **Vérification et limite :** Toute mesure de débit, latence ou gigue doit préciser les points de mesure, la période, le protocole et les conditions de charge.
- **Choix visuel original :** Les repères temporels montrent un délai moyen et des variations entre paquets. Repère rendu : `Bits/s → latence → Gigue`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-006 — Débit binaire et débit symbole
- **Concept retenu :** les bits par seconde et symboles par seconde diffèrent selon le nombre de bits représentés par symbole.
- **Référence(s) directe(s) :** [IEEE 802.3 — Ethernet working group](https://www.ieee802.org/3/)
- **Vérification et limite :** Le débit symbole ne détermine pas seul le débit utile en bits/s; modulation, codage, synchronisation et overhead entrent aussi en jeu.
- **Choix visuel original :** Les bits se regroupent en symboles distincts sur la ligne de transmission. Repère rendu : `Bits → symboles → Modulation`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-007 — Atténuation et budget de liaison
- **Concept retenu :** la puissance reçue diminue sur un trajet; le budget dépend des émetteurs, pertes, connecteurs et récepteurs.
- **Référence(s) directe(s) :** [ITU-T G.652 — Single-mode optical fibre](https://www.itu.int/rec/T-REC-G.652/en)
- **Vérification et limite :** Le budget optique/radio doit prendre en compte les pertes d’insertion, connecteurs, épissures, longueur d’onde et marges propres au lien.
- **Choix visuel original :** Le signal décroît le long du support avant la marge du récepteur. Repère rendu : `Émission → atténuation → Réception`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-008 — Paire torsadée Ethernet
- **Concept retenu :** des conducteurs torsadés transportent des signaux différentiels; catégorie, longueur et environnement influencent les performances.
- **Référence(s) directe(s) :** [IEEE 802.3 — Ethernet working group](https://www.ieee802.org/3/)
- **Vérification et limite :** Les performances du cuivre dépendent de la catégorie, de la longueur, de l’installation et des limites normatives de la liaison complète.
- **Choix visuel original :** Les paires torsadées conduisent le signal différentiel vers le port distant. Repère rendu : `Cuivre → torsades → Paires`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-009 — Fibre optique monomode et multimode
- **Concept retenu :** les types de fibre guident la lumière différemment et s’emploient avec des optiques compatibles.
- **Référence(s) directe(s) :** [ITU-T G.652 — Single-mode optical fibre](https://www.itu.int/rec/T-REC-G.652/en), [IEEE 802.3 — Ethernet working group](https://www.ieee802.org/3/)
- **Vérification et limite :** Monomode et multimode ne sont pas interchangeables sans optiques compatibles; la portée dépend notamment de la fibre, longueur d’onde et transceiver.
- **Choix visuel original :** La fibre monomode guide un mode spatial principal, tandis que la multimode autorise plusieurs modes. Repère rendu : `Monomode → fibre optique → Multimode`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-010 — Émetteur-récepteur optique
- **Concept retenu :** un module convertit des signaux électriques et optiques selon une interface et des caractéristiques spécifiées.
- **Référence(s) directe(s) :** [IEEE 802.3 — Ethernet working group](https://www.ieee802.org/3/)
- **Vérification et limite :** Un transceiver doit correspondre aux interfaces, débits, longueurs d’onde, connecteurs et limites thermiques/électriques du matériel et du lien.
- **Choix visuel original :** Le module convertit le signal électrique en lumière puis réalise la conversion inverse. Repère rendu : `Électrique → transceiver → Optique`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

## Revue visuelle et contrôles

Les dix fichiers SVG du lot ont été rendus séparément en vignettes 240 × 150 et examinés individuellement. Les scènes comportent des objets isométriques originaux; aucune image externe n’est incorporée. La validation Atlas complète couvre 350 hologrammes dans 4 domaines, et l’audit 390 px de contraste et de relief passe pour les 50 SVG de ce domaine.
