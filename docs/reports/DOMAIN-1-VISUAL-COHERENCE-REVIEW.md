# Domaine 1 — audit de cohérence matérielle et palette

**Date :** 2026-12-12. **Portée :** les 39 reprises approuvées seulement, pas les 61 dessins conservés. Références demandées : CPU-001, CPU-019, CPU-032. Examen de chaque reprise rendue à 390 px, puis tri par forme matérielle et fidélité à la palette cyan pétrole/traits fins/accents ambre et rose.

## Résultat

- **39/39 reprises initiales sont terminées** (PR #31–38); CPU-097–100 sont aux formes physiques et à la palette assombrie conformes.
- **35 dessins** restent à harmoniser. La plupart ont des composants matériels rendus en cubes génériques; presque tous ont aussi des aplats saturés d'un style plus vif que les références. Pour les blocs purement conceptuels, garder une forme abstraite est acceptable, mais la palette et l'illustration des composants présents doivent tout de même être harmonisées.
- Les sept lots de cinq qui suivent ne changent pas les contenus JSON ni les faits techniques; ils remplacent les faux volumes par des formes matérielles reconnaissables et alignent les traits/couleurs. Chaque SVG est revu mobile, validé, passé à l'audit de similarité et fusionné avant le lot suivant.

## Liste complète de reprise, par lots de cinq

| Lot | Dessins concernés | Constat de la revue à 390 px |
|---|---|---|
| A | CPU-037, 056, 061, 062, 063 | CPU-037 cache, CPU-061 CPU/DRAM et CPU-063 CPU/GPU/PCH sont des blocs cubiques; les processeurs/réseaux CPU-062 ressemblent à des dés sur silicium. Contraste trop saturé. CPU-056 représente les voies vectorielles par trois gros cubes; concept abstrait, mais finition/couleurs à assombrir. |
| B | CPU-065, 066, 067, 068, 069 | CPU/PCH/GPU/RAM/SSD, socket, BIOS et composants VRM en pavés sans silhouette de package, carte DIMM/M.2, grille LGA ou inducteur. Palette primaire vive. |
| C | CPU-070, 071, 072, 074, 075 | Le reset/firmware est conceptuel (cube permis), mais quartz/PLL et CPU sont des blocs matériels non reconnaissables; le CPU d'IPC est un cube et la pipeline latence/débit utilise des pavés. Plusieurs accents trop vifs. |
| D | CPU-076, 077, 078, 079, 080 | CPU/GPU/RAM/SSD/cœurs en cubes; objets de benchmark et mesure aussi trop génériques. Les états DVFS peuvent rester conceptuels mais les couleurs saturées sont à réduire. |
| E | CPU-081, 082, 083, 084, 085 | Die/IHS/base, cold plate, CPU et bloc-pompe ressemblent à des cubes; ailettes/heatpipes/radiateur ont besoin de vraies structures minces, parallèles et allongées. Palette et traits à assombrir. |
| F | CPU-086, 088, 089, 090, 091 | CPU et socket sont cubiques; capteur/contrôleur, ratio, profil, famille/SKU sont présentés avec des blocs trop vifs. Remplacer les pièces réelles, garder les jetons numériques abstraits. |
| G | CPU-092, 093, 094, 095, 096 | CPU, VM/système, cœur et pièces de diagnostic sont des cubes; les vues de monitoring restent très saturées. Remplacer CPU par package/die, RAM par DIMM, BIOS par flash et composants diagnostiques par les silhouettes adaptées. |

## Hors liste de reprise de cohérence

- CPU-097 : package CPU plat avec capot/contact PGA, socket LGA et contacts en grille; cyan sombre et accents ambre/rose.
- CPU-098–099 : puce plate et tableaux/lignes de cache; chemins transitoires rose/ambre sur fond pétrole.
- CPU-100 : package classique plat, QPU fin à qubits, commande/mesure et cryostat en anneaux elliptiques, palette assombrie.

## État d'exécution

0/35 harmonisés au début de la passe. **Lots A–F fusionnés : 30/35 harmonisés — PR #39 (`a459d873df075f847bdfee8ed96e15c6ec59d552`), #40 (`5abe318078c0d8bb0c2606d65832a7825a9730ac`), #41 (`4fab354225655769d4593803f6a8eb695b634921`), #42 (`dddd5baa52f4cb378e9f3d63b828378c96530c03`), #43 (`3f74f86a59255e41fb5e37814930b87bc259c788`) et #44 (`679a438811ed7d77edb41ab5660bc559451b7d5a`). Lot G (CPU-092–096) : rendu mobile revu, validations locales vertes; PR #45 en préparation.** Ordre strict des lots : A → B → C → D → E → F → G; ne pas commencer le lot suivant avant fusion du précédent. Après la passe : générer le pack/index, faire la Release de test et écrire le rapport final complet du domaine 1.
