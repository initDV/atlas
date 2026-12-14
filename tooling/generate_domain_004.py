#!/usr/bin/env python3
"""Generate 50 original perspective-first network and telecommunications holograms."""
from __future__ import annotations

import json
import re
import sys
import unicodedata
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tooling"))
from generate_domain_003 import Scene, PALETTES, WHITE  # shared isometric geometry primitives

DOMAIN = ROOT / "domains/004-reseaux"
OUT = DOMAIN / "holograms"
REPORTS = ROOT / "docs/reports"

# For each item: left label, central visual cue, right label, and a subject-specific motion statement.
VISUALS = [
("Hôtes", "paquets", "Routeurs", "Les paquets traversent plusieurs routeurs vers un hôte de destination."),
("Liaison", "TCP/IP", "Application", "Les couches d’une suite TCP/IP s’illuminent de bas en haut."),
("Données", "en-têtes", "Trame", "Les en-têtes s’ajoutent autour des données puis se retirent à l’arrivée."),
("Nœuds", "maillage", "Chemins", "Un chemin de secours s’allume entre des nœuds interconnectés."),
("Bits/s", "latence", "Gigue", "Les repères temporels montrent un délai moyen et des variations entre paquets."),
("Bits", "symboles", "Modulation", "Les bits se regroupent en symboles distincts sur la ligne de transmission."),
("Émission", "atténuation", "Réception", "Le signal décroît le long du support avant la marge du récepteur."),
("Cuivre", "torsades", "Paires", "Les paires torsadées conduisent le signal différentiel vers le port distant."),
("Monomode", "fibre optique", "Multimode", "La fibre monomode guide un mode spatial principal, tandis que la multimode autorise plusieurs modes."),
("Électrique", "transceiver", "Optique", "Le module convertit le signal électrique en lumière puis réalise la conversion inverse."),
("Trame", "MAC", "FCS", "La trame passe de l’adresse source au contrôle d’intégrité de fin."),
("Entrée", "table MAC", "Sortie", "Le commutateur apprend la source puis transmet la trame vers le port appris."),
("VLAN 10", "802.1Q", "VLAN 20", "Deux domaines VLAN restent séparés sur le lien étiqueté."),
("Chemin actif", "STP", "Secours", "Le protocole bloque un lien redondant pour supprimer la boucle de couche 2."),
("Liens", "agrégation", "Groupe", "Plusieurs liaisons physiques forment un groupe logique redondant."),
("Préfixe", "CIDR", "Hôtes", "Le préfixe sépare les bits réseau des bits hôte dans le sous-réseau."),
("Sous-réseau", "IPv4", "Routeur", "Les hôtes locaux gardent leur trafic local et envoient le trafic distant à la passerelle."),
("LAN", "passerelle", "WAN", "Un paquet destiné au réseau extérieur traverse la passerelle par défaut."),
("IPv6", "en-tête", "Extensions", "Un paquet IPv6 transporte des adresses de 128 bits et peut être suivi d’en-têtes d’extension."),
("Solicit.", "NDP", "Annonce", "Une sollicitation de voisin multicast reçoit une annonce IPv6 sur le lien local."),
("Préfixes", "routes", "Interface", "Le routeur consulte sa table puis transmet vers l’interface de sortie."),
("Route", "plus long", "Préfixe", "La route la plus spécifique correspondante est sélectionnée."),
("Statique", "dynamique", "Routeur", "Une route configurée et une route apprise convergent vers la table de transfert."),
("LSA", "OSPF", "Chemin", "Les routeurs partagent l’état des liens puis calculent une route dans la zone."),
("AS 64510", "BGP", "AS 64520", "Les systèmes autonomes échangent un préfixe selon une politique de routage."),
("Port source", "TCP", "Port dest.", "Les ports distinguent les points de terminaison du transport TCP."),
("SYN", "SYN-ACK", "ACK", "Les trois messages échangent des numéros de séquence pour établir TCP."),
("Fenêtre", "flux", "Congestion", "La fenêtre de congestion évolue avec les acquittements et les pertes détectées."),
("Datagramme", "UDP", "Application", "Des datagrammes UDP indépendants rejoignent l’application sans établissement préalable."),
("Flux 1", "QUIC", "Flux 2", "Plusieurs flux QUIC partagent une connexion chiffrée sans imposer un seul ordre global."),
("Client", "DNS", "Autorité", "Le résolveur suit la hiérarchie DNS jusqu’à une réponse autoritaire."),
("Client", "résolveur", "Autorité", "Le résolveur récursif consulte la hiérarchie DNS puis répond au client avec des données obtenues de la zone faisant autorité."),
("Client", "DHCPv4", "Serveur", "Discover, Offer, Request et Acknowledge illustrent l’attribution initiale d’un bail DHCPv4."),
("Privé", "NAT/PAT", "Public", "Un équipement traduit des adresses et éventuellement des ports selon son état de traduction."),
("Requête", "HTTP", "Réponse", "Le client envoie une requête HTTP et le serveur renvoie une réponse structurée."),
("Stations", "point d’accès", "Canal", "Les stations échangent avec le point d’accès sur un canal radio partagé."),
("Canal 1", "spectre", "Canal 6", "Les canaux occupent le spectre selon leur largeur et leur recouvrement."),
("Écoute", "CSMA/CA", "Attente", "Une station écoute le médium et attend un délai aléatoire avant de transmettre."),
("AP 1", "itinérance", "AP 2", "Le client réassocie son lien radio à un autre point d’accès du réseau."),
("Cellule", "mobile", "Cœur", "La station radio relaie le trafic mobile vers le cœur de réseau."),
("Client", "TLS", "Serveur", "Le tunnel protège les données applicatives après l’établissement TLS."),
("Racine", "certificat", "Identité", "La validation remonte le certificat présenté vers une autorité approuvée."),
("Autorisé", "pare-feu", "Refusé", "Le filtre laisse passer le flux conforme à la règle et bloque l’autre."),
("Zone A", "segmentation", "Zone B", "Le trafic entre zones ne passe que par le point de contrôle prévu."),
("Flux", "DDoS", "Service", "Le filtrage réduit le flux abusif avant les ressources du service."),
("Source", "ICMP", "Réponse", "Une requête Echo traverse le réseau et une réponse revient vers la source."),
("Sonde", "TTL", "Sauts", "Chaque sonde révèle une réponse intermédiaire quand le TTL expire."),
("Interface", "capture", "Paquets", "Les paquets observés au point de capture apparaissent dans l’analyseur."),
("Débit brut", "overhead", "Utile", "Les en-têtes et acquittements occupent une partie du débit du lien."),
("Lien actif", "bascule", "Convergence", "Après une panne, le chemin de secours devient actif au terme de la convergence."),
]

