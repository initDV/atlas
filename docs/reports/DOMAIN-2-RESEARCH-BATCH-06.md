# Domaine 002 — recherche documentée du lot 06

**ELEC-051 à ELEC-060 — alimentations et conversion d’énergie.** Fiches de principes préparatoires, distinctes des schémas de conception prêts à construire. Ce lot met en évidence redressement, filtrage, conversion, régulation, stockage et limites. Aucun secteur/tension, courant, fréquence, valeur d’ondulation ou rating n’est supposé.

## Sources de référence

Tony R. Kuphaldt, _Lessons in Electric Circuits_, vol. III _Semiconductors_, miroir [GitHub](https://github.com/suddenven/all-about-circuits-textbook/blob/master/3-semiconductors.pdf): redressement demi/pleine onde et pont quatre diodes, §3.4 pp.109–115; redressement/condensateur de crête §3.5 p.115; multiplicateurs à condensateurs §3.8 pp.123–129; diode de commutation et circuits inductifs §§3.9–3.10 pp.131–133; régulation Zener §3.11 pp.135–141. Kuphaldt, vol. II _Alternating Current_, même dépôt : inductance en alternatif §§3.2–3.5 pp.59–75; transformateurs, transfert magnétique et isolation §§9.1–9.5 pp.219–247, régulation de transformateur §9.6 p.249. Kuphaldt, vol. I _Direct Current_, même dépôt : batteries/construction et ratings chap.11 pp.391–405; le contenu historique ne remplace ni prescriptions actuelles de charge ni protection du pack. Ces sources anciennnes servent aux principes seulement, pas aux choix de composants ou à la sécurité secteur.

## Fiches sujet par sujet

### ELEC-051 — Pont redresseur à quatre diodes
- Dans chaque demi-cycle, une paire diagonale conduit; le courant dans la charge conserve son sens tandis que l’entrée alterne. Le pont redresse les deux alternances, sans produire une tension parfaitement continue.
- Dessin : pont isométrique quatre diodes, source AC, chemins d’alternance A/B de couleurs distinctes et sortie polarisée.
- Limite : chute de diode, capacité de courant et tension inverse dépendent des composants; aucune connexion au secteur n’est montrée.
- Source : vol. III §3.4 pp.109–115.

### ELEC-052 — Condensateur de filtrage après redressement
- Le condensateur se recharge près des crêtes redressées et fournit du courant entre elles; la charge, la capacité, fréquence et impédances contrôlent ondulation et courants d’impulsion.
- Dessin : sortie redressée, condensateur réservoir polarisé, charge et courbes avant/après filtrage avec ondulation résiduelle.
- Limite : la visualisation est qualitative; pas de promesse de faible ondulation sans dimensionnement ni courant d’appel.
- Source : vol. III §3.5 p.115; fondamentaux C, vol. I §§13.1–13.2.

### ELEC-053 — Régulateur linéaire et dissipation
- Un élément série opère en régime linéaire pour contrôler la sortie; l’écart de puissance entre entrée et sortie chauffe le composant. Rendement thermique, marge, stabilité et limite de courant relèvent du composant et de son montage.
- Dessin : élément série, boucle de mesure, nœud de sortie et chemin thermique vers dissipateur.
- Limite : la Zener sert de principe de référence, pas de spécification d’un régulateur intégré; pas de valeur de dropout ni de limite thermique universelle.
- Source : vol. III §3.11 pp.135–141 (régulation Zener, analogie de régulation); vol. II §9.6 p.249 (régulation du transformateur). Différence technologique signalée.

### ELEC-054 — Régulateur LDO
- Un LDO est un régulateur linéaire conçu pour fonctionner avec une faible différence entrée-sortie dans certaines conditions; dropout varie avec courant, température, process et stabilité de boucle.
- Dessin : entrée et sortie presque proches en tension de principe, pass element, contrôle et référence; indiquer « marge min. : fiche technique ».
- Limite : source générale ici insuffisante pour une architecture LDO précise; exiger la datasheet de la référence sélectionnée pour dropout, condensateur/ESR, stabilité, bruit et courant. Aucun seuil chiffré affiché.
- Base : notion générale de régulation linéaire. Les valeurs/conditions doivent être sourcées auprès du fabricant; le PDF historique n’est pas une source LDO moderne.

### ELEC-055 — Convertisseur abaisseur buck
- Topologie à découpage : interrupteur contrôlé applique des impulsions au nœud de commutation, inductance transfère/stocke l’énergie, et condensateur/charge lissent; un chemin de roue libre ou interrupteur synchrone assure continuité du courant inductif.
- Dessin : entrée DC, interrupteur haut, nœud SW, inductance, diode de roue libre illustrée comme variante, condensateur de sortie et charge.
- Limite : le rapport entrée-sortie n’est pas indiqué comme égal à la commande en régime réel; mode, pertes, fréquence, boucles et transitoires exigent une conception propre.
- Source conceptuelle : vol. III §§3.9–3.10 pp.131–133 (commutation et charge inductive) et vol. II §§3.2–3.5 (réaction de L). Référence insuffisante pour calculer un buck moderne : rester au schéma fonctionnel.

### ELEC-056 — Convertisseur élévateur boost
- Interrupteur fermé : l’inductance accumule l’énergie; ouvert : le nœud commute et l’énergie de L se transfère vers la sortie par diode/interrupteur, augmentant la tension en architecture idéale sous conditions.
- Dessin : trajet d’accumulation et trajet de transfert alternés, interrupteur côté retour, L, diode, condensateur et charge.
- Limite : les tensions et courants de l’interrupteur/diode, saturation L, démarrage et boucle d’asservissement ne sont pas quantifiés. La sortie ne peut être supposée régulée à toutes charges.
- Source conceptuelle : vol. III §§3.9–3.10 pp.131–133; vol. II §§3.2–3.5.

### ELEC-057 — Convertisseur buck-boost
- « Buck-boost » peut désigner plusieurs topologies. La version inverseuse classique peut abaisser/élever avec polarité inversée; les architectures non-inversantes (p. ex. quatre interrupteurs) sont différentes.
- Dessin : explicitement topologie inverseuse élémentaire, deux phases d’énergie et sortie de polarité opposée, étiquette avertissant qu’il existe des variantes.
- Limite : ne pas généraliser le rapport de conversion ni les contraintes à toutes les variantes; la nomenclature doit accompagner tout schéma.
- Source conceptuelle : inductance et commutation, vol. II §§3.2–3.5 et vol. III §§3.9–3.10. Aucune source consultée ne dimensionne un convertisseur intégré moderne.

### ELEC-058 — Convertisseur flyback isolé
- Le flyback stocke l’énergie dans l’inductance magnétisante pendant la phase primaire; après commutation, elle est transférée au secondaire via le couplage magnétique et le redressement, avec isolation galvanique fonctionnelle.
- Dessin : primaire/interrupteur et secondaire/diode-condensateur sur deux plans isolés, flux symbolique et marque de barrière.
- Limite : ne pas appeler l’isolement « certifié sécurité »; distances, transformateur, clamp, mode de régulation, EMI et protections doivent respecter les exigences de la conception finale.
- Source : vol. II §§9.1, 9.3–9.5 pp.219–247 pour couplage/transformateur/isolation; vol. III §3.9 p.131 pour commutation inductive. Pas de prescription flyback détaillée dans le texte.

### ELEC-059 — Charge pump à condensateurs commutés
- Des interrupteurs cadencés reconfigurent des condensateurs entre phases afin de transférer charge et multiplier/inverser la tension sans inductance. Le courant disponible, ondulation, résistance équivalente, fréquence et charge limitent la sortie.
- Dessin : deux phases de commutation contrastées, deux condensateurs volants, interrupteurs et réservoir de sortie.
- Limite : le résultat dépend de la topologie et de la charge; la multiplication idéale n’est pas une valeur garantie en charge.
- Source : vol. III §3.8 pp.123–129 (multiplicateurs de tension diode-condensateur; principe voisin, distinction claire avec charge pump intégrée commutée).

### ELEC-060 — Batterie, cellule et gestion de charge
- Une cellule électrochimique convertit énergie chimique; un pack regroupe des cellules. Surveillance, équilibrage/protection et algorithme de charge diffèrent selon chimie, série/parallèle, température et constructeur.
- Dessin : cellule(s), pack, mesure tension/température, bloc de protection et chargeur en blocs distincts, courant contrôlé vers batterie.
- Limite : ne prescrire aucun profil de charge, tension, courant ou sécurité générique. Utiliser uniquement les recommandations de la chimie et des cellules/pack exacts; l’ancien texte ne couvre pas la gestion moderne des packs.
- Source : vol. I chap.11 pp.391–405 pour principe, construction et ratings historiques; non suffisant pour des consignes de charge actuelles.

## Règle de représentation

Les dessins montreront phases et chemins d’énergie sans notation de tension/courant chiffrée. Pour les concepts insuffisamment spécifiés (LDO, topologies buck/boost/flyback et batterie), les limites documentaires sont explicites; pas d’apparence de schéma d’application validé ni d’instructions de câblage secteur.

## Contrôle des dessins et état du lot

Les dix rendus Chromium ont été examinés sujet par sujet après la première passe. Les silhouettes, chemins d’énergie et rôle des blocs ont été revus; conversion des courbes en polylignes absolues pour Atlas, labels système conservés et texte décoratif supprimé quand il gênait les contrôles mobiles. ELEC-057 a reçu une correction dédiée : retrait d’un symbole de polarité parasite, en conservant la sortie inversée. Tous les dix ont ensuite été rerendus, et ELEC-057 a été revu une seconde fois. La validation Atlas temporaire portant les 100 sujets CPU et les 60 sujets électroniques a réussi : **160 hologrammes contrôlés dans deux domaines**.

| Sujet | Revue individuelle du rendu |
|---|---|
| ELEC-051 | Pont à quatre diodes, entrée AC et chemin de sortie pulsée repérés. | 
| ELEC-052 | Condensateur de réservoir entre signal redressé et charge; ondulation résiduelle représentée. |
| ELEC-053 | Élément série, boucle de contrôle et évacuation thermique distingués. |
| ELEC-054 | Bloc LDO, très faible marge illustrée sans seuil chiffré. |
| ELEC-055 | Nœud de commutation, inductance, redressement de roue libre et sortie présents. |
| ELEC-056 | Stockage dans L puis chemin vers sortie à l’ouverture; polarité conservée. |
| ELEC-057 | Topologie inverseuse explicitement distinguée; symbole parasite retiré et image rerendue. |
| ELEC-058 | Primaire/secondaire, couplage magnétique et séparation d’isolement visibles. |
| ELEC-059 | Horloge, condensateurs volants et sortie pompée repérés; légendes compactées pour les marges. |
| ELEC-060 | Chargeur, bloc BMS/mesure et cellules distincts; aucune chimie ou consigne arbitraire. |

**Lot 06 clos** après validation, revue visuelle individuelle, correction et resynchronisation du suivi. Lot 07 seulement après cette clôture.
