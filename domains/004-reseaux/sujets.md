# Domaine 004 — Réseaux et télécommunications : proposition de 50 sujets

**État :** catalogue de 50 sujets NET-001 à NET-050 produit, illustré et soumis à une revue factuelle/normative sujet par sujet; voir les cinq rapports de recherche associés. Le domaine 004 est le domaine Réseaux et télécommunications.

**Frontières éditoriales :** expliquer les réseaux informatiques, protocoles, topologies, supports et opérations. L’électronique détaillée des composants relève du domaine 002; les structures de données et logiciels relèvent du domaine 003. Les débits, portées, délais et fonctions dépendent des normes, versions, équipements et conditions de déploiement; les scènes resteront explicites sur leurs exemples.

## Famille 1 — Modèles et topologies

1. **NET-001 — Réseau de paquets** : des données sont découpées en unités transmises entre hôtes à travers un réseau partagé.
2. **NET-002 — Suite TCP/IP** : les protocoles Internet sont souvent regroupés en couches liaison, Internet, transport et application.
3. **NET-003 — Encapsulation et désencapsulation** : chaque couche ajoute ou retire des informations de contrôle autour des données selon le protocole.
4. **NET-004 — Topologie maillée** : des liaisons entre plusieurs nœuds offrent des chemins alternatifs, avec un coût et une complexité propres au maillage.
5. **NET-005 — Débit, bande passante, latence et gigue** : ces mesures décrivent des propriétés différentes et ne doivent pas être confondues.

## Famille 2 — Signaux et supports physiques

6. **NET-006 — Débit binaire et débit symbole** : les bits par seconde et symboles par seconde diffèrent selon le nombre de bits représentés par symbole.
7. **NET-007 — Atténuation et budget de liaison** : la puissance reçue diminue sur un trajet; le budget dépend des émetteurs, pertes, connecteurs et récepteurs.
8. **NET-008 — Paire torsadée Ethernet** : des conducteurs torsadés transportent des signaux différentiels; catégorie, longueur et environnement influencent les performances.
9. **NET-009 — Fibre optique monomode et multimode** : les types de fibre guident la lumière différemment et s’emploient avec des optiques compatibles.
10. **NET-010 — Émetteur-récepteur optique** : un module convertit des signaux électriques et optiques selon une interface et des caractéristiques spécifiées.

## Famille 3 — Ethernet et commutation locale

11. **NET-011 — Trame Ethernet** : les adresses MAC, le type/longueur et les données structurent une trame locale avec contrôle d’intégrité.
12. **NET-012 — Commutateur et apprentissage MAC** : un commutateur apprend les adresses sources et transfère les trames selon sa table et le domaine de diffusion.
13. **NET-013 — VLAN 802.1Q** : une étiquette associe une trame à un VLAN sur les liens configurés pour transporter plusieurs VLAN.
14. **NET-014 — Spanning Tree** : une famille de protocoles bloque certains chemins redondants pour obtenir une topologie logique sans boucle de couche 2.
15. **NET-015 — Agrégation de liens** : plusieurs liens physiques peuvent être regroupés logiquement; répartition et résilience dépendent du protocole et du hachage.

## Famille 4 — Adressage IPv4 et IPv6

16. **NET-016 — Préfixe CIDR** : la longueur de préfixe distingue les bits réseau des bits hôte sans dépendre de classes historiques.
17. **NET-017 — Sous-réseau IPv4** : un préfixe découpe un espace d’adresses en sous-réseaux; capacité et adresses réservées dépendent du contexte.
18. **NET-018 — Passerelle par défaut** : un hôte envoie à son routeur les paquets destinés à des réseaux qu’il ne connaît pas localement.
19. **NET-019 — Paquet IPv6** : IPv6 utilise des adresses de 128 bits et un en-tête de base avec des extensions définies séparément.
20. **NET-020 — Neighbor Discovery** : IPv6 utilise ICMPv6 Neighbor Discovery pour découvrir des voisins et certaines fonctions de configuration de lien.

## Famille 5 — Routage et chemins

21. **NET-021 — Table de routage** : les routes associent des préfixes à des prochaines étapes ou interfaces selon des règles de sélection.
22. **NET-022 — Plus long préfixe correspondant** : un routeur choisit généralement la route correspondante la plus spécifique parmi les routes disponibles.
23. **NET-023 — Route statique et route dynamique** : une route peut être configurée manuellement ou apprise par un protocole, avec des compromis opérationnels.
24. **NET-024 — OSPF et état de liens** : OSPF diffuse des informations d’état de liens et calcule des chemins selon la topologie et les coûts configurés.
25. **NET-025 — BGP et systèmes autonomes** : BGP échange des routes entre systèmes autonomes selon des politiques; il ne choisit pas nécessairement le chemin géographiquement le plus court.

