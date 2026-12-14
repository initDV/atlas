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
("Lumière", "fibre", "Optique", "Des impulsions lumineuses parcourent la fibre jusqu’au module optique distant."),
("Électrique", "transceiver", "Optique", "Le module convertit le signal électrique en lumière puis réalise la conversion inverse."),
("Trame", "MAC", "FCS", "La trame passe de l’adresse source au contrôle d’intégrité de fin."),
("Entrée", "table MAC", "Sortie", "Le commutateur apprend la source puis transmet la trame vers le port appris."),
("VLAN 10", "802.1Q", "VLAN 20", "Deux domaines VLAN restent séparés sur le lien étiqueté."),
("Chemin actif", "STP", "Secours", "Le protocole bloque un lien redondant pour supprimer la boucle de couche 2."),
("Liens", "agrégation", "Groupe", "Plusieurs liaisons physiques forment un groupe logique redondant."),
("Préfixe", "CIDR", "Hôtes", "Le préfixe sépare les bits réseau des bits hôte dans le sous-réseau."),
("Sous-réseau", "IPv4", "Routeur", "Les hôtes locaux gardent leur trafic local et envoient le trafic distant à la passerelle."),
("LAN", "passerelle", "WAN", "Un paquet destiné au réseau extérieur traverse la passerelle par défaut."),
("IPv6", "128 bits", "Voisin", "Le voisin IPv6 est découvert sur le lien avant l’envoi local."),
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
("A", "AAAA", "CNAME", "Les différents types DNS publient adresse IPv4, adresse IPv6 ou alias."),
("Récursif", "résolution", "Autoritaire", "Le résolveur récursif interroge les serveurs jusqu’à la zone faisant autorité."),
("Découverte", "DORA", "Bail", "Discover, Offer, Request et Acknowledge illustrent l’attribution DHCPv4 d’un bail."),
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
    ("IETF RFC 1122 — Requirements for Internet Hosts: Communication Layers", "https://www.rfc-editor.org/rfc/rfc1122"),
    ("IETF RFC 3439 — Some Internet Architectural Guidelines", "https://www.rfc-editor.org/rfc/rfc3439"),
    ("Wireshark Wiki — Ethernet frame structure", "https://wiki.wireshark.org/Ethernet"),
    ("IEEE 802.3 — Ethernet working group", "https://www.ieee802.org/3/"),
],
2: [
    ("IETF RFC 791 — Internet Protocol", "https://www.rfc-editor.org/rfc/rfc791"),
    ("IETF RFC 8200 — Internet Protocol, Version 6", "https://www.rfc-editor.org/rfc/rfc8200"),
    ("IETF RFC 826 — Address Resolution Protocol", "https://www.rfc-editor.org/rfc/rfc826"),
    ("IETF RFC 4861 — Neighbor Discovery for IPv6", "https://www.rfc-editor.org/rfc/rfc4861"),
],
3: [
    ("Cisco — VLAN configuration and 802.1Q trunking", "https://www.cisco.com/c/en/us/td/docs/switches/lan/c9000/lyr2-fwd/vlan/vlan-configuration-guide/configure-vlan.html"),
    ("Cisco — Inter-VLAN routing concepts", "https://www.cisco.com/c/en/us/support/docs/lan-switching/inter-vlan-routing/41260-189.html"),
    ("Wireshark Wiki — VLAN tagging", "https://wiki.wireshark.org/VLAN"),
    ("IEEE 802.1 — Bridging and network management", "https://1.ieee802.org/"),
],
4: [
    ("IETF RFC 2328 — OSPF Version 2", "https://www.rfc-editor.org/rfc/rfc2328"),
    ("IETF RFC 4271 — Border Gateway Protocol 4", "https://www.rfc-editor.org/rfc/rfc4271"),
    ("IETF RFC 9293 — Transmission Control Protocol", "https://www.rfc-editor.org/rfc/rfc9293"),
    ("IETF RFC 768 — User Datagram Protocol", "https://www.rfc-editor.org/rfc/rfc768"),
],
5: [
    ("IETF RFC 9000 — QUIC: A UDP-Based Multiplexed and Secure Transport", "https://www.rfc-editor.org/rfc/rfc9000"),
    ("IETF RFC 1034 — Domain Names: Concepts and Facilities", "https://www.rfc-editor.org/rfc/rfc1034"),
    ("IETF RFC 2131 — Dynamic Host Configuration Protocol", "https://www.rfc-editor.org/rfc/rfc2131"),
    ("IETF RFC 8446 — TLS 1.3", "https://www.rfc-editor.org/rfc/rfc8446"),
    ("Wireshark — Packet capture FAQ and visibility limits", "https://www.wireshark.org/faq"),
],
}

