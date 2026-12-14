# Domaine 002 — matériel électronique, recherche du lot 01

**Lot :** ELEC-001 à ELEC-010. **État : recherché, dessiné, validé automatiquement et revu visuellement; corrections intégrées, lot clos.** Le dossier consigne l’appui technique et les limites pédagogiques qui ont gouverné ces dessins qualitatifs.

## Sources consultées et portée

1. **Tony R. Kuphaldt, _Lessons in Electric Circuits_**, miroité dans le dépôt public [suddenven/all-about-circuits-textbook](https://github.com/suddenven/all-about-circuits-textbook). Les métadonnées des PDF donnent les titres _DC_ (dernière mise à jour 2006), _AC_ (2007) et _Semiconductors_ (2009). Sections utiles : vol. I §§ 2.3–2.5 (puissance et résistances, p. 42–51), § 12.4 (fusibles, p. 419–423), chap. 13 (condensateurs, p. 439–452), chap. 14 (électroaimants et relais, p. 466–467), chap. 15 (inductances, p. 481–499), § 16.2 (transitoire du condensateur, p. 501); vol. II §§ 3.2–3.5 (inductances en AC et limites pratiques, p. 59–74), §§ 4.2–4.4 (condensateurs en AC, p. 83–92) et chap. 9 (inductance mutuelle et transformateurs, p. 218–281); vol. III §§ 2.6–2.10 (jonction PN, diode, BJT, JFET, MOSFET, p. 55–75), chap. 3 §§ 3.3 et 3.11 (ratings de diode et Zener, p. 107–142), chap. 4 §§ 4.2, 4.4 et 4.15 (commutation, mode actif et ratings/boîtiers BJT, p. 178–282), chap. 5–6 (JFET/MOSFET) et chap. 8 §§ 8.3–8.14 (amplificateurs opérationnels et limites pratiques, p. 362–415); vol. IV § 4.4 (rebond des contacts, p. 116–118). Le miroir permet de consulter le texte mais n’est pas l’hébergeur original; les données de composants modernes ne seront pas reprises de ces éditions anciennes.
2. **Tony R. Kuphaldt, _Lessons in Electric Circuits, Volume IV — Digital_**, même dépôt miroir, [4-digital.pdf](https://github.com/suddenven/all-about-circuits-textbook/blob/master/4-digital.pdf). La section 4.4 « Contact bounce » décrit les rebonds mécaniques, leurs effets sur un compteur et des options de conditionnement (p. 116–118). Métadonnées du PDF : quatrième édition, mise à jour en 2007.
3. **CDFER, _Ceramic Capacitor DC Bias Derating Analysis_ (2025)**, [dépôt et README](https://github.com/CDFER/Ceramic-Capacitor-Derating). Le dépôt analyse des courbes CSV exportées de Murata SimSurfing et précise que l’évolution sous biais DC varie selon la capacité, le boîtier et le diélectrique; il illustre pourquoi une capacité nominale seule ne permet pas de conclure à la capacité effective en circuit. C’est un travail secondaire utilisant des données du fabricant, pas une fiche Murata que nous avons directement auditée; on ne reprend donc ni CSV ni valeur chiffrée.
4. **Virtual Labs / IIITH, _Optoelectronics: Photodiodes, LEDs, and Solar Cells_**, dépôt pédagogique public [virtual-labs/exp-optoelectronics-photodiodes-iiith](https://github.com/virtual-labs/exp-optoelectronics-photodiodes-iiith), en particulier [theory.md](https://github.com/virtual-labs/exp-optoelectronics-photodiodes-iiith/blob/main/experiment/theory.md) (« LED Operation ») et [references.md](https://github.com/virtual-labs/exp-optoelectronics-photodiodes-iiith/blob/main/experiment/references.md). Le texte distingue recombinaison radiative/non radiative, génération de photons et extraction optique; sa bibliographie renvoie notamment à Neamen, Singh et Sze/Ng. Cette source sert au mécanisme d’émission, pas au choix d’une LED précise.

**Règle de prudence :** aucun numéro de pièce, seuil « universel » ou puissance nominale ne sera dessiné. Les valeurs dépendent du composant, du courant, de la température, du montage et du fabricant. Si un dessin final utilise une valeur chiffrée, elle devra être vérifiée dans la fiche technique du composant concerné avant le rendu.

## Fiches de recherche — une par sujet

### ELEC-001 — Résistance : valeur, tolérance et dissipation
- **Faits à représenter :** la résistance relie tension et courant dans son domaine spécifié; la puissance dissipée devient de la chaleur (`P = VI = I²R = V²/R`). La résistance physique et son assemblage limitent l’échauffement; sa puissance nominale n’est pas déduite de la seule valeur en ohms.
- **Dessin produit :** résistance axiale avec bandes de valeur, courant traversant et traits de dissipation thermique. La légende distingue courant, tension et dissipation sans attribuer une puissance arbitraire à un boîtier générique.
- **À ne pas simplifier :** ne pas suggérer que tous les résistors suivent un modèle parfaitement constant quelle que soit la température, ni que taille = valeur; préciser que la puissance admissible dépend du modèle et de son environnement.
- **Sources :** vol. I §§ 2.3–2.5 (p. 42–51) et § 5.7 (analyse de défaillance, p. 149); voir aussi § 12.6 sur le coefficient thermique.

### ELEC-002 — Condensateur : charge et champ électrique
- **Faits à représenter :** deux armatures séparées par un diélectrique; `C = Q/V`, énergie idéale `E = ½CV²` et relation transitoire `i = C·dV/dt`. Un condensateur idéal stocke puis restitue de l’énergie; il ne « consomme » pas continuellement une puissance active idéale.
- **Dessin produit :** deux armatures, zone diélectrique, charges de signes opposés, lignes de champ schématiques et flèche d’énergie; aucun électron ne traverse l’isolant.
- **À ne pas simplifier :** ne pas montrer un passage d’électrons à travers le diélectrique; éviter d’appeler toute famille de condensateurs « polarisée ».
- **Sources :** vol. I chap. 13 §§ 13.1–13.4 (p. 439–452) et § 16.2 (p. 501); vol. II § 4.2 (p. 83).

### ELEC-003 — Condensateur céramique multicouche (MLCC)
- **Faits à représenter :** électrodes internes alternées reliées alternativement à deux terminaisons, séparées par de minces couches céramiques. C’est généralement un composant non polarisé, mais sa capacité effective, ses pertes et son comportement fréquentiel dépendent du diélectrique, de la tension appliquée et du boîtier.
- **Dessin visé :** vue éclatée en 6–8 couches simplifiées, alternance des électrodes, deux terminaisons et diagramme de variation qualitative sans échelle universelle.
- **À ne pas simplifier :** ne pas dessiner le MLCC comme un condensateur électrolytique; ne pas faire croire que la capacité nominale est toujours égale à la capacité en circuit. La dépendance exacte au biais DC est propre à la classe diélectrique et à la référence.
- **Dessin produit :** petit corps multicouche en perspective, électrodes alternant leur terminaison aux deux côtés, terminaison métallique et repères de céramique; les couches sont un schéma, pas un compte exact.
- **Sources :** vol. I §§ 13.1–13.3 (p. 439–452) pour le principe capacitif; l’analyse CDFER (2025), fondée sur des CSV de Murata SimSurfing, montre des courbes de capacité effective sous biais selon diélectrique/boîtier/référence. C’est une source secondaire; le dessin ne comporte donc aucune valeur ou courbe chiffrée et ne prétend pas décrire une référence particulière.

### ELEC-004 — Condensateur électrolytique polarisé
- **Faits à représenter :** la couche d’oxyde très mince forme le diélectrique; les électrodes et l’électrolyte définissent une polarité pour les familles électrolytiques classiques. Les limites de tension, courant d’ondulation, température et durée de vie dépendent de la fiche technique.
- **Dessin produit :** boîtier cylindrique générique avec repères de polarité visibles et ligne d’ondulation qualitative; légendes anode, oxyde et cathode expliquent la pile interne sans prétendre que le boîtier est une coupe microscopique.
- **À ne pas simplifier :** ne pas inverser polarité et ne pas généraliser ce caractère polarisé aux céramiques/films; ne pas montrer qu’une tension inverse est une façon normale de réguler.
- **Sources :** vol. I chap. 13 (p. 439–452), vol. II §§ 4.2–4.4 (p. 83–92). Aucun document de fabricant moderne n’a été utilisé pour des ratings; le dessin évite donc chiffres, durée de vie et limites d’ondulation, qui devront être recherchés dans une fiche précise avant toute fiche de référence produit.

### ELEC-005 — Inductance et noyau magnétique
- **Faits à représenter :** courant dans un bobinage crée un champ magnétique; une inductance idéale oppose une variation de courant (`v = L·di/dt`) et stocke `E = ½LI²`. Une inductance réelle ajoute résistance de cuivre, pertes de noyau et limite de saturation.
- **Dessin visé :** bobinage autour d’un noyau, lignes de flux fermées, courant croissant, puis une courbe B–H schématique avec zone de saturation sans chiffres.
- **À ne pas simplifier :** ne pas présenter le noyau comme une source de flux autonome; ne pas confondre inductance nominale avec courant admissible; les détails de saturation dépendent du matériau et de l’entrefer.
- **Sources :** vol. I chap. 15 §§ 15.1–15.5 (p. 481–499); vol. II §§ 3.2–3.5 (p. 59–74).

### ELEC-006 — Potentiomètre et résistance variable
- **Faits à représenter :** une piste résistive et un curseur créent deux résistances dont la somme suit approximativement la piste; en trois connexions, le potentiomètre forme un diviseur, en deux, un rhéostat. La charge connectée modifie le rapport de sortie.
- **Dessin visé :** coupe de piste/carbone, curseur mobile et schéma séparé des branchements diviseur et rhéostat.
- **À ne pas simplifier :** ne pas dessiner le curseur comme une source d’énergie; ne pas supposer une loi linéaire pour toutes les pistes; la dissipation totale et celle du curseur sont limitées.
- **Sources :** vol. I § 2.5 (résistances, p. 46) et chap. 6 § 6.1 (diviseur, p. 171); vol. I chap. 5, circuits série/parallèle (p. 129–170).

### ELEC-007 — Transformateur basse fréquence
- **Faits à représenter :** deux enroulements couplés par un flux magnétique variable; le rapport des nombres de spires donne le rapport de tensions dans le modèle idéal. Un transformateur conventionnel exige une variation de flux et ne transforme pas du continu établi; les pertes, charge et fréquence comptent.
- **Dessin visé :** deux bobinages isolés sur un noyau commun, lignes de flux, primaire/secondaire et étiquettes `N₁`, `N₂`, `V₁`, `V₂` avec relation idéale clairement marquée comme approximation.
- **À ne pas simplifier :** ne pas relier électriquement les enroulements; ne pas assimiler le rapport de tension à une multiplication de puissance; ne pas prétendre qu’un transformateur quelconque est sûr au secteur.
- **Sources :** vol. II chap. 9 §§ 9.1–9.8 (inductance mutuelle, transformateur idéal, isolation, phase, tension et pratiques, p. 218–281). La sécurité d’un transformateur secteur nécessiterait une fiche et les normes exactes.

### ELEC-008 — Fusible et coupure sur surintensité
- **Faits à représenter :** l’élément fusible chauffe par effet Joule; une fusion coupe le circuit. La coupure dépend de l’amplitude et de la durée du courant; le type, la température ambiante et le pouvoir de coupure importent aussi.
- **Dessin visé :** coupe d’un fusible intact et ouvert, trajectoire de courant puis interruption, courbe temps-courant qualitative avec axes indiqués.
- **À ne pas simplifier :** le courant nominal n’est pas un seuil instantané exact; un fusible n’est ni un régulateur de courant ni une protection universelle contre chaque défaut. Ne pas suggérer de le remplacer par un calibre supérieur sans analyse.
- **Sources :** vol. I § 12.4 « Fuses » (p. 419) et chap. 3 sur la sécurité électrique. Les courbes quantitatives dépendront du modèle de fusible et de sa fiche technique.

### ELEC-009 — Relais électromécanique
- **Faits à représenter :** courant de bobine crée un champ qui attire une armature; des contacts normalement ouverts/fermés changent d’état. Une séparation mécanique peut fournir une isolation fonctionnelle, mais la tenue diélectrique et les distances dépendent du relais.
- **Dessin visé :** bobine, noyau, ressort/armature, contact NO et contact NC dans deux états, avec circuit de commande séparé du circuit commuté.
- **À ne pas simplifier :** ne pas montrer la bobine reliée aux contacts; ne pas représenter un relais réel comme silencieux, instantané ou adapté à toute tension/catégorie de charge. Pour une bobine DC, une diode de roue libre peut retarder le relâchement et sera traitée dans un sujet ultérieur de protection inductive.
- **Sources :** vol. I chap. 15 et vol. II chap. 3 (inductance/bobines); pour brochage, isolation et capacité de commutation, il faudra la fiche du relais retenu.

### ELEC-010 — Interrupteur et commutation mécanique
- **Faits à représenter :** un contact ouvre ou ferme une continuité; les états électriques stables ne décrivent pas les transitions. Un contact mécanique peut rebondir à la fermeture/ouverture et présente une limite de tension et de courant.
- **Dessin visé :** coupe contact fixe/mobile, états ouvert/fermé, puis signal de contact avec rebonds et un signal filtré distinct.
- **À ne pas simplifier :** ne pas confondre rebond avec bruit aléatoire uniquement; ne pas donner un temps de rebond ou une capacité de courant universels; les circuits d’antirebond sont électriques ou logiciels, avec le traitement logiciel hors du domaine matériel.
- **Sources :** vol. I §§ 1.3–1.6 (circuit, tension/courant, p. 12–28), § 2.7 (câblage, p. 57) et vol. II § 1.2 (formes d’onde, p. 6).

## Vérification, corrections et limites

- Les sources pédagogiques principales ont été publiées entre 2006 et 2009. Elles appuient les principes, mais pas les ratings actuels de références commerciales. Pour ELEC-003, une analyse (2025) de données SimSurfing renforce le constat que la capacité effective varie selon le modèle; la source est secondaire et aucun point de donnée n’est copié. Pour ELEC-004, aucun fabricant/modèle récent n’a été choisi : le dessin reste qualitatif et n’affiche ni durée de vie ni rating d’ondulation/tension.
- La première composition de génération réutilisait une même plinthe, faisant ressortir des rapprochements artificiels au contrôle de similarité. La plinthe a été retirée; le doublon déclencheur repéré dans ELEC-002 a été supprimé.
- Corrections techniques retenues dans les dessins : terminaisons des électrodes MLCC alternées; polarités +/− montrées sur le condensateur électrolytique classique; inset B–H qualitatif pour l’inductance; élément de fusible dessiné ouvert pour montrer une coupure effective plutôt qu’un seuil instantané.
- **Veille pour les lots ultérieurs :** un MOSFET se commande par `VGS`; `VGS(th)` n’est pas une tension garantissant une faible `RDS(on)`. Le modèle `IC ≈ β·IB` du BJT ne vaut qu’en région active et β varie; un BJT saturé sort du modèle linéaire. Un AOP n’est pas un comparateur idéal; le fonctionnement en boucle dépend des limites de mode commun, de sortie et de vitesse.
- **Sécurité :** aucun montage secteur, haute tension, court-circuit destructif ou manipulation dangereuse n’est demandé. Les futures illustrations de mesure utiliseront des circuits basse tension et énonceront leurs limites.

## Résultat du lot 01

Les dix sujets ont été recherchés avant dessin. Dix paires SVG/JSON ont été produites dans `domains/002-electronique/holograms/`; chaque rendu a été ouvert dans Chromium et revu visuellement. Après corrections, une validation isolée sur manifeste temporaire a contrôlé **110 SVG dans deux domaines** (100 processeur + 10 électronique). Après retrait du manifeste temporaire, le validateur catalogue s’exécute sur les **100 hologrammes publiés du domaine processeur**; le domaine électronique n’est pas encore publié. La suite `python -m unittest discover -s tests -v` passe (**22 tests**). Le lot 01 est clos. **Le lot 02 n’est pas commencé**; aucun sujet ELEC-011 à ELEC-020 n’est déclaré recherché ni dessiné.
