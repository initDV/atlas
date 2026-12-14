# Domaine 002 — recherche documentée du lot 08

**ELEC-071 à ELEC-080 — cartes électroniques, routage et fabrication.** Recherche par sujet préalable aux dessins. Le lot décrit des structures et des chemins; il ne propose pas un design-for-manufacture certifié. Géométrie de cuivre et limites de fabrication doivent suivre empilement et capacités du fabricant sélectionné.

## Sources examinées

- _Tips and tricks for hardware board design_, dépôt [hemalchevli/Tips-and-tricks](https://github.com/hemalchevli/Tips-and-tricks): stack-up, plan de référence, retour de courant, vias, découplage et paires différentielles. Conseils communautaires; aucun exemple de largeur/impédance ne sera réutilisé comme prescription.
- _USB 2.0 PCB routing guide_, dépôt [scientist444/usb-2-0-pcb-routing-guide](https://github.com/scientist444/usb-2-0-pcb-routing-guide): exemple de paire différentielle sur stackup donné et importance d’une référence continue. Les valeurs USB et dimensions liées au stackup sont spécifiques à l’exemple, non transposées à d’autres interfaces.
- [jnoss/pcb-checklist](https://github.com/jnoss/pcb-checklist): vérifications d’empreintes, découplage près des broches, datasheets et relecture de règles de fabrication; checklist communautaire non normative.
- [afpineda/PCBDesignTips](https://github.com/afpineda/PCBDesignTips): indications de retour, référence de signaux et routage; contient des raccourcis contradictoires, non utilisés comme règles absolues.

## Fiches individuelles

### ELEC-071 — Carte électronique multicouche
- Empilement alterne couches cuivre et diélectriques; couches externes/intérieures, masque de soudure et sérigraphie ont des fonctions différentes. Symétrie et épaisseur totale dépendent du fabricant.
- Dessin : coupe isométrique multicouche en éclaté, substrat/couches cuivre/masque distincts et piste reliant couches via un via.
- Limite : aucune stackup ni épaisseur universelle; matière, cuivre, finition et tolérances à confirmer avec le fabricant.
- Source : dépôt `Tips-and-tricks`, lecture du stackup en contexte de conception.

### ELEC-072 — Piste cuivre, largeur et échauffement
- Résistance de piste dépend longueur, largeur, épaisseur de cuivre, température et géométrie. Courant admissible dépend de l’élévation thermique permise et des conditions thermiques; une simple largeur visuelle ne garantit pas un courant sûr.
- Dessin : piste cuivre en relief, sections étroite/large sans valeur, source de chaleur/courant et zone d’évacuation dans le plan.
- Limite : ne pas donner d’ampacité arbitraire ni de règle universelle; calcul selon norme/outils approuvés et fab choisi.
- Source : checklist PCB de conception; valeurs à prendre de standard et fabricant dans la vraie conception.

### ELEC-073 — Via traversant, borgne et enterré
- Via traversant joint les faces; via borgne relie une face à une couche interne; via enterré relie des couches internes. Procédés, coûts et rapports d’aspect sont spécifiques à la fab.
- Dessin : coupe en perspective d’un empilement montrant trois chemins verticaux de profondeur distincte et métallisation du fût.
- Limite : ne pas représenter une capacité de fabrication garantie sans stackup et règle de perçage.
- Source : `Tips-and-tricks`; ses avertissements de stub sont illustratifs, pas un guide universel de vitesses.

### ELEC-074 — Plan de masse et retour du courant
- Le courant de retour suit l’impédance du chemin disponible, généralement proche du trajet de signal à haute fréquence; interruption d’un plan de référence peut agrandir la boucle et modifier le comportement. Masse n’est pas un puits magique.
- Dessin : piste supérieure, plan de référence sous-jacent et chemin aller/retour; une fente détourne localement le retour pour visualiser l’effet.
- Limite : ne pas présenter le retour comme toujours sur un plan GND; la référence peut être un plan d’alimentation et les fréquences/terminaisons comptent.
- Source : `Tips-and-tricks`, explications retour et stitching capacitors; conserver la nuance des plans.

### ELEC-075 — Condensateur de découplage près du circuit
- Condensateur local fournit un chemin de courant transitoire proche des broches d’alimentation. Boucle condensateur-broches-retour, ESL/ESR et placement influencent l’efficacité à haute fréquence.
- Dessin : circuit, condensateur collé aux pins, boucle de courant compacte, comparaison visuelle avec une boucle longue sans prétendre chiffrer l’impédance.
- Limite : valeur et technologie du condensateur dépendent du circuit, de la fréquence et des recommandations fabricant.
- Source : `jnoss/pcb-checklist` et `Tips-and-tricks`; checklist insiste sur placement proche et vérification datasheet.

### ELEC-076 — Paire différentielle sur PCB
- Deux signaux sont interprétés en différentiel, mais chaque conducteur garde un champ/retour lié à son environnement. Géométrie, espacement, diélectrique, cuivre et plan adjacent définissent impédance et couplage; continuité de référence importante.
- Dessin : paire D+/D− couplée au-dessus d’un plan de référence continu, transition via paire symétrique montrée en option.
- Limite : aucune cible d’impédance, longueur appariée ou tolérance hors protocole/stackup précis. Exemple USB trouvé = exemple, pas règle générale.
- Source : routing guide USB et `Tips-and-tricks`.

### ELEC-077 — Boîtier traversant et montage en surface
- Through-hole passe les broches dans des trous métallisés; SMD soude pads sur la surface. Assemblage, tenue mécanique et thermique varient selon boîtier, contraintes et procédé.
- Dessin : même PCB en coupe avec broche traversante et boîtier SMD sur pads; dépôt de soudure sous chaque montage.
- Limite : ne pas déclarer un montage intrinsèquement plus fiable/sûr; appliquer les critères d’assemblage du produit et du composant.
- Source : checklist PCB et documentation d’empreintes; pas de standard d’acceptation reproduit ici.

### ELEC-078 — Soudure et joint fiable
- Le mouillage relie électriquement/mécaniquement composant et pad; pont de soudure, manque de mouillage et vide sont défauts d’assemblage distincts. Inspection visuelle ne détecte pas tous les défauts cachés.
- Dessin : macroscopie comparative en perspective de joint mouillé, pont adjacent et joint insuffisant, sans code couleur de certification.
- Limite : aucune température, alliage ou classe d’acceptation sans procédé, alliage et norme contractuelle.
- Source : checklist de fabrication PCB, utilisée pour la revue visuelle de base seulement; pas norme IPC.

### ELEC-079 — Empreinte PCB et brochage
- L’empreinte associe pads numérotés, orientation mécanique et repères d’assemblage au pinout électrique. Mauvais pas, numéro/orientation ou pin-1 entraîne un assemblage faux même si le symbole logique est juste.
- Dessin : boîtier à perspective avec pad 1 repéré, lignes de pads numérotés et contour mécanique comparé à une empreinte.
- Limite : le dessin mécanique et le pinout doivent provenir de la datasheet fabricant exacte; aucun pinout générique fourni.
- Source : checklist `jnoss/pcb-checklist` qui demande relecture des datasheets et vérification 1:1 des empreintes.

### ELEC-080 — Dissipateur et chemin thermique
- Chaleur circule jonction→boîtier→interface→dissipateur→air; chaque interface/zone de cuivre ajoute résistance thermique. Orientation, convection et dissipation totale sont propres au système.
- Dessin : boîtier, couche d’interface, dissipateur à ailettes, flèches de flux thermique vers air.
- Limite : ne pas promettre température jonction ni dimensionner un dissipateur sans dissipation, géométrie, ambiance et fiches exactes.
- Sources : checklist PCB (cuivre thermique, vias, séparation source chaude); principes d’énergie/pertes des volumes électroniques antérieurs.

## Décision de représentation

L’aperçu montrera contrastes structurels et chemins thermiques/électriques, jamais des nombres de courant, température, impédance ou règle de conception prétendument universelle. Les dimensions finies restent la responsabilité du stackup, du protocole, du composant, de la norme applicable et du fabricant.

## Revue des rendus, validation et clôture

Dix images Chromium contrôlées individuellement contre leurs fiches. Le détail d’empilement, distinction des vias, boucle de retour, routage de paire et comparatifs d’assemblage restent visibles sans chiffres de design transfer. Le lot passe Atlas staging avec 100 hologrammes CPU et 80 électroniques : **180 hologrammes contrôlés dans deux domaines**.

| Sujet | Contrôle visuel individuel |
|---|---|
| ELEC-071 | Coupe cuivre/diélectrique et via vertical. |
| ELEC-072 | Piste cuivre en relief et chaleur; pas d’ampacité annoncée. |
| ELEC-073 | Vias traversant/borgne/enterré à profondeur distincte. |
| ELEC-074 | Signal et retour dévié autour d’une coupure du plan. |
| ELEC-075 | Condensateur adjacent à la broche et boucle locale. |
| ELEC-076 | Paire couplée avec transition et repères D+/D−. |
| ELEC-077 | Montage traversant et SMD comparés sur substrat. |
| ELEC-078 | Trois exemples visuels séparés : mouillage, pont et joint insuffisant. |
| ELEC-079 | Boîtier, footprint, alignement pads et pad 1. |
| ELEC-080 | Jonction, interface, dissipateur et convection illustrés. |

**Lot 08 clos** après recherches, génération, validation et inspection visuelle; lot 09 ouvert seulement après cette clôture.