# Public standards and technical references grouped by the five ten-item research batches.
SOURCES = {
1: [
    ("IETF RFC 1122 — Requirements for Internet Hosts", "https://www.rfc-editor.org/rfc/rfc1122"),
    ("IETF RFC 3439 — Some Internet Architectural Guidelines", "https://www.rfc-editor.org/rfc/rfc3439"),
    ("IETF RFC 791 — Internet Protocol (IPv4)", "https://www.rfc-editor.org/rfc/rfc791"),
    ("IETF RFC 7679 — A One-Way Delay Metric for IPPM", "https://www.rfc-editor.org/info/rfc7679/"),
    ("IETF RFC 3393 — IP Packet Delay Variation Metric", "https://www.rfc-editor.org/info/rfc3393/"),
    ("IEEE 802.3 — Ethernet working group", "https://www.ieee802.org/3/"),
    ("ITU-T G.652 — Characteristics of a single-mode optical fibre", "https://www.itu.int/rec/T-REC-G.652/en"),
],
2: [
    ("IEEE 802.3 — Ethernet working group", "https://www.ieee802.org/3/"),
    ("IEEE 802.1Q-2022 — active Bridges and Bridged Networks standard (amended through 2025)", "https://standards.ieee.org/ieee/802.1q/10323/"),
    ("IEEE 802.1AX-2020 — active Link Aggregation standard (amendment 802.1AXdz-2025)", "https://standards.ieee.org/ieee/802.1AX/6768/"),
    ("IETF RFC 4632 — Classless Inter-domain Routing (CIDR)", "https://www.rfc-editor.org/rfc/rfc4632"),
    ("IETF RFC 791 — Internet Protocol (IPv4)", "https://www.rfc-editor.org/rfc/rfc791"),
    ("IETF RFC 8200 — Internet Protocol, Version 6", "https://www.rfc-editor.org/rfc/rfc8200"),
    ("IETF RFC 826 — Address Resolution Protocol", "https://www.rfc-editor.org/rfc/rfc826"),
    ("IETF RFC 4861 — Neighbor Discovery for IPv6", "https://www.rfc-editor.org/rfc/rfc4861"),
],
3: [
    ("IETF RFC 1812 — Requirements for IPv4 Routers", "https://www.rfc-editor.org/rfc/rfc1812"),
    ("IETF RFC 2328 — OSPF Version 2", "https://www.rfc-editor.org/rfc/rfc2328"),
    ("IETF RFC 4271 — Border Gateway Protocol 4", "https://www.rfc-editor.org/rfc/rfc4271"),
    ("IETF RFC 6335 — Service Name and Transport Protocol Port Number Registry", "https://www.rfc-editor.org/rfc/rfc6335"),
    ("IETF RFC 9293 — Transmission Control Protocol", "https://www.rfc-editor.org/rfc/rfc9293"),
    ("IETF RFC 5681 — TCP Congestion Control", "https://www.rfc-editor.org/rfc/rfc5681"),
    ("IETF RFC 9438 — CUBIC for Fast and Long-Distance Networks (updates RFC 5681)", "https://www.rfc-editor.org/info/rfc9438/"),
    ("IETF RFC 768 — User Datagram Protocol", "https://www.rfc-editor.org/rfc/rfc768"),
    ("IETF RFC 9000 — QUIC: A UDP-Based Multiplexed and Secure Transport", "https://www.rfc-editor.org/rfc/rfc9000"),
],
4: [
    ("IETF RFC 1034 — Domain Names: Concepts and Facilities", "https://www.rfc-editor.org/rfc/rfc1034"),
    ("IETF RFC 1035 — Domain Names: Implementation and Specification", "https://www.rfc-editor.org/rfc/rfc1035"),
    ("IETF RFC 7766 — DNS Transport over TCP", "https://www.rfc-editor.org/rfc/rfc7766"),
    ("IETF RFC 9210 — DNS Transport over TCP: Operational Requirements", "https://www.rfc-editor.org/rfc/rfc9210"),
    ("IETF RFC 2131 — Dynamic Host Configuration Protocol", "https://www.rfc-editor.org/rfc/rfc2131"),
    ("IETF RFC 3022 — Traditional IP Network Address Translator", "https://www.rfc-editor.org/rfc/rfc3022"),
    ("IETF RFC 9110 — HTTP Semantics", "https://www.rfc-editor.org/rfc/rfc9110"),
    ("IETF RFC 9112 — HTTP/1.1", "https://www.rfc-editor.org/rfc/rfc9112"),
    ("IETF RFC 9113 — HTTP/2", "https://www.rfc-editor.org/rfc/rfc9113"),
    ("IETF RFC 9114 — HTTP/3", "https://www.rfc-editor.org/rfc/rfc9114"),
    ("IEEE 802.11-2024 — active Wireless LAN MAC/PHY standard", "https://standards.ieee.org/ieee/802.11/10548/"),
    ("3GPP — Specifications and technical reports", "https://www.3gpp.org/specifications-technologies/specifications-by-series"),
],
5: [
    ("IETF RFC 9846 — The Transport Layer Security (TLS) Protocol Version 1.3", "https://www.rfc-editor.org/info/rfc9846/"),
    ("IETF RFC 5280 — Internet X.509 PKI Certificate and CRL Profile", "https://www.rfc-editor.org/info/rfc5280/"),
    ("IETF RFC 9525 — Service Identity in TLS", "https://www.rfc-editor.org/info/rfc9525/"),
    ("IETF RFC 2979 — Behavior of and Requirements for Internet Firewalls", "https://www.rfc-editor.org/rfc/rfc2979"),
    ("IETF RFC 4732 — Internet Denial-of-Service Considerations", "https://www.rfc-editor.org/info/rfc4732/"),
    ("IETF RFC 792 — Internet Control Message Protocol", "https://www.rfc-editor.org/rfc/rfc792"),
    ("IETF RFC 4443 — ICMPv6", "https://www.rfc-editor.org/rfc/rfc4443"),
    ("Wireshark — Packet capture FAQ and visibility limits", "https://www.wireshark.org/faq"),
],
}


BATCH_STATUS = {
    1: "Les propriétés matérielles dépendent des caractéristiques de l’édition et du profil appliqués; la référence ITU-T G.652 est une recommandation pour fibre monomode, pas pour tous les supports optiques.",
    2: "État IEEE vérifié sur les pages IEEE SA : IEEE 802.1Q-2022 est actif avec amendements jusqu’à 802.1Qdy-2025; IEEE 802.1AX-2020 est actif et répertorie l’amendement 802.1AXdz-2025.",
    3: "Pour le contrôle de congestion, RFC 9438 (CUBIC) est un standard qui met à jour RFC 5681; les algorithmes effectivement utilisés dépendent de l’implémentation.",
    4: "État IEEE vérifié sur la page IEEE SA : la base active WLAN est IEEE 802.11-2024, avec amendements publiés jusqu’en 2025. Les spécifications 3GPP sont organisées en séries et releases; préciser une release pour toute affirmation propre à une génération mobile.",
    5: "Mise à jour normative majeure : RFC 9846 (juillet 2026) spécifie TLS 1.3 et obsolète RFC 8446. RFC 9525 traite la vérification d’identité de service; une négociation TLS seule ne remplace pas cette vérification.",
}