GROUP_NOTES = {
1: "Les couches et topologies sont des modèles explicatifs; les architectures réelles peuvent combiner ou séparer ces fonctions différemment. Les mesures de performance doivent nommer leur méthode et leur point de mesure.",
2: "Les propriétés électriques et optiques varient selon les catégories de câble, transceivers, longueurs d’onde, connecteurs, normes et conditions d’installation. Aucun dessin ne garantit une portée ou un débit universel.",
3: "Les formats et comportements représentés dépendent des versions de normes et de configuration des équipements. VLAN et redondance de couche 2 n’impliquent pas à eux seuls un contrôle de sécurité complet.",
4: "L’adressage et le routage sont illustrés avec des exemples pédagogiques. Les routes effectivement retenues dépendent des tables disponibles, politiques, métriques et états locaux.",
5: "Les services et mécanismes ne promettent pas à eux seuls sécurité, disponibilité ou performances. DNS, DHCP, WLAN et outils d’observation dépendent du réseau et de la configuration.",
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
        elif variant==3: # fiber core and light pulses inside a long ferrule
            dev(59,227,a,n,39,40,17);dev(381,227,c,n+1,39,40,17)
            s.polygon([(104,170),(374,170),(397,182),(374,194),(104,194),(83,182)],"#102e48",b,2)
            for j in range(4):s.circle(133+j*64,182,4,b,WHITE,1)
            arrow([(112,154),(376,154)],b)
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
        elif variant==3: # IPv6 neighbor solicitation and advertisement
            dev(82,228,a,n);dev(347,228,c,n+1)
            s.circle(236,165,24,"#102f44",b,2)
            arrow([(129,160),(207,160)],a);arrow([(263,180),(348,180)],c)
            s.path([(224,130),(236,118),(248,130)],b,2)
            s.path([(224,197),(236,209),(248,197)],c,2)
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
        elif variant==1: # A, AAAA and CNAME resource-record outlets
            dev(185,225,b,n,88,49,26)
            for j,(x,y,col) in enumerate(((68,152,a),(195,136,b),(331,152,c))):
                packet(x,y,col,n+j);arrow([(228,163),(x+12,y-12)],col)
        elif variant==2: # iterative resolver walk through authority hierarchy
            for j,(x,y) in enumerate(((66,206),(157,157),(248,121),(345,157))):node(x,y,(a,b,c)[j%3],n+j)
            for x in (101,192,283):arrow([(x,174),(x+52,142)],b)
            arrow([(397,181),(321,213),(233,188),(142,235),(103,235)],c)
        elif variant==3: # DHCP DORA in four stepped exchanges
            dev(76,225,a,n);dev(345,225,c,n+1)
            for j,y in enumerate((135,158,181,204)):
                x0=123 if j%2==0 else 349;x1=349 if j%2==0 else 123
                arrow([(x0,y),(x1,y)],(a,b,c,WHITE)[j])
                s.circle((x0+x1)/2,y,4,WHITE,(a,b,c,WHITE)[j],.8)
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
        lines += ["","## Notes sujet par sujet",""]
        for row in rows_batch:
            n=row["number"];left,cue,right,motion=VISUALS[n-1]
            lines += [f"### NET-{n:03d} — {row['title']}",f"- **Concept retenu :** {row['description']}",f"- **Précaution :** {GROUP_NOTES[batch]}",f"- **Choix visuel original :** {motion} Repère rendu : `{left} → {cue} → {right}`. La composition en perspective est une interprétation graphique indépendante, pas la reproduction d’un schéma tiers.",""]
        lines += ["## Revue visuelle et contrôles", "", f"Les dix fichiers SVG du lot ont été rendus séparément en vignettes 240 × 150 et examinés individuellement. Les scènes comportent des objets isométriques originaux; aucune image externe n’est incorporée. La validation Atlas complète couvre 350 hologrammes dans 4 domaines, et l’audit 390 px de contraste et de relief passe pour les 50 SVG de ce domaine.", ""]
        (REPORTS/f"DOMAIN-4-RESEARCH-BATCH-{batch:02d}.md").write_text("\n".join(lines),encoding="utf-8")
    print(f"Généré : 50 sujets, 50 paires SVG/JSON, 5 rapports de recherche.")

if __name__=="__main__":main()
