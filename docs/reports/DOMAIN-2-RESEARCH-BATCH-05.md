# Domaine 002 — recherche documentée du lot 05

**Lot : ELEC-041 à ELEC-050 — logique matérielle et temporisation.** Recherche individuelle avant dessin. La logique du dessin montre chemins de courant et niveaux conceptuels; les niveaux électriques absolus restent dépendants de la famille logique et de sa fiche.

## Source principale vérifiée

Tony R. Kuphaldt, _Lessons in Electric Circuits_, vol. IV _Digital_, dépôt PDF miroir [suddenven/all-about-circuits-textbook](https://github.com/suddenven/all-about-circuits-textbook/blob/master/4-digital.pdf), édition 2007. Repères dans le texte/tables de matières : §3.2 NOT/inverseur (p.33), §3.7 CMOS (p.68), logique et marges de bruit §3.10 (p.90); interrupteur Schmitt expliqué dans la discussion CMOS (p.74–75); §9.7 multiplexeurs (p.293); §10.2 latch SR (p.303), §10.4 latch D (p.308), §10.5 bascules déclenchées par front (p.310); §11.1 séquence binaire (p.323), §§11.2–11.4 compteurs (p.325–338); minuterie NE555 et montage astable illustrés avec un compteur au §12.6 (p.401). Le volume sert aux principes, ses références de composants ne sont pas reprises comme spécifications modernes.

## Fiches par sujet

### ELEC-041 — Inverseur CMOS
- Réseau complémentaire PMOS en tirage haut et NMOS en tirage bas; entrée basse tire la sortie vers le rail haut, entrée haute tire vers le retour. Le courant statique idéal est faible à l’état stable, mais charge et transitions consomment.
- Perspective : coupe de puce CMOS, paire PMOS/NMOS, rail haut/retour et nœuds entrée-sortie.
- Limite : ne pas conclure que courant statique réel est strictement nul; familles, charge et transitions comptent.
- Source : vol. IV §§3.2 et 3.7 (p.33, 68).

### ELEC-042 — Porte NAND CMOS
- Une NAND combine un réseau NMOS série pour l’état bas et des PMOS parallèles pour tirer la sortie au haut; la logique de sortie est NOT(A AND B).
- Perspective : deux piles/réseaux de transistors avec nœuds partagés et une sortie, plus petite table de vérité.
- Limite : éviter de faire passer le réseau logique pour une porte idéale indépendante de charge/temps.
- Source : vol. IV §§3.4 et 3.7, p.48–81.

### ELEC-043 — Porte NOR CMOS
- NOR = NOT(A OR B); réseau pull-down NMOS en parallèle et pull-up PMOS en série pour deux entrées.
- Perspective : topologie complémentaire distincte de la NAND, entrée A/B et sortie, niveaux logique visibles.
- Limite : pas de courant d’entrée/consommation réel universel sans famille de circuit.
- Source : vol. IV §§3.4 et 3.7.

### ELEC-044 — Trigger de Schmitt logique
- Hystérésis entre seuil de commutation montant et descendant donne une immunité au bruit sur entrée lente/bruitée; seuils ne sont pas les mêmes que VIH/VIL des portes sans hystérésis.
- Perspective : cellule logique avec rétroaction positive et courbe entrée/sortie à deux seuils.
- Limite : hystérésis, seuils et logique active-haute/basse dépendent du composant.
- Source : vol. IV discussion de Schmitt dans logique CMOS, p.74–75, et §3.10 p.90.

### ELEC-045 — Bascule SR / latch
- Deux portes croisées gardent un état par rétroaction; set/reset change l’état, les entrées ne doivent pas être décrites comme deux bits ordinaires indépendants. L’état interdit dépend de la convention NAND/NOR et des niveaux actifs.
- Perspective : deux portes CMOS interconnectées avec boucles Q/Q̅, lignes S et R, conservation d’état.
- Limite : distinguer latch sensible aux niveaux de bascule à front; expliciter le cas interdit pour la variante dessinée.
- Source : vol. IV §§10.1–10.3 p.299–308.

### ELEC-046 — Bascule D déclenchée par horloge
- À un front actif, la donnée D est capturée vers Q puis maintenue jusqu’au front suivant; setup/hold et propagation restent des temps de composant.
- Perspective : boîtier de bascule, entrée D, horloge, Q/Q̅ et chronogramme avant/après front.
- Limite : ne pas dire que D suit la sortie en continu comme un latch transparent; ne pas inventer temps de setup/hold.
- Source : vol. IV §§10.4–10.5 p.308–315.

### ELEC-047 — Compteur binaire matériel
- Les bascules changent d’état selon une séquence binaire; asynchrone/ripple propage des transitions étage par étage, synchrone partage une horloge et a une logique différente.
- Perspective : plusieurs bascules en chaîne, poids des bits, horloge et séquence d’état à quelques pas.
- Limite : distinguer fréquence de bits et fréquence d’horloge; ne pas masquer délais de propagation.
- Source : vol. IV §§11.1–11.4 p.323–338.

### ELEC-048 — Multiplexeur numérique
- Un MUX sélectionne un de plusieurs signaux d’entrée vers une sortie selon lignes de sélection; ne pas le confondre avec un démultiplexeur qui distribue une entrée vers une sortie choisie.
- Perspective : bloc multicouche en volume avec plusieurs entrées séparées, arbre de commutation logique, sélection et une sortie.
- Limite : un MUX numérique transporte un niveau logique; ce n’est pas par défaut un interrupteur analogique à large bande.
- Source : vol. IV §9.7 p.293.

### ELEC-049 — NE555 en astable
- Le timer charge/décharge un condensateur entre seuils internes et commute sa sortie périodiquement; résistances, condensateur, seuils, alimentation et tolérances fixent la temporisation.
- Perspective : boîtier 555, condensateur avec chemin de charge/décharge distinct, sortie carrée et réseau résistif.
- Limite : la formule de fréquence dépend du câblage exact et des paramètres; aucune fréquence ou valeur nominale n’est affichée.
- Source : vol. IV schéma/description NE555 astable dans l’application de compteur §12.6 p.401; pas de fiche 555 commerciale consultée.

### ELEC-050 — Niveaux logiques et marges de bruit
- Un 0/1 logique correspond à des plages de tension garanties : `VIL/VIH` à l’entrée et `VOL/VOH` à la sortie. Marges = séparation entre niveaux garantis; compatibilité dépend des familles, tensions d’alimentation et charges.
- Perspective : deux boîtiers de familles logiques raccordés, fenêtres de seuils et zone de marge/hors-spécification représentées sur un axe.
- Limite : valeurs TTL historiques ou CMOS ne sont pas universelles; toute valeur doit correspondre aux fiches précises des deux familles.
- Source : vol. IV §3.10 p.90.

## Règle de conception

Les seuils de porte, niveaux, temps de bascule, tolérances et caractéristiques d’un timer sont spécifiques à une famille ou référence. Les dessins de principe resteront sans nombres arbitraires; aucune valeur électrique absolue ne sera empruntée à l’exemple ancien.


## Contrôle des rendus et clôture

Les dix dessins ont été ouverts et contrôlés individuellement dans Chromium après la première génération. La revue a révélé des titres trop longs pour la zone graphique, ainsi que des intitulés de repères aux bords. J’ai raccourci les titres affichés et les légendes du lot, et relié le nœud de sortie commun de l’inverseur CMOS aux deux branches de transistor. Re-rendus Chromium inspectés après correction; les chemins, sorties et libellés restent dans la zone visible. Le contrôle Atlas combiné staging (manifestes 100 CPU + 50 électronique) a réussi : **150 hologrammes dans deux domaines**. Aucun paramètre non sourcé n’est ajouté. **Lot 05 clos**; lot 06 à documenter avant production.

| Sujet | Contrôle de rendu |
|---|---|
| ELEC-041 | Inverseur, rails et sortie commune lisibles; titre raccourci; nœud commun des drains raccordé. |
| ELEC-042 | Réseaux NAND et entrées/sortie lisibles; formule de sortie indiquée. |
| ELEC-043 | Topologie NOR différenciée, repères d’entrée et de sortie maintenus. |
| ELEC-044 | Signal bruité, deux seuils, hystérésis et sortie nette distincts. |
| ELEC-045 | Deux portes et boucles croisées visibles; entrées S/R séparées des sorties. |
| ELEC-046 | Entrées D/CLK, triangle de front et sorties Q/Q̅ identifiables. |
| ELEC-047 | Quatre étages Q et séquence de comptage ordonnée; horloge séparée. |
| ELEC-048 | Plusieurs entrées, commande de sélection et sortie unique clairement rendues. |
| ELEC-049 | Timer 555, réseau RC, condensateur et train d’impulsions représentés. |
| ELEC-050 | Driver/récepteur, zones de niveau et repère de marge; labels abrégés pour rester lisibles. |

Après cette revue, chaque rendu a été rerendu; les dix SVG/JSON passent le contrôle combiné.
