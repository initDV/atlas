# Domaine 004 — Réseaux et télécommunications : recherche du lot 01

**NET-001 à NET-010.** Les scènes sont originales et redessinées en perspective à partir des concepts ci-dessous; aucune image de référence n’est incorporée.

## Références consultées

- [IETF RFC 1122 — Requirements for Internet Hosts: Communication Layers](https://www.rfc-editor.org/rfc/rfc1122) — source technique consultée pour les mécanismes et limites du lot.
- [IETF RFC 3439 — Some Internet Architectural Guidelines](https://www.rfc-editor.org/rfc/rfc3439) — source technique consultée pour les mécanismes et limites du lot.
- [Wireshark Wiki — Ethernet frame structure](https://wiki.wireshark.org/Ethernet) — source technique consultée pour les mécanismes et limites du lot.
- [IEEE 802.3 — Ethernet working group](https://www.ieee802.org/3/) — source technique consultée pour les mécanismes et limites du lot.

## Notes sujet par sujet

### NET-001 — Réseau de paquets
- **Concept retenu :** des données sont découpées en unités transmises entre hôtes à travers un réseau partagé.
- **Précaution :** Les couches et topologies sont des modèles explicatifs; les architectures réelles peuvent combiner ou séparer ces fonctions différemment. Les mesures de performance doivent nommer leur méthode et leur point de mesure.
- **Choix visuel original :** Les paquets traversent plusieurs routeurs vers un hôte de destination. Repère rendu : `Hôtes → paquets → Routeurs`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-002 — Suite TCP/IP
- **Concept retenu :** les protocoles Internet sont souvent regroupés en couches liaison, Internet, transport et application.
- **Précaution :** Les couches et topologies sont des modèles explicatifs; les architectures réelles peuvent combiner ou séparer ces fonctions différemment. Les mesures de performance doivent nommer leur méthode et leur point de mesure.
- **Choix visuel original :** Les couches d’une suite TCP/IP s’illuminent de bas en haut. Repère rendu : `Liaison → TCP/IP → Application`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-003 — Encapsulation et désencapsulation
- **Concept retenu :** chaque couche ajoute ou retire des informations de contrôle autour des données selon le protocole.
- **Précaution :** Les couches et topologies sont des modèles explicatifs; les architectures réelles peuvent combiner ou séparer ces fonctions différemment. Les mesures de performance doivent nommer leur méthode et leur point de mesure.
- **Choix visuel original :** Les en-têtes s’ajoutent autour des données puis se retirent à l’arrivée. Repère rendu : `Données → en-têtes → Trame`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-004 — Topologie maillée
- **Concept retenu :** des liaisons entre plusieurs nœuds offrent des chemins alternatifs, avec un coût et une complexité propres au maillage.
- **Précaution :** Les couches et topologies sont des modèles explicatifs; les architectures réelles peuvent combiner ou séparer ces fonctions différemment. Les mesures de performance doivent nommer leur méthode et leur point de mesure.
- **Choix visuel original :** Un chemin de secours s’allume entre des nœuds interconnectés. Repère rendu : `Nœuds → maillage → Chemins`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-005 — Débit, bande passante, latence et gigue
- **Concept retenu :** ces mesures décrivent des propriétés différentes et ne doivent pas être confondues.
- **Précaution :** Les couches et topologies sont des modèles explicatifs; les architectures réelles peuvent combiner ou séparer ces fonctions différemment. Les mesures de performance doivent nommer leur méthode et leur point de mesure.
- **Choix visuel original :** Les repères temporels montrent un délai moyen et des variations entre paquets. Repère rendu : `Bits/s → latence → Gigue`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-006 — Débit binaire et débit symbole
- **Concept retenu :** les bits par seconde et symboles par seconde diffèrent selon le nombre de bits représentés par symbole.
- **Précaution :** Les couches et topologies sont des modèles explicatifs; les architectures réelles peuvent combiner ou séparer ces fonctions différemment. Les mesures de performance doivent nommer leur méthode et leur point de mesure.
- **Choix visuel original :** Les bits se regroupent en symboles distincts sur la ligne de transmission. Repère rendu : `Bits → symboles → Modulation`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-007 — Atténuation et budget de liaison
- **Concept retenu :** la puissance reçue diminue sur un trajet; le budget dépend des émetteurs, pertes, connecteurs et récepteurs.
- **Précaution :** Les couches et topologies sont des modèles explicatifs; les architectures réelles peuvent combiner ou séparer ces fonctions différemment. Les mesures de performance doivent nommer leur méthode et leur point de mesure.
- **Choix visuel original :** Le signal décroît le long du support avant la marge du récepteur. Repère rendu : `Émission → atténuation → Réception`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-008 — Paire torsadée Ethernet
- **Concept retenu :** des conducteurs torsadés transportent des signaux différentiels; catégorie, longueur et environnement influencent les performances.
- **Précaution :** Les couches et topologies sont des modèles explicatifs; les architectures réelles peuvent combiner ou séparer ces fonctions différemment. Les mesures de performance doivent nommer leur méthode et leur point de mesure.
- **Choix visuel original :** Les paires torsadées conduisent le signal différentiel vers le port distant. Repère rendu : `Cuivre → torsades → Paires`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-009 — Fibre optique monomode et multimode
- **Concept retenu :** les types de fibre guident la lumière différemment et s’emploient avec des optiques compatibles.
- **Précaution :** Les couches et topologies sont des modèles explicatifs; les architectures réelles peuvent combiner ou séparer ces fonctions différemment. Les mesures de performance doivent nommer leur méthode et leur point de mesure.
- **Choix visuel original :** Des impulsions lumineuses parcourent la fibre jusqu’au module optique distant. Repère rendu : `Lumière → fibre → Optique`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

### NET-010 — Émetteur-récepteur optique
- **Concept retenu :** un module convertit des signaux électriques et optiques selon une interface et des caractéristiques spécifiées.
- **Précaution :** Les couches et topologies sont des modèles explicatifs; les architectures réelles peuvent combiner ou séparer ces fonctions différemment. Les mesures de performance doivent nommer leur méthode et leur point de mesure.
- **Choix visuel original :** Le module convertit le signal électrique en lumière puis réalise la conversion inverse. Repère rendu : `Électrique → transceiver → Optique`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.

## Revue visuelle et contrôles

Les dix fichiers SVG du lot ont été rendus séparément en vignettes 240 × 150 et examinés individuellement. Les scènes comportent des objets isométriques originaux; aucune image externe n’est incorporée. La validation Atlas complète couvre 350 hologrammes dans 4 domaines, et l’audit 390 px de contraste et de relief passe pour les 50 SVG de ce domaine.
