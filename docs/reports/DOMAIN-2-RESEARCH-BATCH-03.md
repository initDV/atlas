# Domaine 002 — recherche documentée du lot 03

**Lot : ELEC-021 à ELEC-030.** Chaque entrée est documentée avant la conception. L’ensemble porte sur la commutation et l’amplification transistorisées, les interrupteurs de puissance et la barrière optique. Les vues devront montrer le composant et les chemins électriques en perspective; aucun essai secteur ou valeur de référence universelle.

## Sources vérifiées

1. Tony R. Kuphaldt, _Lessons in Electric Circuits_, vol. III _Semiconductors_, [PDF du volume](https://github.com/suddenven/all-about-circuits-textbook/blob/master/3-semiconductors.pdf), miroir vérifié des PDFs. §4.2 « The transistor as a switch » (p.178), §4.4 active-mode operation (p.185), §4.5 common-emitter (p.191), §4.15 ratings (p.271); §6.12 IGBTs (p.315); §7.5 SCR (p.331); §7.6 TRIAC (p.343). Mise à jour 2009 : principe, pas les ratings d’un produit actuel.
2. Virtual Labs / IIITH, [théorie pédagogique DEL/photodiodes](https://github.com/virtual-labs/exp-optoelectronics-photodiodes-iiith/blob/main/experiment/theory.md), consultée pour la source optique et le couplage lumière-détecteur. Elle ne qualifie pas un optocoupleur de sécurité; aucune classe d’isolation ou distance normative ne sera chiffrée.

## Fiches individuelles

### ELEC-021 — BJT en interrupteur saturé
- Blocage : courant collecteur bas; transition; saturation : les jonctions base-émetteur et base-collecteur sont en direct, la relation active `IC ≈ β·IB` n’est plus un dimensionnement fiable.
- Vue en volume du transistor NPN et de sa charge, chemin courant base, charge et états blocage/saturation; résistance de base distincte du composant.
- Ne pas promettre une chute VCE(sat) universelle ni omettre que la base doit être correctement commandée.
- Source : vol. III §4.2 p.178 et §4.15 pour les ratings.

### ELEC-022 — BJT à émetteur commun
- L’émetteur est commun aux ports entrée/sortie; une variation d’entrée autour d’un point de repos actif produit une sortie inversée. Gain dépend du point de repos, du transistor, des résistances, de la charge et des condensateurs de couplage.
- Vue en perspective d’un étage NPN, résistance de collecteur, réseau de polarisation, condensateur d’entrée/sortie et tracés entrée/sortie inversés.
- Ne pas afficher un gain fixe ou faire fonctionner le transistor hors de sa région prévue.
- Source : vol. III §§4.4–4.5 p.185–204 et §4.9 pour polarisation.

### ELEC-023 — MOSFET canal N côté bas
- Source de la charge au rail positif; drain au nœud commuté; source au retour. C’est `VGS`, et non la tension grille par rapport à la masse, qui commande le canal. La diode de corps a une orientation fixée par la structure.
- Vue perspective d’un MOSFET discret/section de canal, charge au-dessus, retour commun et commande de grille rapportée à la source.
- Ne pas confondre circuit côté bas avec interruption galvanique ni oublier l’état grille flottante au démarrage.
- Source : vol. III §2.10 p.70–75 et chap.6 §§6.1–6.3; aucun rating de référence choisi.

### ELEC-024 — MOSFET canal P côté haut
- Un PMOS côté haut se commande par une différence grille-source appropriée; la source est proche du rail positif, et une commande logique référencée à la masse ne suffit pas toujours. Les limites `VGS` et d’avalanche dépendent de la fiche.
- Vue d’un interrupteur PMOS entre alimentation et charge, rail haut, commande avec mesure `VGS` et diode de corps orientée.
- Ne pas suggérer que tirer simplement la grille vers zéro fonctionne à n’importe quelle tension d’alimentation.
- Source : principes MOSFET vol. III §2.10 et chap.6; raisonnement de circuit, sans composant nominal.

### ELEC-025 — MOSFET de puissance et pertes
- En régime résistif conducteur, pertes simplifiées `P ≈ ID²·RDS(on)`; résistance et pertes évoluent avec température et point de polarisation. Pertes de commutation s’ajoutent selon fréquences, pente et charge. Le boîtier doit évacuer la chaleur.
- Vue en perspective d’une puce MOSFET, chemins de courant, masse thermique vers boîtier/circuit et radiateur.
- Ne pas assimiler la valeur RDS(on) à une constante pour tout VGS/température, ni inférer un courant permis d’un seul paramètre.
- Source : vol. III §2.10, chap.6 et §4.15 p.271 pour ratings/packages; usage qualitatif.

### ELEC-026 — Charge de grille et driver MOSFET
- La grille est isolée en continu mais comporte une capacité/charge à déplacer; le driver source/absorbe des impulsions de courant pour accélérer les fronts. La charge est non linéaire pendant la commutation; `Qg` dépend du composant et des conditions.
- Vue isométrique driver–résistance de grille–MOSFET, fronts de commande et petit déplacement de charge sur la grille.
- Ne pas représenter la grille comme une entrée sans courant transitoire, ni proposer une valeur de résistance universelle.
- Source : structure de grille vol. III §2.10; la valeur exacte de charge doit venir de la fiche du MOSFET et du driver retenus, aucun numéro choisi ici.

### ELEC-027 — IGBT
- Grille isolée de type MOS commande une structure de puissance à conduction bipolaire. Le compromis conduction/commutation diffère d’un MOSFET; le courant de queue à l’arrêt est un phénomène de commutation propre aux technologies et conditions.
- Vue en couches de la structure IGBT et boîtier de puissance, grille isolée et trajet de porteurs majoritaires/minoritaires distingués.
- Ne pas appeler IGBT « MOSFET plus gros »; pas d’allégation universelle de vitesse/courant.
- Source : vol. III §6.12 p.315.

### ELEC-028 — Thyristor SCR et verrouillage
- Le SCR comporte une structure PNPN et une électrode de gâchette. Une impulsion de gâchette peut l’amorcer en direct; il reste verrouillé tant que le courant d’anode ne descend pas sous le courant de maintien propre au dispositif.
- Vue 3D PNPN, gâchette latérale et chemin principal courant anode-cathode, plus état amorcé.
- La gâchette n’est pas un contrôle continu analogique qui coupe immédiatement le SCR; ne pas enseigner l’interruption de gâchette comme extinction.
- Source : vol. III §§2.11 et 7.5 p.331.

### ELEC-029 — TRIAC et charge alternative
- Un TRIAC peut conduire dans les deux polarités entre ses bornes principales et être déclenché par sa gâchette; après déclenchement, la commutation naturelle dépend du courant qui retombe et de la charge. Les charges inductives compliquent `dv/dt`, `di/dt` et l’extinction.
- Vue du composant en volume avec alternance des deux directions du courant et charge sur une source alternative conceptuelle.
- Ne pas le réduire à deux MOSFET, ni proposer de câblage secteur réel dans la fiche.
- Source : vol. III §7.6 p.343.

### ELEC-030 — Optocoupleur et barrière optique
- Une source LED commande optiquement un photodétecteur séparé; le signal traverse la barrière par lumière, sans liaison conductrice directe dans le modèle. Variantes à phototransistor, logique ou TRIAC n’ont ni le même transfert ni les mêmes ratings.
- Vue éclatée en perspective : LED, flèche de photons, photodétecteur, deux côtés galvanisés et repère d’une barrière sans conducteur.
- Ne pas assimiler une séparation dessinée à une isolation homologuée; tension d’isolement/distance dépend du composant et des normes du produit.
- Source : optique selon Virtual Labs IIITH; la sécurité de barrière exige une fiche d’optocoupleur réelle, absente de ce dessin générique.

## Limites et critères de dessin

Le volume de 2009 suffit pour le principe, mais non pour choisir de nouveaux MOSFETs/IGBTs/SCRs ou optocoupleurs. Les dessins n’emploieront donc aucune valeur chiffrée, aucun test au secteur et aucun conseil de sécurité normatif. Pour une fiche de montage réel, une référence fabricant doit être recherchée avant toute valeur ou recommandation.

## Résultat du cycle lot 03

Dix diagrammes de commutation/amplification en volume 3D ont été produits après la recherche individuelle. Le validateur a d’abord rejeté deux chemins relatifs hérités de la syntaxe de dessin; ils ont été remplacés par des polylignes absolues et dix SVG/JSON repassent ensuite dans le manifeste temporaire combiné. Les dix rendus Chromium finaux ont été contrôlés visuellement; le rendu optocoupleur confirme deux côtés sans conducteur direct et une barrière optique. Aucun rating produit/norme n’est affiché. **Lot 03 clos** après revue et revalidation; lot 04 à rechercher avant conception.