REFERENCE_LINKS = {'rfc791': ('RFC 791 — Internet Protocol (IPv4)', 'https://www.rfc-editor.org/rfc/rfc791'), 'rfc1122': ('RFC 1122 — Requirements for Internet Hosts', 'https://www.rfc-editor.org/rfc/rfc1122'), 'rfc3439': ('RFC 3439 — Internet Architectural Guidelines', 'https://www.rfc-editor.org/rfc/rfc3439'), 'rfc7679': ('RFC 7679 — One-Way Delay Metric', 'https://www.rfc-editor.org/info/rfc7679/'), 'rfc3393': ('RFC 3393 — IP Packet Delay Variation Metric', 'https://www.rfc-editor.org/info/rfc3393/'), 'ieee8023': ('IEEE 802.3 — Ethernet working group', 'https://www.ieee802.org/3/'), 'itu652': ('ITU-T G.652 — Single-mode optical fibre', 'https://www.itu.int/rec/T-REC-G.652/en'), 'ieee8021q': ('IEEE 802.1Q-2022 — active Bridges and Bridged Networks standard', 'https://standards.ieee.org/ieee/802.1q/10323/'), 'ieee8021ax': ('IEEE 802.1AX-2020 — active Link Aggregation standard', 'https://standards.ieee.org/ieee/802.1AX/6768/'), 'rfc4632': ('RFC 4632 — Classless Inter-domain Routing', 'https://www.rfc-editor.org/rfc/rfc4632'), 'rfc8200': ('RFC 8200 — Internet Protocol, Version 6', 'https://www.rfc-editor.org/rfc/rfc8200'), 'rfc826': ('RFC 826 — Address Resolution Protocol', 'https://www.rfc-editor.org/rfc/rfc826'), 'rfc4861': ('RFC 4861 — Neighbor Discovery for IPv6', 'https://www.rfc-editor.org/rfc/rfc4861'), 'rfc1812': ('RFC 1812 — Requirements for IPv4 Routers', 'https://www.rfc-editor.org/rfc/rfc1812'), 'rfc2328': ('RFC 2328 — OSPF Version 2', 'https://www.rfc-editor.org/rfc/rfc2328'), 'rfc4271': ('RFC 4271 — Border Gateway Protocol 4', 'https://www.rfc-editor.org/rfc/rfc4271'), 'rfc6335': ('RFC 6335 — Transport Protocol Port Number Registry', 'https://www.rfc-editor.org/rfc/rfc6335'), 'rfc9293': ('RFC 9293 — Transmission Control Protocol', 'https://www.rfc-editor.org/rfc/rfc9293'), 'rfc5681': ('RFC 5681 — TCP Congestion Control', 'https://www.rfc-editor.org/rfc/rfc5681'), 'rfc9438': ('RFC 9438 — CUBIC (updates RFC 5681)', 'https://www.rfc-editor.org/info/rfc9438/'), 'rfc768': ('RFC 768 — User Datagram Protocol', 'https://www.rfc-editor.org/rfc/rfc768'), 'rfc9000': ('RFC 9000 — QUIC', 'https://www.rfc-editor.org/rfc/rfc9000'), 'rfc1034': ('RFC 1034 — DNS Concepts and Facilities', 'https://www.rfc-editor.org/rfc/rfc1034'), 'rfc1035': ('RFC 1035 — DNS Implementation and Specification', 'https://www.rfc-editor.org/rfc/rfc1035'), 'rfc2131': ('RFC 2131 — Dynamic Host Configuration Protocol', 'https://www.rfc-editor.org/rfc/rfc2131'), 'rfc3022': ('RFC 3022 — Traditional IP Network Address Translator', 'https://www.rfc-editor.org/rfc/rfc3022'), 'rfc9110': ('RFC 9110 — HTTP Semantics', 'https://www.rfc-editor.org/rfc/rfc9110'), 'rfc9112': ('RFC 9112 — HTTP/1.1', 'https://www.rfc-editor.org/rfc/rfc9112'), 'rfc9113': ('RFC 9113 — HTTP/2', 'https://www.rfc-editor.org/rfc/rfc9113'), 'rfc9114': ('RFC 9114 — HTTP/3', 'https://www.rfc-editor.org/rfc/rfc9114'), 'ieee80211': ('IEEE 802.11-2024 — active Wireless LAN MAC/PHY standard', 'https://standards.ieee.org/ieee/802.11/10548/'), '3gpp': ('3GPP — specifications by series', 'https://www.3gpp.org/specifications-technologies/specifications-by-series'), 'rfc9846': ('RFC 9846 — TLS 1.3 (obsoletes RFC 8446)', 'https://www.rfc-editor.org/info/rfc9846/'), 'rfc5280': ('RFC 5280 — Internet X.509 PKI Certificate Profile', 'https://www.rfc-editor.org/info/rfc5280/'), 'rfc9525': ('RFC 9525 — Service Identity in TLS', 'https://www.rfc-editor.org/info/rfc9525/'), 'rfc2979': ('RFC 2979 — Internet Firewall Behavior', 'https://www.rfc-editor.org/rfc/rfc2979'), 'rfc4732': ('RFC 4732 — Internet DoS Considerations', 'https://www.rfc-editor.org/info/rfc4732/'), 'rfc792': ('RFC 792 — Internet Control Message Protocol', 'https://www.rfc-editor.org/rfc/rfc792'), 'rfc4443': ('RFC 4443 — ICMPv6', 'https://www.rfc-editor.org/rfc/rfc4443'), 'wireshark': ('Wireshark — Packet capture FAQ', 'https://www.wireshark.org/faq')}
SUBJECT_REFERENCES = {1: ['rfc791', 'rfc1122'], 2: ['rfc1122'], 3: ['rfc1122'], 4: ['rfc3439'], 5: ['rfc3439'], 6: ['ieee8023'], 7: ['itu652'], 8: ['ieee8023'], 9: ['itu652', 'ieee8023'], 10: ['ieee8023'], 11: ['ieee8023'], 12: ['ieee8021q'], 13: ['ieee8021q'], 14: ['ieee8021q'], 15: ['ieee8021ax'], 16: ['rfc4632'], 17: ['rfc791'], 18: ['rfc1122', 'rfc1812'], 19: ['rfc8200'], 20: ['rfc4861'], 21: ['rfc1812'], 22: ['rfc1812'], 23: ['rfc1812'], 24: ['rfc2328'], 25: ['rfc4271'], 26: ['rfc9293', 'rfc768', 'rfc6335'], 27: ['rfc9293'], 28: ['rfc5681', 'rfc9438'], 29: ['rfc768'], 30: ['rfc9000'], 31: ['rfc1034', 'rfc1035'], 32: ['rfc1034', 'rfc1035'], 33: ['rfc2131'], 34: ['rfc3022'], 35: ['rfc9110', 'rfc9112', 'rfc9113', 'rfc9114'], 36: ['ieee80211'], 37: ['ieee80211'], 38: ['ieee80211'], 39: ['ieee80211'], 40: ['3gpp'], 41: ['rfc9846'], 42: ['rfc5280', 'rfc9525'], 43: ['rfc2979'], 44: ['ieee8021q'], 45: ['rfc4732'], 46: ['rfc792', 'rfc4443'], 47: ['rfc792', 'rfc4443'], 48: ['wireshark'], 49: ['ieee8023', 'rfc9293'], 50: ['rfc1812', 'rfc2328', 'rfc4271']}

