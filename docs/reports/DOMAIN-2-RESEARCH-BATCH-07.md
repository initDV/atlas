# Domaine 002 — recherche documentée du lot 07

**ELEC-061 à ELEC-070 — capteurs, conditionnement et conversion analogique-numérique.** Notes individuelles avant tout dessin. Principe de transduction et chemin du signal sont distingués des performances d’un composant réel.

## Sources consultées

- Tony R. Kuphaldt, _Lessons in Electric Circuits_, vol. I _Direct Current_, dépôt miroir [GitHub](https://github.com/suddenven/all-about-circuits-textbook/blob/master/1-direct-current.pdf): pont de Wheatstone §9.6 p.289; jauges de contrainte §9.7 pp.321–327. Concepts seulement, texte ancien.
- Kuphaldt, vol. IV _Digital_, même dépôt [GitHub](https://github.com/suddenven/all-about-circuits-textbook/blob/master/4-digital.pdf): conversion analogique/numérique §§13.1–13.3 pp.407–412; SAR §13.6 pp.419–420; considérations pratiques ADC, résolution, cadence d’échantillonnage, aliasing §13.10 pp.427–431.
- Infineon, exemple officiel [PSoC 6 low-power SAR ADC thermistor and ALS](https://github.com/cypresssemiconductorco/mtb-example-psoc6-low-power-sar-adc-thermistor-als): exemple d’acquisition thermistor/ALS, SAR ADC, déclenchement et traitement; les numéros de carte/configuration ne sont pas transposés.
- Infineon, bibliothèque [sensor-light](https://github.com/Infineon/sensor-light): lecture ADC d’un capteur de lumière de type phototransistor et mesure relative. Elle ne spécifie pas une photodiode universelle.
- XinaBox, [SE01 digital Hall effect sensor library](https://github.com/xinabox/arduino-SE01): exemple d’interface d’un capteur Hall; toute résolution ou plage reste liée au composant indiqué par la bibliothèque.
- Projet pédagogique [ADC-TEAM2020/avsdadc_3v3](https://github.com/ADC-TEAM2020/avsdadc_3v3): blocs sample/hold et conversion SAR montrés dans un projet étudiant, qui note des optimisations encore nécessaires; illustration d’architecture uniquement, pas spécification vérifiée.

## Recherches individuelles

### ELEC-061 — Thermistance NTC et diviseur de mesure
- Résistance NTC diminue généralement quand la température monte; un diviseur convertit ce changement en tension lisible par ADC. La relation résistance-température est non linéaire et doit être étalonnée/modélisée avec la fiche du composant.
- Dessin : perle NTC, diviseur, nœud analogique et ADC, flèche qualitative d’échauffement.
- Limite : aucun Beta, résistance nominale, température ou précision par défaut. Tenir compte de l’auto-échauffement et du circuit réel.
- Sources : exemple Infineon thermistor/SAR; vol. IV §13.1.

### ELEC-062 — RTD et mesure résistive de température
- Une RTD utilise l’évolution de résistance d’un élément métallique avec température; mesure exige excitation/lecture adaptée. Résistance des fils, courant d’excitation et auto-échauffement affectent l’exactitude; variantes 2/3/4 fils compensent différemment les fils.
- Dessin : élément platine stylisé, fils de mesure et bloc de mesure différentiel, variantes de raccordement indiquées sans pinout.
- Limite : coefficients, classes, résistance à 0 °C et câblage sont spécifiques à la norme et au modèle; aucune équation coefficientielle n’est présentée comme universelle ici.
- Sources : pont de mesure vol. I §9.6; exemple de chaîne RTD GitHub mentionné uniquement comme modèle pédagogique, pas référence normative.

### ELEC-063 — Pont de Wheatstone et jauge de contrainte
- Quatre bras créent un point différentiel; une variation faible de résistance déséquilibre le pont. Une jauge collée change sa résistance sous contrainte mécanique; câblage et compensation thermique comptent.
- Dessin : losange quatre bras, un bras en jauge sur poutre, excitation et sortie différentielle amplifiée.
- Limite : jauge/colle, facteur de jauge, excitation, facteur thermique et montage mécanique dépendent du fabricant et de l’application.
- Sources : vol. I §§9.6–9.7 pp.289, 321–327.

### ELEC-064 — Capteur Hall
- Effet Hall transforme champ magnétique en signal électrique; certains composants fournissent une sortie analogique proportionnelle dans leur plage, d’autres un état commuté/numérique. Ce sont des catégories distinctes.
- Dessin : aimant, plaque/capteur, lignes de champ et deux variantes symboliques de sortie (analogique / seuil) sans réunir leurs sorties.
- Limite : sensibilité, axe, polarité, offset, gamme, bande passante et sortie dépendent de la référence; pas de champ chiffré.
- Source : bibliothèque d’exemple XinaBox/A1454; elle n’est pas généralisée à tous les Hall.

### ELEC-065 — Phototransistor et détection optique
- Lumière incidente augmente le courant photo dans le transistor; une résistance ou une charge convertit le courant en tension. Sensibilité et réponse temporelle dépendent de la jonction, du montage et de l’éclairement.
- Dessin : faisceau vers phototransistor, courant collecteur et résistance de charge suivis d’une entrée ADC.
- Limite : ne pas attribuer valeur de courant, longueur d’onde, gain ou vitesse sans datasheet; la réponse n’est pas universellement linéaire.
- Source : Infineon `sensor-light` (TEMT6000/mesure relative); rôle général, pas performance d’un modèle.

### ELEC-066 — Conditionnement d’un capteur faible niveau
- Un signal faible peut nécessiter polarisation/excitation, adaptation d’impédance, amplification différentielle, filtrage et référence avant ADC. Chaque étage introduit offset, bruit, limites de bande et saturation potentielle.
- Dessin : capteur/bridge, AOP différentiel, filtre anti-alias et convertisseur, chaque bloc avec chemin de retour distinct.
- Limite : gain et coupure ne se déterminent pas sans amplitude, source, bande, bruit et plage ADC; pas de valeurs décoratives.
- Sources : vol. I jauge/bridge §9.7; vol. IV §13.10 (sampling/anti-alias concept).

### ELEC-067 — Échantillonneur-bloqueur
- Un interrupteur prend un échantillon de la tension, condensateur le conserve brièvement, puis l’ADC convertit pendant HOLD; droop, charge d’acquisition, résistance source, fuite et clock feedthrough déterminent l’erreur réelle.
- Dessin : phases TRACK/HOLD distinctes, interrupteur analogique, condensateur et plateau d’échantillon suivi d’une conversion.
- Limite : fonction généralement intégrée dans l’ADC ou front-end; pas d’architecture exacte de composant revendiquée.
- Source : bloc sample-and-hold dans le projet pédagogique SAR ADC (non optimisé); le rapport distingue exemple et spécification.

### ELEC-068 — Convertisseur analogique-numérique SAR
- SAR effectue des essais successifs du bit le plus significatif au moins significatif, avec DAC interne et comparateur, pour converger vers un code représentant l’entrée échantillonnée.
- Dessin : sample/input, registre SAR, DAC interne en retour, comparateur, séquence MSB→LSB et code final.
- Limite : durée, ENOB, précision, latence, plage, acquisition et bruit dépendent de la référence et de la puce; aucune cadence/résolution arbitraire.
- Source : vol. IV §13.6 pp.419–420.

### ELEC-069 — Convertisseur numérique-analogique R-2R
- Un réseau d’échelles à deux rapports de résistance forme une somme pondérée des bits et une tension analogique; l’exactitude dépend d’appariement, charge, référence et étage tampon.
- Dessin : échelle R/2R en profondeur avec plusieurs bits commutés vers deux rails et sortie analogique.
- Limite : convention de sortie inversée/non-inversée dépend du schéma; l’illustration indique une architecture générique sans pleine échelle.
- Source : vol. IV §13.3 pp.412–413.

### ELEC-070 — Quantification, résolution et bruit d’un ADC
- Un ADC associe des codes discrets à une plage d’entrée; le pas nominal dépend de plage et nombre de codes. Une résolution nominale élevée ne garantit pas exactitude/ENOB, car bruit, offset, non-linéarité, référence et bande s’ajoutent. Échantillonnage trop lent peut aliaser les fréquences.
- Dessin : rampe analogique, paliers de quantification, codes, enveloppe de bruit et filtre en amont suggéré.
- Limite : pas nominal, précision et SNR ne sont pas interchangeables; aucune valeur de bit ou de bruit sans référence/configuration.
- Source : vol. IV §13.10 pp.427–431.

## Décision de conception

Schémas de principe sans tensions ou valeurs de capteur inventées. NTC, RTD, Hall, phototransistor et convertisseurs seront montrés avec les incertitudes et dépendances de composant clairement indiquées; l’ADC ne sera pas présenté comme garantie d’exactitude de toute la chaîne.

## Revue des rendus, validation et clôture

Les dix rendus Chromium ont été comparés individuellement aux fiches : chaîne capteur/ADC, blocs et distinction des signaux analogiques/numériques vérifiés. ELEC-066 avait un titre graphique trop long; titre raccourci, lot rerendu et contrôlé à nouveau. Le lot complet a passé le validateur Atlas temporaire avec les 100 hologrammes du processeur : **170 hologrammes contrôlés dans deux domaines**.

| Sujet | Contrôle visuel individuel |
|---|---|
| ELEC-061 | Thermistance, diviseur, nœud et sortie ADC montrés; aucune constante thermique inventée. |
| ELEC-062 | Élément RTD et fils de force/sense distincts; pas de montage 3/4-fils prescrit. |
| ELEC-063 | Pont quatre bras et jauge mécaniquement séparée; sortie différentielle visible. |
| ELEC-064 | Aimant, capteur Hall et sorties distinctes; aucune sensibilité absolue annoncée. |
| ELEC-065 | Faisceau, transistor photo et charge convertissant le courant en signal. |
| ELEC-066 | Capteur, conditionnement et ADC en cascade; titre compacté puis rerendu. |
| ELEC-067 | Phases TRACK/HOLD, stockage C et signal tenu séparés. |
| ELEC-068 | Conversion SAR avec bloc échantillon, DAC/registre et retour de comparaison. |
| ELEC-069 | Réseau échelle et sortie analogique clairement séparés des bits. |
| ELEC-070 | Signal continu, pas quantifiés, bruit symbolique et codes illustrés sans valeurs trompeuses. |

**Lot 07 clos** après recherche, production, validation, revue individuelle et correction; ouverture du lot 08 autorisée dans le suivi.
