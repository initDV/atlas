# Domaine 002 — recherche documentée du lot 09

**ELEC-081 à ELEC-090 — mesure, validation et sécurité.** Recherche avant dessin. Ces notes sont pédagogiques; elles ne remplacent pas formation, procédures de laboratoire, classification de mesure, normes de sécurité, manuel de l’instrument, ni évaluation des risques.

## Sources étudiées

- Kuphaldt, _Lessons in Electric Circuits_, vol. I _Direct Current_ : lois de circuit et instrumentation; vol. IV _Digital_ §13.10 pp.427–431 (résolution, cadence, aliasing). Miroirs : [vol. I](https://github.com/suddenven/all-about-circuits-textbook/blob/master/1-direct-current.pdf), [vol. IV](https://github.com/suddenven/all-about-circuits-textbook/blob/master/4-digital.pdf).
- Dépôt communautaire [florentbr/OWON-VDS1022](https://github.com/florentbr/OWON-VDS1022): exemples logiciels x1/x10 et avertissements de masse communs à ce modèle; dépôt non officiel, les limites ne valent que pour la référence concernée.
- Exemple de notes de laboratoire [nup002 lab setup](https://gist.github.com/nup002/912383615b12dc1ec44ae9004c40b11f1): pratique de protection ESD et organisation générale; pas une norme ni protocole de sécurité.
- Les procédures applicables dépendent du multimètre/oscilloscope/alimentation exacts et des normes de sécurité électrique pertinentes. Aucune valeur de fusible, catégorie CAT, tension maximale, distance d’isolement ou ESD n’est dérivée d’un dépôt communautaire.

## Fiches sujet par sujet

### ELEC-081 — Multimètre en mesure de tension
- Le voltmètre se place en parallèle; impédance d’entrée et gamme affectent le circuit et l’interprétation. Mesure AC/DC et accessoires dépendent de l’appareil.
- Dessin : deux pointes aux bornes du dipôle, multimètre en parallèle, représentation des bornes COM/V sans brochage d’un appareil réel.
- Limite : ne jamais suggérer une catégorie/tension admissible générique; suivre les bornes, fusibles, CAT et mode indiqués par le manuel de l’appareil.
- Source : vol. I, lois de circuits et principes de mesure.

### ELEC-082 — Multimètre en mesure de courant
- L’ampèremètre s’insère en série; shunt et fusible internes déterminent résistance et limites. Le mettre en parallèle sur une source peut provoquer un court-circuit dangereux.
- Dessin : circuit ouvert puis instrument inséré en série; icône d’avertissement près d’un branchement parallèle barré.
- Limite : pas de branchement réel ni valeur de fusible/courant; instruire de vérifier la borne d’entrée et la notice avant toute mesure.
- Source : principes d’instrumentation vol. I; règles spécifiques instrument à rechercher dans son manuel.

### ELEC-083 — Mesure résistance et test diode hors tension
- L’ohmmètre applique son stimulus interne; tension externe fausse la mesure et peut endommager instrument/circuit. Un condensateur peut rester chargé même après coupure.
- Dessin : carte isolée, condensateur déchargé/mesuré, multimètre en test de résistance ou diode sur composant isolé.
- Limite : l’animation ne doit pas enseigner une intervention sur appareil branché; décharge et absence d’énergie doivent être vérifiées par méthode adaptée.
- Source : principes d’ohmmètre du vol. I et pratiques de mesure; limites au présent rapport.

### ELEC-084 — Oscilloscope et sonde ×1/×10
- Sonde passive atténue le signal selon le ratio et charge le circuit par sa résistance/capacité; x1/x10 changent charge et bande passante. Compensation et menu doivent correspondre à la sonde réelle.
- Dessin : sonde avec sélecteur x1/x10 et capacité d’entrée illustrative, signal chargé et signal mieux isolé de façon qualitative.
- Limite : ratios, bande, tensions et terre de sonde sont propres au modèle exact; les valeurs OWON ne se généralisent pas.
- Source : exemple logiciel non officiel OWON, uniquement pour illustrer sélecteur x1/x10; manuel fabricant prioritaire.

### ELEC-085 — Sonde différentielle et mesure isolée
- Sonde différentielle mesure la différence entre deux nœuds dans ses limites propres; elle n’équivaut pas automatiquement à un isolement de sécurité. Masse d’un oscilloscope de banc peut être reliée à la terre et créer court-circuit si mise au mauvais potentiel.
- Dessin : deux entrées +/− d’une sonde aux deux nœuds, isolateur/mesure distinct de la terre du scope, avertissement sur boucle/terre.
- Limite : pas de mesure secteur ni de conseils de levage de terre. Tension différentielle/commune, CAT et isolation à confirmer dans le manuel/risque du système.
- Sources : avertissements spécifiques du dépôt OWON; pas de limite instrument généralisée.

### ELEC-086 — Analyseur logique
- Échantillonne des voies numériques en comparant chaque entrée à un seuil; fréquence d’échantillonnage, profondeur mémoire et seuil déterminent ce qui peut être observé. Décodage de protocole intervient après acquisition.
- Dessin : plusieurs voies analogiques passant un seuil, échantillons horodatés puis bus numérique décodé.
- Limite : seuils d’entrée et protection dépendent de l’analyseur; aucun niveau logique standard implicite.
- Sources : vol. IV §§3.10, 13.10 pour niveaux/échantillonnage; fiche de l’analyseur à sélectionner.

### ELEC-087 — Alimentation de laboratoire à limitation de courant
- Alimentation peut travailler en tension constante ou limitation/régulation de courant selon charge et réglages; lecture des modes évite de prendre un courant limité pour une panne du circuit.
- Dessin : bloc source, réglages tension/courant, voyant CC/CV conceptuel, charge avec courant contrôlé.
- Limite : noms, limites, isolation de sortie et séquence de réglage varient suivant le modèle; usage selon manuel et procédure locale.
- Source : principes V-I du vol. I; fonctionnement exact = notice de l’alimentation.

### ELEC-088 — Décharge de condensateur avant intervention
- Un condensateur stocke de l’énergie; après coupure, tension peut persister. Procédure qualifiée utilise une méthode de décharge adaptée puis vérifie l’absence de tension avec instrument prévu.
- Dessin : condensateur isolé, résistance de décharge en représentation conceptuelle, mesure de contrôle avant accès.
- Limite : ne pas proposer valeur de résistance, outil improvisé ou geste sur condensateur inconnu/haute tension. Appliquer procédure professionnelle correspondant à l’équipement.
- Source : vol. I, énergie capacitive; sécurité spécifique doit venir des procédures locales et du fabricant.

### ELEC-089 — Protection ESD
- Charge électrostatique peut endommager certains composants; zone, bracelet/tapis reliés à un point commun et emballage dissipatif réduisent le risque sous procédure appropriée. Mise à la terre doit être contrôlée.
- Dessin : opérateur/bracelet, tapis, carte sensible et emballage ESD connectés au point ESD de la zone.
- Limite : bracelet ne protège pas l’utilisateur contre choc électrique; ESD et protection électrique sont deux risques distincts.
- Source : note de laboratoire communautaire, principes seulement; application de standard ESD et mesure locale requise.

### ELEC-090 — Isolation galvanique et distances d’isolement
- Isolation fonctionnelle, de base ou renforcée répondent à objectifs différents. Distances dans l’air/surface, matériaux, pollution, altitude, surtension et norme produit déterminent la conformité, pas le seul symbole d’isolateur.
- Dessin : deux domaines électriques séparés par barrière et chemin optique/magnétique; cheminements d’air et de surface illustrés sans dimension.
- Limite : aucune distance chiffrée ni allégation « safe/isolation certifiée ». Conception selon norme de produit, tension, environnement et rapport d’évaluation.
- Sources : principes d’isolation des chapitres circuits; les exigences normatives ne sont pas retranscrites faute de contexte d’application.

## Règles de sécurité éditoriales

Les dessins sont conceptuels et ne montrent ni mesures dangereuses, ni branchements secteur, ni modification d’équipement de protection. Toute limite électrique, catégorie de mesure ou distance d’isolement dépend d’un appareil/projet précis et de son standard applicable; instructions et datasheets priment.