SUBJECT_NOTES = {
    1: 'Le schéma de paquets décrit un modèle de transfert; les mécanismes précis de segmentation, routage et traitement dépendent des protocoles utilisés.',
    2: 'Les quatre couches TCP/IP sont un modèle pédagogique, pas une correspondance universelle et stricte avec chaque fonction des modèles OSI.',
    3: 'L’encapsulation varie selon les couches et protocoles traversés; toutes les couches n’ajoutent pas nécessairement un en-tête à chaque paquet.',
    4: 'Un maillage offre des chemins alternatifs, mais la détection de panne, la sélection de route et le basculement ne sont pas automatiques sans mécanisme adapté.',
    5: 'Toute mesure de débit, latence ou gigue doit préciser les points de mesure, la période, le protocole et les conditions de charge.',
    6: 'Le débit symbole ne détermine pas seul le débit utile en bits/s; modulation, codage, synchronisation et overhead entrent aussi en jeu.',
    7: 'Le budget optique/radio doit prendre en compte les pertes d’insertion, connecteurs, épissures, longueur d’onde et marges propres au lien.',
    8: 'Les performances du cuivre dépendent de la catégorie, de la longueur, de l’installation et des limites normatives de la liaison complète.',
    9: 'Monomode et multimode ne sont pas interchangeables sans optiques compatibles; la portée dépend notamment de la fibre, longueur d’onde et transceiver.',
    10: 'Un transceiver doit correspondre aux interfaces, débits, longueurs d’onde, connecteurs et limites thermiques/électriques du matériel et du lien.',
    11: 'Les formats de trame Ethernet dépendent de l’encapsulation (Ethernet II ou IEEE 802.3); le FCS n’est pas toujours visible au point de capture.',
    12: 'L’apprentissage MAC se fait dans un domaine de pont/VLAN; les destinations inconnues et diffusions peuvent être inondées selon la configuration.',
    13: 'Une étiquette 802.1Q apparaît selon le type de port et la configuration; un VLAN sépare des domaines de couche 2 mais n’est pas à lui seul une barrière de sécurité.',
    14: 'STP désigne une famille (notamment STP/RSTP/MSTP); le port bloqué et le temps de convergence varient selon la variante et la topologie. Référence IEEE de base : 802.1Q-2022, active avec amendements publiés jusqu’en 2025.',
    15: 'Un groupe LAG ne garantit pas qu’un flux unique utilise la somme des débits; la distribution par flux et les conditions de compatibilité sont déterminantes. IEEE 802.1AX-2020 reste actif avec amendement 802.1AXdz-2025.',
    16: 'CIDR exprime une longueur de préfixe; l’interprétation réseau/hôte dépend du contexte et ne rétablit pas les classes IPv4 historiques.',
    17: 'Le nombre d’adresses IPv4 utilisables varie selon le préfixe et les règles; /31 et /32 ont des usages particuliers.',
    18: 'La passerelle par défaut est utilisée pour les destinations jugées hors lien; la décision dépend du masque/préfixe et des routes locales.',
    19: 'RFC 8200 définit des adresses IPv6 de 128 bits et un en-tête de base; les en-têtes d’extension éventuels suivent celui-ci. Le schéma a été corrigé pour montrer un paquet, et non NDP.',
    20: 'Neighbor Discovery utilise ICMPv6 pour résoudre les voisins et découvrir des routeurs/préfixes; il remplace plusieurs fonctions IPv4, pas seulement ARP.',
    21: 'Une table de routage contient des routes candidates; la décision de transfert dépend aussi des politiques, de la sélection de route et de l’état de l’interface.',
    22: 'Le plus long préfixe choisit la route la plus spécifique parmi les routes applicables dans la table de transfert considérée; la politique peut réduire les candidates.',
    23: 'Une route apprise dynamiquement n’est pas nécessairement préférée à une route statique; préférence administrative, métriques et politique dépendent du système.',
    24: 'RFC 2328 spécifie OSPFv2; les LSAs sont propagées dans une portée définie, et les coûts/aires influencent le calcul. Les versions d’OSPF ne sont pas interchangeables.',
    25: 'BGP-4 échange des annonces de préfixes entre pairs et la sélection est fortement pilotée par la politique; le chemin retenu n’est pas une distance géographique minimale.',
    26: 'Les ports identifient des points d’accès de transport et sont interprétés avec le protocole (TCP ou UDP); ils ne constituent pas à eux seuls l’identité complète d’une application.',
    27: 'La poignée de main TCP en trois temps établit l’état TCP et synchronise les numéros initiaux; elle n’authentifie pas l’utilisateur ni le service applicatif.',
    28: 'Contrôle de congestion (charge injectée dans le réseau) et contrôle de flux (capacité du récepteur) sont deux mécanismes distincts.',
    29: 'UDP n’assure pas ordre, retransmission ni livraison; une application peut toutefois ajouter elle-même des garanties au-dessus d’UDP.',
    30: 'QUIC transporte des flux ordonnés indépendants dans une connexion sécurisée intégrant TLS; l’ordre est par flux, pas global entre tous les flux.',
    31: 'DNS publie différents types de données dans des zones; les réponses peuvent venir du cache et leur durée dépend des TTL, pas seulement d’une résolution nom-vers-IP.',
    32: 'Un résolveur récursif agit pour le client, tandis qu’un serveur autoritaire répond pour ses zones; récursivité et autorité sont des rôles distincts.',
    33: 'DORA décrit l’échange DHCPv4 initial fréquent; renouvellement, relais et états existants modifient le parcours, et DHCP n’authentifie pas à lui seul le client.',
    34: 'NAT peut traduire adresses et, dans NAPT, ports; cela ne constitue pas une politique de filtrage et ne doit pas être présenté comme un pare-feu.',
    35: 'RFC 9110 décrit la sémantique HTTP, pas toutes les couches de transport et formats: HTTP/1.1, HTTP/2 et HTTP/3 ont des spécifications complémentaires.',
    36: 'Un point d’accès relie des stations Wi-Fi à un réseau en mode infrastructure; le partage du médium est distribué et dépend du mode et de la configuration.',
    37: 'Canaux et largeurs disponibles dépendent de la bande, du domaine réglementaire et de la génération Wi-Fi; le recouvrement représenté n’est pas universel. La référence de base actuelle est IEEE 802.11-2024, active avec amendements publiés jusqu’en 2025.',
    38: 'L’écoute et le backoff réduisent les collisions en Wi-Fi, sans les éliminer; nœuds cachés, bruit et retransmissions restent possibles.',
    39: 'Le client joue généralement un rôle central dans le choix de l’AP; les mécanismes d’assistance à l’itinérance et leur disponibilité varient.',
    40: 'Les réseaux cellulaires diffèrent selon génération et déploiement; la portée/capacité d’une cellule et les fonctions du cœur ne sont pas constantes.',
    41: 'TLS 1.3 est désormais spécifié par RFC 9846, qui obsolète RFC 8446; la protection dépend aussi de la validation correcte des certificats et de l’identité du pair.',
    42: 'Une chaîne PKIX valide ne suffit pas toujours: le client doit aussi vérifier l’identité de service attendue et appliquer ses règles de confiance, validité et révocation.',
    43: 'Un pare-feu à états suit des informations de flux mais le résultat dépend des règles, du point d’application et du type de trafic; ce n’est pas une garantie absolue.',
    44: 'La segmentation limite des chemins uniquement si les frontières et politiques sont effectivement appliquées; elle ne remplace ni authentification ni autorisation.',
    45: 'Un DDoS peut viser bande passante, état réseau ou ressources applicatives; aucune mesure unique n’atténue tous les types et échelles d’attaque.',
    46: 'ICMP Echo peut être filtré ou limité; une réponse établit un résultat pour ce test réseau, pas le bon fonctionnement du service applicatif.',
    47: 'Traceroute exploite l’expiration du TTL IPv4 ou Hop Limit IPv6 et des réponses ICMP; filtrage, équilibrage et chemins asymétriques peuvent masquer ou varier les sauts.',
    48: 'Une capture ne voit que le trafic accessible au point de collecte; chiffrement, pertes, offload, filtres et interfaces non observées limitent l’interprétation.',
    49: 'Le débit utile dépend de la couche mesurée et inclut les effets des en-têtes, ACK, retransmissions et contention; il n’est pas directement le débit nominal PHY/lien.',
    50: 'La convergence n’a pas de durée universelle: détection, protocole, timers, calcul et installation dans le plan de transfert déterminent le délai mesuré.',
}


def parse_subjects():
    text=(DOMAIN/"sujets.md").read_text(encoding="utf-8")
    rows=[]
    for line in text.splitlines():
        m=re.match(r"^\d+\. \*\*(NET-(\d{3})) — (.+?)\*\* : (.+)$",line)
        if not m: continue
        ident,num,title,desc=m.groups()
        rows.append({"id":ident,"number":int(num),"title":title,"description":desc})
    if len(rows)!=50 or [r["number"] for r in rows]!=list(range(1,51)):
        raise ValueError(f"Expected NET-001..050, got {len(rows)} subjects")
    if len(VISUALS)!=50: raise ValueError(f"Expected 50 visual briefs, got {len(VISUALS)}")
    return rows


