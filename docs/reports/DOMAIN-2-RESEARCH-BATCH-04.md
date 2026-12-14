# Domaine 002 — recherche documentée du lot 04

**Lot : ELEC-031 à ELEC-040 — circuits analogiques et circuits intégrés.** Recherche individuelle achevée avant conception. Les futures vues seront des montages/cartes en perspective qui montrent le chemin de signal et les composants essentiels, sans transformer un modèle idéal en spécification de circuit réel.

## Sources consultées

1. Tony R. Kuphaldt, _Lessons in Electric Circuits_, vol. III _Semiconductors_, miroir PDF [suddenven/all-about-circuits-textbook](https://github.com/suddenven/all-about-circuits-textbook/blob/master/3-semiconductors.pdf). Chap.8 : §§8.2–8.5 amplificateur simple/différentiel, AOP et rétroaction (p.358–374); §8.9 ampli différentiel (p.384); §8.10 instrumentation (p.386); §8.12 retour positif (p.390); §8.13–8.14 limites et modèles réels (p.394–415). Édition ancienne (2009), base de fonctionnement uniquement.
2. Même source, vol. II _Alternating Current_, chap.4 §§4.2–4.5 (p.83–97) pour réactance du condensateur; le comportement RC résulte du réseau et dépend de la fréquence, des composants et de la charge.
3. Même source, vol. III chap.9 §9.4 (p.424), signalé « incomplete » par l’édition pour les circuits oscillateurs; utilisé seulement comme rappel qu’une boucle active entretient l’oscillation, pas comme design prêt-à-construire.

## Fiches de recherche sujet par sujet

### ELEC-031 — Amplificateur opérationnel : entrées et rétroaction
- Un AOP reçoit `V+` et `V−`, possède un gain différentiel ouvert élevé, et doit être alimenté. La contre-réaction négative règle le comportement dans la plage de fonctionnement; les entrées ne sont pas reliées entre elles.
- Perspective : puce/AOP, résistances de retour et chemin de sortie, rail(s) d’alimentation et étiquettes `+`/`−` distinctes.
- Limites : mode commun, excursion de sortie, bande passante et stabilité sont propres à la fiche; ne pas dessiner un « court-circuit virtuel » hors boucle valide.
- Source : vol. III §§8.3–8.5 et 8.13–8.14.

### ELEC-032 — Comparateur et hystérésis de Schmitt
- Le comparateur bascule selon la différence d’entrées; une rétroaction positive crée deux seuils d’hystérésis et un état dépendant de l’historique. Un comparateur peut saturer différemment d’un AOP usuel.
- Perspective : IC, entrée capteur et référence; une seconde voie de retour positive dessinée comme élément ajoutant l’hystérésis; graphe seuil-haut/seuil-bas.
- Limites : seuils et polarité dépendent du circuit; l’hystérésis ne signifie pas « mémoire » arbitraire.
- Source : vol. III §8.12 p.390 (rétroaction positive) et §8.13 (limitations).

### ELEC-033 — Amplificateur différentiel
- Le montage amplifie une différence et peut rejeter le mode commun selon l’appariement des résistances et l’AOP; il n’annule pas tout signal commun dans un montage réel.
- Perspective : deux entrées menant à un réseau quatre-résistances et à l’AOP, avec entrée différentielle séparée d’une composante commune.
- Limites : CMRR, tolérances et fréquence limitent le rejet; pas de ratio de résistances numérique universel.
- Source : vol. III §§8.2 et 8.9 p.358, 384.

### ELEC-034 — Amplificateur d’instrumentation
- Architecture courante à forte impédance d’entrée différentielle et ampli de sortie; un réglage commun du gain ne remplace pas la mesure CMRR/offset du modèle.
- Perspective : deux buffers d’entrée, étage différentiel de sortie et résistance de gain, petit signal commun rejeté et signal différentiel amplifié.
- Limites : domaine de mode commun, plage de sortie, bruit, offset et fréquence dépendent du circuit et de l’IC; ne pas étiqueter « infini ».
- Source : vol. III §8.10 p.386.

### ELEC-035 — Filtre RC passe-bas
- R en série et C vers le retour atténuent progressivement les hautes fréquences; la fréquence caractéristique dépend de `R`, `C` et de la charge. Ce n’est pas une coupure abrupte.
- Perspective : résistance et condensateur CMS sur un plan PCB incliné, entrée avant R, sortie au nœud RC, C vers retour et courbe de gain qualitative.
- Limites : tolérances et charge modifient la réponse; pas de `fc` chiffrée sans composants.
- Source : vol. II chap.4 §§4.2–4.5 pour C en AC; principe établi par réseau RC.

### ELEC-036 — Filtre RC passe-haut
- C en série et R vers retour réduisent relativement le continu et transmettent davantage de variations rapides; la réponse reste progressive et dépend de `R`, `C`, de la source et de la charge.
- Perspective : même « famille » de carte mais topologie réellement différente de passe-bas, condensateur d’entrée en série, R shunt et tracé de réponse ascendant.
- Limites : ne pas qualifier un RC unique de bloqueur idéal du continu en tout montage (fuite, charge, transitoires).
- Source : vol. II chap.4 §§4.2–4.5; comportement du réseau qualitatif.

### ELEC-037 — Filtre actif à AOP
- Réseau RC autour d’un élément amplificateur combine sélection fréquentielle, gain et rétroaction. Les pôles réels et la stabilité dépendent de la topologie et de l’AOP.
- Perspective : IC AOP, R/C autour de l’entrée et du retour, réponse fréquentielle qualitative avec pente et bande utile.
- Limites : pas de facteur d’ordre ni de coupure chiffrée sans choisir une topologie et des composants; bande passante et slew-rate limitent la réalisation.
- Source : vol. III §§8.3–8.5, 8.13–8.14; vol. II chapitre4.

### ELEC-038 — Oscillateur à quartz
- Un quartz est un résonateur passif à fort Q; un circuit actif et réseau de charge l’entretiennent à proximité de modes/résonances. Le quartz seul ne produit pas une sortie entretenue.
- Perspective : boîtier/quartz et coupe résonateur séparés d’un amplificateur d’entretien, condensateurs de charge et signal oscillant.
- Limites : fréquence, mode, drive level, charge et démarrage viennent de la référence et du schéma; aucun MHz générique.
- Source : principes d’oscillateurs entretenus, vol. III §9.4 (p.424, édition explicitement incomplète); aucune fiche quartz moderne sélectionnée, rester conceptuel.

### ELEC-039 — Générateur RC et oscillation
- Une oscillation RC exige un élément amplificateur et une rétroaction avec phase/gain appropriés; le réseau passif seul amortit l’énergie. L’amplitude de démarrage et stabilisation dépendent du circuit.
- Perspective : boucle AOP/transistors et réseau RC, chemin de retour fermé, sortie périodique et alimentation distincte.
- Limites : ne pas suggérer une fréquence ou amplitude définie par « R et C » seuls; le régime de démarrage et les non-linéarités comptent.
- Source : vol. III §8.12 rétroaction positive et §9.4 p.424 (incomplet).

### ELEC-040 — Référence de tension
- Une référence maintient une tension d’appui sur une plage de courant/température, contrairement à un rail de puissance général; une diode Zener est une réalisation possible mais dépend de courant et dissipation.
- Perspective : petite référence IC/Zener, résistance ou régulateur d’alimentation et charge distincte, mesure de VREF et rail de puissance séparé.
- Limites : bruit, dérive, courant, dropout et précision dépendent de la référence exacte; ne pas promettre zéro variation.
- Source : vol. III §3.11 Zener p.135+ et §8.13 pour limites de circuits réels. Pas de caractéristique de référence commerciale utilisée.

## Précautions éditoriales

Les sources semiconducteurs sont anciennes et plusieurs sections « oscillator » sont explicitement incomplètes. Les dessins seront volontairement qualitatifs, mais les rôles de chaque composant, topologies et signes de rétroaction seront individualisés; aucune fréquence, gain, bande ou précision ne sera inventé. Si l’on passe d’un schéma de principe à une carte de mesure réelle, chaque AOP/quartz/référence doit d’abord être sélectionné par fiche fabricante.

## Résultat du cycle lot 04

Dix paires SVG/JSON en perspective pour les montages analogiques ont été dessinées après les dix notes de recherche. Le premier contrôle a mis en évidence des légendes passe-bas/passe-haut, quartz, oscillateur RC et référence trop longues pour la marge; elles ont été raccourcies, puis les 140 SVG combinés (100 CPU + 40 électronique) ont passé le validateur temporaire. Les dix rendus finaux du lot 04 ont été revus dans Chromium. Aucune fréquence, précision ou valeur de gain n’est inventée. **Lot 04 clos**; lot 05 doit être documenté avant dessin.
