# Domaine 002 — recherche documentée du lot 02

**Lot : ELEC-011 à ELEC-020.** Recherche sujet par sujet réalisée avant conception. Les dessins seront des coupes et vues en volume pour que les jonctions et couches ne soient pas réduites à des symboles abstraits. Aucun seuil, gain ni rating universel ne sera inscrit.

## Sources

1. Tony R. Kuphaldt, _Lessons in Electric Circuits_, volume III _Semiconductors_, miroir PDF dans [suddenven/all-about-circuits-textbook](https://github.com/suddenven/all-about-circuits-textbook). Tables des matières et pages vérifiées localement dans les PDFs : §2.6 « The PN junction » (p.55), §2.7 diodes (p.58), §2.8 BJT (p.62), §2.9 JFET (p.66), §2.10 MOSFET (p.70); chapitre 3, diodes et modèles, p.97–142; chapitre 4, BJT (p.178–282). Édition ancienne (mise à jour 2009), utilisée pour les principes, pas les caractéristiques de produits actuels.
2. Virtual Labs / IIITH, [expérience pédagogique sur photodiodes, LED et cellules solaires](https://github.com/virtual-labs/exp-optoelectronics-photodiodes-iiith), pages [theory.md](https://github.com/virtual-labs/exp-optoelectronics-photodiodes-iiith/blob/main/experiment/theory.md) et [references.md](https://github.com/virtual-labs/exp-optoelectronics-photodiodes-iiith/blob/main/experiment/references.md). La théorie décrit la génération de porteurs par lumière et la recombinaison radiative/non-radiative; les références annoncées incluent Neamen, Singh et Sze/Ng. Ressource pédagogique secondaire, pas une fiche fabricant.

## Recherche par sujet et consignes de dessin

### ELEC-011 — Dopage P/N et porteurs
- Dopage donneur : électrons majoritaires, trous minoritaires; dopage accepteur : trous majoritaires, électrons minoritaires. Les dopants ionisés du réseau restent fixes; ils ne sont pas des porteurs libres.
- **Perspective :** barreau semiconducteur en volume, région P et N colorées distinctement, porteurs mobiles en sphères et dopants ionisés en sites fixes. Montrer qualitativement la différence entre porteur et atome dopant.
- **Limite :** pas de densité de porteurs ou proportion colorée présentée comme une concentration réelle.
- **Source :** vol. III §2.6 (p.55) et contexte de théorie des solides §2.1–2.5.

### ELEC-012 — Jonction PN à l’équilibre
- La diffusion initiale des porteurs majoritaires et leur recombinaison près de l’interface laissent une zone appauvrie en porteurs mobiles et des dopants ionisés fixes. Le champ interne s’oppose à la diffusion nette; à l’équilibre, courant net externe nul.
- **Perspective :** coupe 3D P–déplétion–N, accepteurs négatifs côté P, donneurs positifs côté N et flèche de champ allant de N vers P. Les symboles ionisés sont explicitement distincts des électrons/trous mobiles.
- **Limite :** la largeur de déplétion et le potentiel dépendent du dopage et de la température; aucun chiffre générique.
- **Source :** vol. III §2.6 (p.55), PN junction.

### ELEC-013 — Diode de redressement
- Une jonction PN en direct conduit quand l’anode P est positive par rapport à la cathode N; en inverse, il reste une fuite puis une rupture à limite spécifiée par le composant. La relation courant-tension est non linéaire; une chute fixe « 0,7 V » n’est pas une constante universelle.
- **Dessin livré :** diode axiale en volume avec bague de cathode, anode/cathode étiquetées et flèche du courant conventionnel en direct. Le rendu ne trace pas une caractéristique I–V; la description évite une chute fixe universelle.
- **Limite :** ne pas confondre sens conventionnel du courant et déplacement des électrons; aucun seuil universel.
- **Source :** vol. III §§2.7 et 3.2–3.4 (p.58, p.97–109).

### ELEC-014 — Diode Schottky
- La jonction redresseuse est métal–semiconducteur (et non deux régions PN comme pour la diode classique). La conduction par porteurs majoritaires peut réduire la charge de recouvrement; faible tension directe s’accompagne souvent de compromis en fuite inverse et tenue inverse qui varient par technologie/référence.
- **Perspective :** coupe en volume avec électrode métal, région semiconductrice, barrière et symbole de diode, en comparant clairement sa structure à la PN sans attribuer des valeurs.
- **Limite :** « Schottky = plus rapide/moins de perte » n’est pas absolu pour tout point de fonctionnement.
- **Source :** vol. III chap.3, sections de diode et modèles; source pédagogique ancienne, aucun rating utilisé.

### ELEC-015 — Diode Zener en avalanche contrôlée
- En inverse, une diode conçue pour la rupture peut réguler dans sa zone de fonctionnement lorsqu’un réseau série limite le courant. Les mécanismes physiques dépendent de la tension nominale et du dispositif; la tension réelle bouge avec courant et température.
- **Perspective :** branche série avec résistance et diode à la masse/retour, trajet d’excès de courant et dispositif en volume; distinguer tension de référence du courant qui doit rester borné.
- **Limite :** la Zener n’est pas une source idéale et ne doit pas être mise en direct inverse sans résistance.
- **Source :** vol. III §3.11 « Zener diodes » (p.142) et discussion des ratings §3.3.

### ELEC-016 — Diode TVS de protection transitoire
- Une TVS dévie une surtension transitoire en devenant conductrice autour de sa zone de claquage; la tension de clamp dépend du courant impulsionnel, de la forme d’onde et de l’impédance du trajet. Une protection se coordonne avec la source et la charge.
- **Perspective :** connecteur, ligne protégée, TVS en dérivation vers retour et impulsion qui est déviée; ne pas dessiner la TVS en série dans le signal.
- **Limite :** pas d’affirmation de protection absolue ou de valeur de clamp sans fiche du modèle.
- **Source :** principe de diode et de ratings, vol. III §§3.2–3.4; dessin fonctionnel générique, rating laissé absent.

### ELEC-017 — DEL : émission lumineuse
- Une polarisation directe injecte électrons et trous; leur recombinaison radiative peut produire des photons, en concurrence avec des voies non radiatives. La couleur/longueur d’onde dépend du matériau et de la structure; le courant doit être limité par le circuit d’application.
- **Dessin livré :** boîtier et puce/jonction active en coupe volumique, photons sortants, sens de courant et petite résistance série distincte dans le trajet externe.
- **Limite :** le symbole ou le nom LED ne détermine pas seul courant, résistance, couleur exacte ou rendement.
- **Source :** Virtual Labs IIITH, « LED Operation »; vol. III §2.7 et données de modèle LED dans le volume de semiconducteurs.

### ELEC-018 — Photodiode et photocourant
- Les photons absorbés génèrent des paires électron-trou; le champ de jonction sépare les charges et un photocourant mesurable apparaît. En mode photovoltaïque, on mesure sans polarisation externe; en mode photoconductif, une polarisation inverse peut améliorer la vitesse selon le montage, au prix de bruit/courant d’obscurité.
- **Dessin livré :** rayons incidents sur la jonction en volume, charges de signes séparés et trajet de photocourant vers la sortie. Le dessin illustre un mode de mesure générique; l’alternative photovoltaïque/photoconductive est explicitée dans la fiche plutôt que chiffrée sur le SVG.
- **Limite :** ne pas confondre photodiode avec LED; sensibilité, vitesse et courant d’obscurité dépendent du modèle et du circuit.
- **Source :** Virtual Labs IIITH, théorie photodiode; Neamen/Sze sont des références mentionnées par le dépôt, mais non consultées directement.

### ELEC-019 — Transistor bipolaire NPN/PNP
- Trois régions dopées forment émetteur, base mince et collecteur. En région active, la jonction base-émetteur est polarisée en direct et collecteur-base en inverse; le modèle `IC ≈ β·IB` est une approximation dépendant du composant/point de fonctionnement, et n’est pas la loi de fonctionnement en saturation.
- **Perspective :** coupes empilées N–P–N et P–N–P, broches base/collecteur/émetteur, flèche d’émetteur opposée entre NPN/PNP et sens du courant conventionnel annoté.
- **Limite :** ne pas afficher un gain β universel; ne pas confondre symbole de transistor avec coupe physique à l’échelle.
- **Source :** vol. III §§2.8 et 4.2–4.4 (p.62, p.178+).

### ELEC-020 — MOSFET à enrichissement et commande VGS
- La grille isolée commande la formation d’un canal sous l’oxyde; pour un canal N d’enrichissement, `VGS` positive au-dessus des conditions de conduction permet un canal, tandis qu’un `VGS(th)` est défini pour un petit courant d’essai et ne garantit pas un faible `RDS(on)`. Un MOSFET discret comprend souvent une diode de corps dont le sens dépend du type et du dessin.
- **Perspective :** coupe 3D grille/oxyde/canal/source/drain, porteurs dans canal, mesure `VGS` référencée à la source et diode de corps; ne pas représenter la grille en contact ohmique avec le canal.
- **Limite :** le seuil est une condition de fiche technique, pas une tension « totalement passant »; les caractéristiques dépendent du modèle et de la température.
- **Source :** vol. III §2.10 (p.70–75) et chapitre MOSFET sur caractéristique/ratings.

## État de recherche

Les dix notes individuelles ci-dessus guident la conception. Les sources sont suffisantes pour des schémas conceptuels sans caractéristiques numériques. Pour toute future carte produit ou valeur de catalogue, une fiche fabricant de la référence précise devra compléter la recherche avant dessin; aucune référence commerciale n’est ajoutée à ce lot.
## Résultat du cycle de lot 02

- Dix paires SVG/JSON générées avant toute demande du lot 03. Les solides et coupes sont dessinés en projection 3D isométrique/oblique, les petits labels sont contrôlés à l’échelle mobile et les titres restent distincts.
- Première validation a révélé des légendes trop larges pour les marges (Schottky, Zener, photodiode, BJT) et un titre MOSFET trop long. Les libellés ont été raccourcis sans retirer l’explication des métadonnées; la scène sémiconducteur a ensuite été agrandie dans ses limites sûres.
- Revue visuelle des dix rendus finaux Chromium effectuée; une résistance de limitation a été ajoutée au dessin DEL pour matérialiser le circuit externe. Pas de rating ni de modèle commercial introduit.
- Validation combinée du manifeste temporaire après corrections : **120 SVG passants dans deux domaines** (100 CPU + 20 électronique). Le manifeste de staging n’est pas dans `domains/002-electronique/manifest.json`; le domaine demeure hors catalogue officiel.
- Le lot 02 est clos. Le lot 03 devra commencer par une nouvelle recherche de ses dix sujets et attendre son propre contrôle final.