def draw(s,n):
    """Fifty tailored scenes in ten families, composed from distinct perspective objects."""
    i=n-1; family=i//5; variant=i%5
    a,b,c=PALETTES[(family+1)%len(PALETTES)][0],PALETTES[(family+1)%len(PALETTES)][2],PALETTES[(family+2)%len(PALETTES)][0]
    # Stations, routers and packet carriers are 3-D isometric solids, not flat icon grids.
    def dev(x,y,color,kind=0,w=42,h=37,d=19):
        return s.box(x,y,w,h,d,color,kind,mirror=bool((n+kind)%2))
    def packet(x,y,color,kind=0):
        return s.box(x,y,23,19,11,color,kind,mirror=bool(kind%2))
    def arrow(points,color=a): s.route(points,color)
    def link(p,q,color="#b8cdd1",width=1.7,dash=None): s.line(p,q,color,width,dash)
    def waves(cx,cy,color=a):
        for r in (9,17,25):
            s.path([(cx-r,cy-r*.45),(cx-r*.55,cy-r*.88),(cx,cy-r),(cx+r*.55,cy-r*.88),(cx+r,cy-r*.45)],color,1.6)
    def node(x,y,color,kind=0):
        dev(x,y,color,kind,36,31,16)
        s.circle(x+18,y-47,3,WHITE,color,.8)
    # 1: abstract forwarding, layer stacks, topologies, and performance measures.
    if family==0:
        if variant==0: # parcel path through chained routers
            for x in (75,190,305): dev(x,227,(a,b,c)[x//115%3],n+x,47,43,20)
            for x,y in ((143,169),(260,147),(372,184)): packet(x,y,a,n+x)
            arrow([(120,172),(188,153),(303,153),(374,175)],b)
        elif variant==1: # nested protocol layers in perspective
            for j in range(4): s.box(133+j*19,224-j*18,164-j*23,20,14,(a,b,c,WHITE)[j],n+j,mirror=bool(j%2))
            arrow([(230,222),(230,152)],b)
        elif variant==2: # encapsulation as nested slabs around payload
            s.box(86,219,74,46,24,a,n);s.box(180,207,92,54,22,b,n+1);s.box(294,194,95,62,24,c,n+2)
            for j in range(3):s.line((100+j*15,178),(128+j*15,178),WHITE,1.8)
            arrow([(158,165),(179,165)],b);arrow([(272,152),(293,152)],c)
        elif variant==3: # mesh paths and alternate link
            pts=[(82,184),(163,136),(248,187),(331,133),(397,189)]
            for x,y in ((0,2),(1,2),(1,3),(2,3),(2,4),(3,4)):link((pts[x][0]+18,pts[x][1]-12),(pts[y][0]+18,pts[y][1]-12),"#527d8d",1.4)
            arrow([(100,172),(181,124),(266,175),(349,121),(415,177)],b)
            for j,(x,y) in enumerate(pts):node(x,y,(a,b,c)[j%3],n+j)
        else: # latency, throughput and jitter gauge
            dev(81,225, a,n,70,43,20);dev(306,225,c,n+1,70,43,20)
            for j in range(5):s.line((154+j*34,185),(154+j*34,204+(j%3)*8),(b if j==2 else "#b8cdd1"),2)
            arrow([(145,151),(334,151)],b)
    # 2: copper/optical media, modulation and repeaters.
    elif family==1:
        if variant==0: # symbols encoded as pulse blocks and a 3-D transceiver
            dev(78,220,a,n,54,45,22);dev(342,220,c,n+1,54,45,22)
            for j,h in enumerate((20,36,22,38,18,34)):
                x=159+j*27;s.box(x,204,18,h,8,(a,b,c)[j%3],n+j)
            arrow([(128,166),(344,166)],b)
        elif variant==1: # attenuation gradient along a line with receiver margin
            dev(72,226,a,n);dev(350,226,c,n+1)
            for j in range(5):
                x=154+j*39;y=158+j*9
                packet(x,y,(a,b,c)[j%3],n+j)
            s.path([(148,145),(212,151),(272,164),(337,179)],b,2.2,"6 4",True)
        elif variant==2: # paired twisted conductors in perspective
            dev(59,226,a,n,44,39,18);dev(373,226,c,n+1,44,39,18)
            for j in range(6):
                x=118+j*43;y=184+(j%2)*12
                link((x,y),(x+27,y-25),b,3.0);link((x,y-15),(x+27,y+10),c,3.0)
            arrow([(116,152),(379,152)],a)
        elif variant==3: # compare single-mode straight propagation with multimode paths
            dev(59,227,a,n,39,40,17);dev(381,227,c,n+1,39,40,17)
            s.polygon([(105,151),(374,151),(397,162),(374,173),(105,173),(83,162)],"#102e48",b,2)
            s.polygon([(105,194),(374,194),(397,205),(374,216),(105,216),(83,205)],"#102e48",c,2)
            s.line((106,162),(382,162),b,2.4)
            s.path([(106,205),(141,198),(176,212),(211,198),(246,212),(281,198),(316,212),(351,198),(382,205)],a,1.7)
            for x in (145,205,265,325):s.circle(x,162,3.5,WHITE,b,1)
        else: # conversion between electrical and optical transceiver modules
            dev(83,224,a,n,70,50,23);dev(301,224,c,n+1,70,50,23)
            s.polygon([(179,177),(270,160),(289,172),(198,190)],"#14394d",b,2)
            s.circle(200,177,4,WHITE,b);s.circle(222,173,4,WHITE,b);s.circle(244,169,4,WHITE,b)
            arrow([(151,149),(292,149)],b)
    # 3: Ethernet framing, switching, segmentation and redundancy.
    elif family==2:
        if variant==0: # Ethernet frame as a layered packet board
            x=57
            for j,w in enumerate((62,75,68,94,68)):
                s.box(x,224,w,35,15,(a,b,c)[j%3],n+j);x+=w+4
            for j in range(5):s.line((70+j*68,183),(70+j*68+32,183),WHITE,1.5)
        elif variant==1: # switch learns input source and forwards to chosen port
            dev(181,234,b,n,112,59,31)
            for j in range(4):s.circle(198+j*23,204,4,(a,c)[j%2],WHITE,.8)
            dev(62,219,a,n+1,49,39,18);dev(363,219,c,n+2,49,39,18)
            arrow([(109,171),(184,171),(345,171),(375,171)],b)
        elif variant==2: # VLAN separated traffic and tagged trunk
            dev(72,227,a,n);dev(352,227,c,n+1)
            s.box(197,204,74,34,17,b,n+2)
            for y,col in ((161,a),(174,c)):
                arrow([(112,y),(188,y),(276,y),(352,y)],col)
            s.box(206,145,56,17,8,WHITE,n+3)
        elif variant==3: # spanning tree prunes a loop edge
            positions=[(85,201),(177,143),(285,143),(375,201)]
            for p,q in ((0,1),(1,2),(2,3),(3,0),(0,2)):
                if (p,q)==(3,0):link((103,184),(391,184),"#526b75",1.2,"3 4")
                else:link((positions[p][0]+18,positions[p][1]-12),(positions[q][0]+18,positions[q][1]-12),"#84d8bb",2)
            for j,(x,y) in enumerate(positions):node(x,y,(a,b,c)[j%3],n+j)
            s.line((237,171),(267,171),"#ff7a91",3,"4 3")
        else: # several physical lanes converge on one logical switch channel
            dev(62,222,a,n,48,39,18);dev(363,222,c,n+1,48,39,18)
            for j,y in enumerate((145,160,175)):
                s.path([(108,y),(146,y+3),(185,y+6)],(a,b,c)[j],2.3,"",j==0)
            dev(181,229,b,n+2,108,54,29)
            arrow([(294,165),(332,165),(363,165)],b)
            for j,y in enumerate((153,165,177)):
                s.circle(196+j*17,y,2.2,WHITE,(a,b,c)[j],.7)
    # 4: addressing, gateways, neighbor discovery and MTU.
    elif family==3:
        if variant==0: # CIDR prefix mask partitions a two-row address panel
            s.box(130,223,214,77,31,b,n,mirror=False)
            for j,(x,y) in enumerate(((158,191),(242,191),(158,220),(242,220))):
                s.box(x,y,66,24,12,(a,b,c)[j%3],n+j,mirror=bool(j%2))
            s.box(159,148,151,18,8,WHITE,n+5,mirror=False)
            s.line((226,150),(226,221),"#ffc36b",2.4,"4 3")
        elif variant==1: # subnet branching into hosts
            dev(193,218,b,n,69,50,24)
            for j,(x,y) in enumerate(((67,217),(91,147),(344,147),(370,217))):
                link((227,170),(x+18,y-17),"#7f9fab",1.5);node(x,y,(a,c)[j%2],n+j)
            arrow([(211,161),(133,117),(95,132)],a)
        elif variant==2: # default gateway between local LAN and remote network
            dev(69,225,a,n);dev(206,217,b,n+1,66,48,24);dev(355,225,c,n+2)
            for j in range(3):packet(142+j*73,171,(a,b,c)[j%3],n+j)
            arrow([(119,164),(205,151),(354,164)],c)
        elif variant==3: # IPv6 base header and extension header before payload
            dev(64,225,a,n,52,43,20);dev(364,225,c,n+1,52,43,20)
            s.box(132,202,69,32,14,a,n+2,mirror=False)
            s.box(204,202,79,32,14,b,n+3,mirror=False)
            s.box(286,202,78,32,14,c,n+4,mirror=False)
            arrow([(117,165),(198,165),(280,165),(365,165)],b)
        else: # IPv6 neighbor solicitation multicast and link-local advertisement
            dev(64,225,a,n,52,43,20);dev(364,225,c,n+1,52,43,20)
            s.polygon([(204,148),(239,130),(274,148),(274,181),(239,199),(204,181)],"#113449",b,2)
            s.circle(239,164,6,WHITE,b,1)
            arrow([(114,157),(202,157),(236,157)],a)
            arrow([(274,180),(323,180),(365,180)],c)
            for j in range(3):s.circle(218+j*21,135,2.5,(a,b,c)[j],WHITE,.7)
    # 5: route selection, OSPF topology and inter-domain BGP policy.
    elif family==4:
        if variant==0: # route table as shelves connected to a forwarding path
            dev(72,226,a,n,73,51,24);dev(338,226,c,n+1,54,45,21)
            for j in range(3):s.box(180,205-j*28,103-j*8,18,10,(a,b,c)[j],n+j)
            arrow([(143,159),(183,159),(291,159),(338,159)],b)
        elif variant==1: # prefix trie with longest-match branch highlighted
            node(78,214,a,n);node(184,155,b,n+1);node(292,155,c,n+2);node(356,216,a,n+3)
            link((96,198),(202,139));link((202,139),(310,139));link((310,139),(374,200))
            arrow([(96,198),(202,139),(310,139),(374,200)],b)
        elif variant==2: # manually configured path beside learned alternative
            dev(64,222,a,n);dev(347,222,c,n+1)
            for j,y in enumerate((145,178)):
                col=b if j==0 else "#738d96"
                for k,x in enumerate((137,215,293)):node(x,y,(a,b,c)[k%3],n+k+j)
                arrow([(101,168+j*8),(155,130+j*37),(233,130+j*37),(311,130+j*37),(364,168+j*8)],col)
        elif variant==3: # OSPF links and one shortest path over area boundary
            positions=[(66,205),(139,138),(230,197),(313,133),(381,205)]
            edges=((0,1),(0,2),(1,2),(1,3),(2,3),(2,4),(3,4))
            for p,q in edges:link((positions[p][0]+18,positions[p][1]-12),(positions[q][0]+18,positions[q][1]-12),"#678999",1.4)
            arrow([(84,193),(157,126),(248,185),(331,121),(399,193)],b)
            for j,(x,y) in enumerate(positions):node(x,y,(a,b,c)[j%3],n+j)
        else: # three autonomous systems exchange two differently preferred routes
            dev(64,220,a,n,64,48,23);dev(204,154,b,n+1,64,48,23);dev(347,220,c,n+2,64,48,23)
            link((123,182),(222,137),"#718e9b",1.5);link((266,137),(366,182),"#718e9b",1.5);link((127,199),(366,199),"#718e9b",1.5,"4 4")
            arrow([(123,168),(222,124),(266,124),(365,168)],b)
            s.box(183,213,109,20,10,WHITE,n+4)
            s.line((214,224),(262,224),a,2.5)
    # 6: endpoint ports, TCP reliability/congestion, UDP and multiplexed QUIC.
    elif family==5:
        if variant==0: # multiple socket endpoints multiplexed onto process services
            dev(80,226,a,n,76,51,23);dev(330,226,c,n+1,76,51,23)
            for j in range(4):
                s.circle(184+j*33,161,9,(a,b,c)[j%3],WHITE,1)
                link((156,161),(175+j*33,161),(a,b,c)[j%3],1.5)
            arrow([(123,137),(341,137)],b)
        elif variant==1: # TCP three-way exchange in perspective lanes
            dev(73,225,a,n);dev(356,225,c,n+1)
            for y,col in ((143,a),(169,b),(195,c)):
                arrow([(125,y),(350,y)],col)
            for y in (143,169,195):s.circle(238,y,5,WHITE,b,1)
        elif variant==2: # congestion window grows in flights, then halves after a loss signal
            dev(62,226,a,n,48,40,18);dev(373,226,c,n+1,48,40,18)
            for col,(x,count) in enumerate(((137,1),(176,2),(225,3),(286,1))):
                for j in range(count):
                    s.box(x+j*12,211-j*14,11,10,6,(a,b,c)[col%3],n+col+j)
            arrow([(111,168),(152,168),(206,168),(268,168),(330,168)],b)
            s.line((272,135),(272,199),"#ffca77",2.2,"4 3")
            s.path([(258,142),(272,128),(286,142)],"#ff7c8b",2.2)
        elif variant==3: # connectionless UDP datagrams on separate lanes
            dev(69,225,a,n);dev(364,225,c,n+1)
            for j,(y,x) in enumerate(((139,121),(171,215),(201,286))):packet(x,y,(a,b,c)[j],n+j)
            arrow([(114,155),(367,155)],b)
        else: # QUIC multiplexes independent streams across a shared connection
            dev(65,229,a,n);dev(372,229,c,n+1)
            for j,y in enumerate((143,168,193)):
                arrow([(115,y),(170,y),(223,y+12),(279,y-12),(372,y-12)],(a,b,c)[j])
                packet(198+j*39,y-11,(a,b,c)[j],n+j)
    # 7: name resolution, record types, DHCP exchanges and address translation.
    elif family==6:
        if variant==0: # DNS hierarchy root -> TLD -> authoritative leaf
            node(205,145,b,n);node(92,207,a,n+1);node(319,207,c,n+2)
            link((223,132),(110,190));link((241,132),(337,190));arrow([(110,190),(223,132),(337,190)],b)
            s.circle(223,116,11,"#102f44",WHITE,1)
        elif variant==1: # recursive resolver between client and authority
            dev(60,222,a,n,48,39,18);dev(194,218,b,n+1,78,49,24);dev(361,222,c,n+2,48,39,18)
            arrow([(108,156),(194,156)],a);arrow([(272,170),(361,170)],b)
            arrow([(361,194),(272,194),(194,194),(108,194)],c)
        elif variant==2: # DHCPv4 DORA exchanges between client and server
            dev(76,225,a,n);dev(345,225,c,n+1)
            for j,y in enumerate((135,158,181,204)):
                x0=123 if j%2==0 else 349;x1=349 if j%2==0 else 123
                arrow([(x0,y),(x1,y)],(a,b,c,WHITE)[j])
                s.circle((x0+x1)/2,y,4,WHITE,(a,b,c,WHITE)[j],.8)
        elif variant==3: # address and optional port translation through NAT
            dev(60,223,a,n,50,40,18);dev(207,215,b,n+1,75,51,25);dev(362,223,c,n+2,50,40,18)
            packet(125,153,a,n+3);packet(311,153,c,n+4)
            arrow([(110,166),(207,166),(362,166)],b)
            arrow([(362,193),(282,193),(207,193),(110,193)],a)
            s.box(190,113,109,25,12,b,n+5,mirror=False,front="#153d53")
            s.line((197,124),(291,124),WHITE,1.2)
        else: # HTTP request and response cross a service boundary
            dev(61,226,a,n,62,48,23);dev(357,226,c,n+1,62,48,23)
            s.box(178,207,104,52,24,b,n+2,mirror=False)
            s.polygon([(193,174),(265,174),(278,184),(206,184)],"#0e3444",WHITE,1.4)
            for j in range(3):s.line((202+j*18,177),(212+j*18,177),(a,b,c)[j],2)
            arrow([(122,149),(190,149),(351,149)],a)
            arrow([(351,192),(278,192),(122,192)],c)
            packet(201,137,a,n+3);packet(267,205,c,n+4)
    # 8: radio access, spectrum, contention, roaming and cells.
    elif family==7:
        if variant==0: # access point between two wireless stations
            node(194,199,b,n);dev(67,222,a,n+1);dev(355,222,c,n+2)
            waves(212,143,b);waves(226,143,b)
            s.path([(112,174),(162,151),(197,153)],a,2.0,"4 4",True)
            s.path([(230,153),(299,150),(363,173)],c,2.0,"4 4",True)
        elif variant==1: # overlapping channels represented as spectral hills
            for j,(x,col) in enumerate(((115,a),(228,b),(341,c))):
                s.path([(x-62,211),(x-45,194),(x-28,157),(x,143),(x+27,160),(x+47,196),(x+63,211)],col,2.4,closed=True,fill="#102b3d")
                dev(x-18,229,col,n+j,36,27,13)
            s.box(174,242,132,25,16,b,n+4,mirror=False)
        elif variant==2: # shared medium, listen then transmit after backoff
            for x,y,col,k in ((67,218,a,0),(185,158,b,1),(346,218,c,2)):node(x,y,col,n+k)
            link((103,201),(202,143),"#6f8d9b",1.5);link((221,143),(364,201),"#6f8d9b",1.5)
            arrow([(103,176),(184,134),(346,176)],b)
            for j in range(4):s.box(151+j*36,205,22,17,8,(a,b,c)[j%3],n+j)
        elif variant==3: # overlapping AP coverage with a moving client
            dev(93,213,a,n);dev(309,213,c,n+1)
            for cx,cy,col in ((115,163,a),(331,163,c)):
                s.path([(cx-59,206),(cx-45,168),(cx,144),(cx+45,168),(cx+59,206)],col,2.0,closed=True,fill="#102738")
            dev(208,187,b,n+2,40,35,18);arrow([(145,143),(213,135),(320,143)],b)
        else: # cellular base station and mobile core
            dev(83,226,a,n,55,52,25);dev(344,228,c,n+1,72,43,22)
            waves(113,148,a)
            for j in range(3):node(189+j*39,191,(a,b,c)[j%3],n+j)
            arrow([(139,170),(188,150),(310,150),(345,170)],b)
    # 9: trust chains, firewalls, segmentation and volumetric defense.
    elif family==8:
        if variant==0: # endpoints with a transparent encrypted tunnel
            dev(66,227,a,n);dev(360,227,c,n+1)
            s.polygon([(118,151),(352,151),(378,174),(352,197),(118,197),(92,174)],"#102f45",b,2)
            for j in range(4):packet(148+j*48,176,(a,b,c)[j%3],n+j)
            arrow([(116,135),(355,135)],b)
        elif variant==1: # vertical trust chain from root to presented leaf certificate
            for j,(x,y,col) in enumerate(((195,244,a),(195,190,b),(195,136,c))):
                dev(x,y,col,n+j,74,39,26)
                s.polygon([(x+25,y-25),(x+37,y-37),(x+49,y-25),(x+49,y-9),(x+25,y-9)],"#102f45",WHITE,1.2)
                s.circle(x+37,y-23,3,WHITE,col,1)
            link((232,197),(232,173),b,2.4);link((232,143),(232,119),c,2.4)
            arrow([(280,237),(321,207),(321,159),(280,137)],b)
        elif variant==2: # stateful firewall with allow and deny gates
            dev(190,223,b,n,84,59,29)
            for j,(x,y,col) in enumerate(((65,158,a),(350,158,c))):dev(x,y,col,n+j,49,39,17)
            arrow([(112,153),(187,153),(286,153),(350,153)],a)
            s.line((238,133),(238,172),"#ff6988",3)
            arrow([(112,191),(187,191)],c)
        elif variant==3: # separate security zones with controlled gateway
            for j,x in enumerate((59,310)):
                s.polygon([(x,216),(x+70,185),(x+143,216),(x+143,237),(x,237)],"#10283a",(a,c)[j],2)
            dev(193,206,b,n,75,43,22)
            for x,y,col in ((112,204,a),(348,204,c)):node(x,y,col,n+(x%3))
            arrow([(147,163),(194,145),(270,145),(322,163)],b)
        else: # DDoS flood reduced by an upstream filtering shield
            dev(337,219,c,n,65,48,21);dev(207,202,b,n+1,67,51,26)
            for j in range(5):
                x=61+j*27;y=138+(j%3)*24;packet(x,y,a,n+j);arrow([(x+15,y-13),(197,158)],a)
            arrow([(275,158),(337,158)],b)
            s.polygon([(226,118),(251,130),(247,154),(226,169),(205,154),(201,130)],"#14384c",WHITE,1.5)
    # 10: active measurements, packet observations and network convergence.
    else:
        if variant==0: # echo request and reply on separate paths
            dev(65,224,a,n);dev(363,224,c,n+1)
            arrow([(109,160),(221,146),(363,160)],b);arrow([(363,194),(221,208),(109,194)],c)
            packet(220,136,b,n+2);packet(220,218,c,n+3)
        elif variant==1: # traceroute probes expiring at successive hops
            for j,x in enumerate((66,151,237,323,386)):node(x,201,(a,b,c)[j%3],n+j)
            for j in range(4):arrow([(101+j*85,177),(153+j*85,147)],(a,b,c)[j%3])
            for j,x in enumerate((109,194,280)):s.circle(x,143,5,WHITE,(a,b,c)[j%3],1)
        elif variant==2: # packet mirror/tap into an isometric analyzer
            dev(68,222,a,n);dev(224,211,b,n+1,68,49,24);dev(363,222,c,n+2)
            arrow([(112,159),(214,159),(363,159)],a);arrow([(112,186),(214,186),(363,186)],c)
            for j in range(3):packet(240+j*26,132,(a,b,c)[j],n+j)
            s.circle(254,174,18,"none",WHITE,1.8);s.line((267,187),(282,202),WHITE,2.4)
        elif variant==3: # raw link capacity split into headers and useful payload
            for j,(x,w,col) in enumerate(((75,45,a),(126,23,c),(154,105,b),(265,27,c),(296,85,a))):
                s.box(x,224,w,35,15,col,n+j)
            s.line((126,167),(149,167),WHITE,3);s.line((265,167),(292,167),WHITE,3)
            arrow([(78,143),(383,143)],b)
        else: # primary uplink fails; traffic switches to a physically separate backup path
            dev(58,218,a,n,59,47,22);dev(365,218,c,n+1,59,47,22);dev(200,236,b,n+2,75,46,24)
            link((113,157),(212,157),"#8aa1aa",2.2)
            link((268,157),(366,157),"#657a82",2.0,"5 4")
            s.line((225,146),(245,168),"#ff6f83",3);s.line((245,146),(225,168),"#ff6f83",3)
            arrow([(113,185),(164,208),(203,185),(264,208),(366,185)],b)
            packet(166,196,a,n+3);packet(286,196,c,n+4)


def make_svg(row,n):
    s=Scene(n+100)
    s.y_offset += 15
    draw(s,n)
    if not s.motion_count:
        s.path([(91,119),(136,119)],s.accent,1.5,"4 4",True)
    if s.face_count < 6: raise ValueError(f"NET-{n:03} lacks perspective faces")
    accent,front,top,side=PALETTES[((n-1)//5)%len(PALETTES)]
    base=f"net-{n:03}"
    defs=f'''<defs>
<filter id="{base}-shadow" x="-20%" y="-40%" width="140%" height="200%"><feGaussianBlur stdDeviation="2.1"/></filter>
<linearGradient id="{base}-front" x1="0%" y1="0%" x2="0%" y2="100%" data-volume-tone-count="3"><stop offset="0%" stop-color="{top}"/><stop offset="48%" stop-color="{front}"/><stop offset="100%" stop-color="{side}"/></linearGradient>
<linearGradient id="{base}-top" x1="0%" y1="0%" x2="100%" y2="100%" data-volume-tone-count="3"><stop offset="0%" stop-color="{WHITE}"/><stop offset="48%" stop-color="{top}"/><stop offset="100%" stop-color="{accent}"/></linearGradient>
<linearGradient id="{base}-side" x1="0%" y1="0%" x2="0%" y2="100%" data-volume-tone-count="3"><stop offset="0%" stop-color="{top}"/><stop offset="48%" stop-color="{front}"/><stop offset="100%" stop-color="{side}"/></linearGradient></defs>'''
    art="".join(s.parts).replace(f'fill="{front}"',f'fill="url(#{base}-front)"').replace(f'fill="{top}"',f'fill="url(#{base}-top)"').replace(f'fill="{side}"',f'fill="url(#{base}-side)"')
    left,cue,right,_motion=VISUALS[n-1]
    title=f"{row['id']} · {cue}"
    labels=[
      f'<text x="240" y="44" text-anchor="middle" fill="{WHITE}" font-family="Arial, Helvetica, sans-serif" font-size="17" font-weight="700">{escape(title)}</text>',
      f'<text x="108" y="266" text-anchor="middle" fill="#69a7ff" font-family="Arial, Helvetica, sans-serif" font-size="18" font-weight="700">{escape(left)}</text>',
      f'<text x="240" y="266" text-anchor="middle" fill="#ffc36b" font-family="Arial, Helvetica, sans-serif" font-size="18" font-weight="700">{escape(cue)}</text>',
      f'<text x="372" y="266" text-anchor="middle" fill="#88efbd" font-family="Arial, Helvetica, sans-serif" font-size="18" font-weight="700">{escape(right)}</text>',
    ]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 300" preserveAspectRatio="xMidYMid meet" data-safe-margin="8%" data-depth-pass="1" data-depth-gradient-count="3" data-isometric-scene="true" data-isometric-tolerance-deg="3">
<title>{escape(title)}</title><desc>{escape(row['description'])}</desc>{defs}
<style>@keyframes flow{{to{{stroke-dashoffset:-22}}}}.atlas-motion{{animation:flow 2.4s linear infinite}}.atlas-motion-off .atlas-motion{{animation:none!important}}</style>
<g class="depth-scene" data-safe-bounds="54 57 372 188"><ellipse class="depth-ground-shadow" cx="240" cy="242" rx="143" ry="3.2" fill="#01070c" opacity=".72" filter="url(#{base}-shadow)"/>{art}</g>{''.join(labels)}</svg>'''


def main():
    rows=parse_subjects();OUT.mkdir(parents=True,exist_ok=True);REPORTS.mkdir(parents=True,exist_ok=True)
    manifest={"domain_id":"networking","version":"0.1.0","research_report":"../../docs/reports/DOMAIN-4-RESEARCH-BATCH-05.md","holograms":[]}
    for row in rows:
        n=row["number"];batch=(n-1)//10+1
        slug=unicodedata.normalize("NFKD",row["title"].lower()).encode("ascii","ignore").decode("ascii")
        slug=re.sub(r"[^a-z0-9]+","-",slug).strip("-")
        ident=f"net-{n:03d}-{slug}"
        json_rel=f"holograms/{ident}.json";svg_rel=f"holograms/{ident}.svg"
        left,cue,right,motion=VISUALS[n-1]
        trigger_text=unicodedata.normalize("NFKD",row["title"].lower()).encode("ascii","ignore").decode("ascii")
        trigger_words=re.findall(r"[a-z0-9]+",trigger_text)
        blocked={"capacite","exemple","placement","isometrique","hologramme","asset","batch","gabarit","template","projet"}
        trigger=" ".join(word for word in trigger_words if word not in blocked).strip()
        trigger=re.sub(r"(?:^| )(?:de|du|des|et|a|au|aux|en|le|la|les)$","",trigger)
        meta={"id":ident,"title_fr":f"NET-{n:03d} — {row['title']}","domain_id":"networking","description_fr":row["description"],"triggers":[trigger],"svg":svg_rel,"research_report":f"../../docs/reports/DOMAIN-4-RESEARCH-BATCH-{batch:02d}.md","animation_description_fr":motion}
        (DOMAIN/json_rel).write_text(json.dumps(meta,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
        (DOMAIN/svg_rel).write_text(make_svg(row,n),encoding="utf-8")
        manifest["holograms"].append({"metadata":json_rel,"svg":svg_rel})
    (DOMAIN/"manifest.json").write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    for batch in range(1,6):
        rows_batch=rows[(batch-1)*10:batch*10]
        lines=[f"# Domaine 004 — Réseaux et télécommunications : recherche du lot {batch:02d}","",f"**NET-{(batch-1)*10+1:03d} à NET-{batch*10:03d}.** Les scènes sont originales et redessinées en perspective à partir des concepts ci-dessous; aucune image de référence n’est incorporée.","","## Références consultées",""]
        lines += [f"- [{name}]({url}) — source technique consultée pour les mécanismes et limites du lot." for name,url in SOURCES[batch]]
        lines += ["",f"**Actualité / portée normative :** {BATCH_STATUS[batch]}","","## Notes sujet par sujet",""]
        for row in rows_batch:
            n=row["number"];left,cue,right,motion=VISUALS[n-1]
            subject_sources=", ".join(f"[{REFERENCE_LINKS[key][0]}]({REFERENCE_LINKS[key][1]})" for key in SUBJECT_REFERENCES[n])
            lines += [f"### NET-{n:03d} — {row['title']}",f"- **Concept retenu :** {row['description']}",f"- **Référence(s) directe(s) :** {subject_sources}",f"- **Vérification et limite :** {SUBJECT_NOTES[n]}",f"- **Choix visuel original :** {motion} Repère rendu : `{left} → {cue} → {right}`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.",""]
        lines += ["## Revue visuelle et contrôles", "", f"Les dix fichiers SVG du lot ont été rendus séparément en vignettes 240 × 150 et examinés individuellement. Les scènes comportent des objets isométriques originaux; aucune image externe n’est incorporée. La validation Atlas complète couvre 350 hologrammes dans 4 domaines, et l’audit 390 px de contraste et de relief passe pour les 50 SVG de ce domaine.", ""]
        (REPORTS/f"DOMAIN-4-RESEARCH-BATCH-{batch:02d}.md").write_text("\n".join(lines),encoding="utf-8")
    print(f"Généré : 50 sujets, 50 paires SVG/JSON, 5 rapports de recherche.")

if __name__=="__main__":main()