## Famille 6 — Transport et fiabilité

26. **NET-026 — Ports TCP et UDP** : les numéros de port distinguent des points de terminaison de transport dans un hôte, selon le protocole.
27. **NET-027 — Connexion TCP et poignée de main** : l’établissement TCP synchronise des états et numéros de séquence; ce n’est pas une preuve d’identité applicative.
28. **NET-028 — Contrôle de congestion TCP** : l’émetteur adapte sa charge en fonction des signaux de congestion; cela ne remplace pas le contrôle de flux.
29. **NET-029 — UDP et datagrammes** : UDP transporte des datagrammes sans établir les garanties d’ordre et de retransmission de TCP.
30. **NET-030 — QUIC et transport sur UDP** : QUIC fournit des flux fiables et un établissement sécurisé au-dessus d’UDP, avec comportement défini par ses versions.

## Famille 7 — Services réseau et applications

31. **NET-031 — DNS et résolution de noms** : le DNS associe des noms à des données publiées dans une hiérarchie distribuée, avec cache et durée de vie.
32. **NET-032 — Résolveur récursif et serveur faisant autorité** : le résolveur recherche une réponse pour un client; le serveur autoritaire publie les données d’une zone.
33. **NET-033 — DHCP et attribution IPv4** : DHCP peut fournir adresse et paramètres réseau via un échange de messages avec durée de bail.
34. **NET-034 — NAT et traduction d’adresses** : un dispositif modifie des champs de paquets selon une table; NAT n’est pas, en soi, un pare-feu.
35. **NET-035 — HTTP et échange requête-réponse** : HTTP structure des requêtes et réponses applicatives; son transport sous-jacent dépend de la version.

## Famille 8 — Réseaux sans fil et accès

36. **NET-036 — Cellule Wi-Fi et point d’accès** : un point d’accès relie des stations au réseau local en mode infrastructure; les échanges et fonctions dépendent du standard et de la configuration.
37. **NET-037 — Canaux et largeur de canal Wi-Fi** : les canaux occupent des bandes qui se chevauchent ou non selon la région, la bande et la norme.
38. **NET-038 — CSMA/CA et accès radio** : Wi-Fi coordonne l’accès au médium partagé par écoute et évitement de collisions, sans garantir l’absence de collisions.
39. **NET-039 — Itinérance entre points d’accès** : un client peut changer de point d’accès; le moment et la fluidité dépendent du client, du réseau et des mécanismes utilisés.
40. **NET-040 — Réseau cellulaire et cellules** : les stations de base desservent des zones radio qui se chevauchent; couverture et capacité dépendent du déploiement.

## Famille 9 — Sécurité et résilience

41. **NET-041 — TLS et canal chiffré** : TLS protège une connexion contre certaines menaces si la négociation, les certificats et les points d’extrémité sont correctement vérifiés.
42. **NET-042 — Certificat et chaîne de confiance** : les certificats lient une clé publique à des identités selon des règles de validation et des autorités de confiance.
43. **NET-043 — Pare-feu à états** : un pare-feu applique des règles et peut suivre l’état de connexions; sa couverture dépend du placement et de la politique.
44. **NET-044 — Segmentation réseau** : séparer des zones limite certains chemins et réduit la portée d’un incident, sans remplacer l’authentification.
45. **NET-045 — DDoS et saturation de capacité** : un déni de service distribué peut épuiser des ressources réseau ou applicatives; les mitigations dépendent de la couche visée.

## Famille 10 — Mesure et exploitation

46. **NET-046 — Ping et ICMP Echo** : un échange ICMP Echo teste une réponse sur un chemin, mais ne prouve pas la disponibilité d’une application.
47. **NET-047 — Traceroute et TTL** : des réponses liées à l’expiration du TTL/Hop Limit révèlent une partie du chemin, parfois incomplète ou filtrée.
48. **NET-048 — Capture de paquets** : une capture observe les trames visibles à un point de collecte et peut manquer des segments chiffrés ou des interfaces non observées.
49. **NET-049 — Débit utile et overhead** : en-têtes, acquittements et retransmissions réduisent le débit applicatif par rapport au débit brut du lien.
50. **NET-050 — Temps de convergence réseau** : après un changement ou une panne, les protocoles et équipements mettent un délai à stabiliser les chemins; ce délai varie selon la configuration.

## Méthode avant production

Chaque lot de dix sujets doit faire l’objet d’une recherche par concept, d’une sélection de références visuelles, d’une vérification des limites techniques et de dessins originaux en perspective. Aucune image trouvée ne sera réutilisée sans licence vérifiée et attribution compatible. Les SVG seront rendus, examinés individuellement et validés avant ajout au catalogue public.
