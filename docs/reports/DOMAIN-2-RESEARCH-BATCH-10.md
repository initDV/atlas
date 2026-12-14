# Domaine 002 — recherche documentée du lot 10

**ELEC-091 à ELEC-100 — interfaces, protection et actionneurs.** La recherche accompagne les sujets existants de `domains/002-electronique/sujets.md`. Les dépôts cités fournissent des illustrations de circuits ou de cartes particulières, pas des prescriptions universelles.

## Sources consultées et portée

- [pulp-platform/gpio](https://github.com/pulp-platform/gpio) : périphérique GPIO RTL paramétrable; documente modes push-pull et open-drain. Exemple d’implémentation numérique, non guide de sélection des niveaux électriques d’un composant réel.
- [hydra1664/Bidirectional-Logic-Level-Translator-Circuit](https://github.com/hydra1664/Bidirectional-Logic-Level-Translator-Circuit) : simulation LTspice d’un traducteur MOSFET bidirectionnel avec résistances de tirage; les valeurs et performances sont propres à son montage.
- [sharkmet/esp32-s3-dev-board](https://github.com/sharkmet/esp32-s3-dev-board) : carte particulière avec protection TVS près des connecteurs USB et paire différentielle sur plan de référence; ce n’est pas une certification ESD/EMC.
- [adafruit/Adafruit-TB6612-Motor-Driver-Breakout-PCB](https://github.com/adafruit/Adafruit-TB6612-Motor-Driver-Breakout-PCB) : exemple matériel de ponts en H, entrées de commande et PWM; ratings propres au TB6612 et à sa carte.
- [Harry-IV/SuperHAT](https://github.com/Harry-IV/superhat_test) : carte Raspberry Pi avec pilotes spécifiques DRV8871/DRV8825; ne généralise ni les limites de courant, ni la séquence à d’autres pilotes.
- [WeymenKoo/Motor-Controller](https://github.com/WeymenKoo/Motor-Controller) : notes de caractérisation d’un contrôleur et d’un snubber RC; insiste sur la mesure réelle des surtensions avant tout dimensionnement.
- [kicad-happy/emc-precompliance.md](https://github.com/aklofas/kicad-happy/blob/main/emc-precompliance.md) : analyse communautaire de topologie PCB et de chemins de retour; outil de pré-conformité, pas une mesure ni une norme.
- [sarwadnyawasu/Data-Driven-Fault-Detection-in-DC-Motor-Circuits](https://github.com/sarwadnyawasu/Data-Driven-Fault-Detection-in-DC-Motor-Circuits) : simulation de défauts et banc de diagnostic d’un moteur DC; protocole et classes de défaut de ce projet seulement.

## Fiches de recherche

### ELEC-091 — Résistance de tirage pull-up/pull-down
Une résistance de tirage établit un état par défaut lorsqu’aucun étage ne force le nœud. Un pull-up relie faiblement au rail haut choisi; un pull-down au niveau bas de référence. Le courant, le temps de montée, les fuites et les seuils logiques dépendent du circuit et de la fréquence. Illustration des deux cas sans valeur chiffrée.

### ELEC-092 — Sortie open-drain et push-pull
L’étage open-drain force un état et relâche l’autre; un pull-up externe ou intégré fournit le niveau relâché. Le push-pull commande activement les deux niveaux. Il ne faut pas relier directement plusieurs sorties push-pull sans conception prévue à cet effet. Pulp-platform/gpio illustre les modes RTL; ce n’est pas une consigne de câblage pour tout GPIO.

### ELEC-093 — Adaptation de niveau logique
Les domaines logiques doivent être comparés par VOH/VOL, VIH/VIL, tolérance, direction et état hors tension. Un translateur MOSFET à tirages croisés est adapté à certains bus bidirectionnels open-drain, pas à chaque signal push-pull ni à toute fréquence. Le dépôt LTspice consulté montre un cas 3,3/5 V spécifique; ces nombres ne sont pas repris comme compatibilité universelle.

### ELEC-094 — Protection ESD/TVS à l’entrée d’une carte
Le dessin suit le chemin connecteur → protection shunt proche de l’entrée → circuit protégé et retour bref. La capacité parasite, la tension de service, le niveau de serrage, la topologie de référence et l’énergie attendue comptent; une TVS mal choisie peut dégrader un signal rapide. La carte ESP32 citée est un exemple visuel seulement, sans garantie de conformité.

### ELEC-095 — Pont en H pour moteur DC
Quatre interrupteurs forment deux demi-ponts et inversent la polarité aux bornes d’un moteur. Les commandes doivent éviter l’état de conduction simultanée d’un même bras; temps morts, recirculation, limites de courant et protection thermique relèvent du pilote choisi. Pas de séquence de broches ou de rating universel.

### ELEC-096 — Driver de moteur pas à pas
Le pilote commute les phases A/B, contrôle le sens et peut réguler le courant par hachage; le rotor se déplace selon l’excitation et la charge. Modes pas entier/micro-pas, limites de courant et dissipation sont propres au driver et moteur. Le projet SuperHAT illustre DRV8825 seulement.

### ELEC-097 — Commande PWM d’une charge
Le rapport cyclique modifie la durée relative de commutation; la charge et son inductance/filtrage déterminent courant, tension moyenne et ondulation. PWM ne signifie pas que la tension instantanée devient égale à une valeur analogique intermédiaire. Fréquence, driver, charge et EMI sont spécifiques au montage; pas de consigne universelle de fréquence.

### ELEC-098 — Snubber RC et surtension de commutation
Un réseau série R-C placé au bon endroit peut amortir une résonance ou une surtension. La topologie, les mesures à l’oscilloscope, les pertes, tensions et puissances impulsionnelles guident son calcul; une valeur copiée d’un autre montage n’est pas sûre. Le contrôleur moteur cité recommande de mesurer les formes d’onde réelles avant de remplir les empreintes optionnelles.

### ELEC-099 — Compatibilité électromagnétique d’une carte
Illustrer sources de bruit, boucle de commutation, plan/retour, connecteur et filtre comme système; émission, immunité, couplage capacitif/inductif et câbles sont distincts. L’analyseur communautaire peut signaler des risques géométriques mais ne garantit jamais la conformité; seule la norme produit et les essais applicables déterminent celle-ci.

### ELEC-100 — Diagnostic d’une carte hors service
Organiser conceptuellement la recherche : examen hors tension, vérification des rails/connexions selon procédure, localisation du bloc défaillant, puis comparaison avec schéma et mesures adaptées. La tension résiduelle, l’énergie stockée et l’isolement doivent être considérés avant toute intervention. Le banc moteur cité est un exemple borné et ne remplace pas le diagnostic de sécurité d’un appareil réel.

## Limites transversales

Aucune valeur de résistance, tension, courant, fréquence PWM, cote d’isolement, CAT, consigne de manipulation secteur ou valeur de snubber n’est promue comme universelle. Les dessins doivent rester pédagogiques et non opératoires; schémas exacts, datasheets, manuels d’instrumentation, normes de produit et procédures locales priment.
