# Revue finale — liste des sujets processeur et pilote

Date : 2026-12-11

## Décisions confirmées

Rak a approuvé la liste des 100 sujets sous réserve de cette revue finale, ainsi que le format `viewBox="0 0 480 300"` (16:10), la marge sûre de 8 % par bord et les trois sujets de comparaison : CPU-002, CPU-025 et CPU-035, chacun en isométrie et en perspective à point de fuite léger.

## Doublons et proximités

J'ai relu les 100 titres et leurs descriptions. Aucun sujet ne répète exactement un autre. Plusieurs paires sont voisines, mais portent sur des objets, des échelles ou des questions différentes. Je les garde séparées et précise leur traitement graphique :

| Sujets voisins | Distinction conservée dans le dessin |
|---|---|
| CPU-002 / CPU-003 / CPU-004 | Coupe du package et des couches; connexions du substrat/interposeur; comparaison d'un die monolithique avec plusieurs chiplets. |
| CPU-005 / CPU-006 / CPU-068 / CPU-090 / CPU-097 | Contacts du processeur; mécanisme du socket; contrôle de compatibilité; gestes d'installation; diagnostic visuel de dégâts. |
| CPU-008 / CPU-010 | Sens des noms de nœuds de fabrication; évolution historique et limites d'une loi de croissance. |
| CPU-012 / CPU-041 / CPU-042 / CPU-043 / CPU-044 | Différence package/cœur/thread logique; exécution répartie entre cœurs; partage SMT dans un cœur; types de cœurs; topologie de clusters. |
| CPU-014 / CPU-021 / CPU-022 / CPU-024 | Commande interne; récupération d'instruction; traduction en micro-opérations; vue d'ensemble des étapes d'un cycle. |
| CPU-026 / CPU-027 / CPU-028 | Unité occupée au même cycle; dépendances entre valeurs; mécanisme de forwarding et bulles d'attente. |
| CPU-035 / CPU-038 | Parcours matériel d'un défaut dans les niveaux de mémoire; comparaison succès/défaut et effet sur la latence. |
| CPU-041 / CPU-077 | Répartition concrète du travail sur plusieurs cœurs; modèle de gain limité par la partie séquentielle. |
| CPU-051 / CPU-055 | Contrat logiciel du jeu d'instructions; contraste de styles d'encodage/décodage RISC et CISC. |
| CPU-061 / CPU-062 | Rôle des signaux d'un bus; formes de topologie d'interconnexion entre blocs. |
| CPU-063 / CPU-067 | Liaisons PCIe disponibles; transfert DMA entre un périphérique et la mémoire sans copie octet par octet par le cœur. |
| CPU-071 / CPU-072 / CPU-073 | Génération et multiplication d'horloge; sens de la fréquence; ajustement dynamique du boost par cœur. |
| CPU-074 / CPU-075 | Instructions achevées par cycle; temps de réponse comparé au débit d'opérations. |
| CPU-079 / CPU-080 | Indicateur de conception thermique; ajustement tension/fréquence et veille pour économiser l'énergie. |
| CPU-081 / CPU-082 / CPU-083 / CPU-085 | Trajet global de la chaleur; interface pâte/contact; dissipation par ailettes et caloducs; circuit liquide AIO. |
| CPU-086 / CPU-087 | Mesure et seuil thermique; réaction de limitation de fréquence. |
| CPU-098 / CPU-099 | Spectre : déduction via prédiction/exécution spéculative; Meltdown : lecture spéculative liée aux privilèges. |

Ces rapprochements sont traités comme des frontières de cadrage, pas comme des suppressions. Aucun identifiant, titre ou sujet n'a été corrigé ou retiré.

## Représentabilité

Chaque sujet peut être représenté par une composition distincte en SVG : coupe ou assemblage pour les pièces, chemin de flux pour les séquences, états/couleurs pour les protocoles, graphes spatiaux pour la topologie, courbes/compteurs schématiques pour les mesures et scènes de diagnostic pour les pannes. Les concepts non matériels (ISA, latence, Amdahl, sécurité, quantique) peuvent employer une métaphore volumétrique annotée par les formes, sans prétendre être une photographie de silicium. Les sujets de comparaison garderont les mêmes objets, cadrage et palette; seule la projection variera.

## Sélection des 10 sujets ordinaires

CPU-001, CPU-013, CPU-019, CPU-029, CPU-032, CPU-039, CPU-042, CPU-064, CPU-073 et CPU-087. Ils couvrent une vue d'ensemble, calcul entier et vectoriel, prédiction, cache, cohérence multicœur, SMT, mémoire, boost et thermique. Avec les six comparaisons approuvées, le pilote comprend 16 visuels.

## État des livrables

La mise à jour du validateur Atlas (480 × 300, ratio 16:10 et zone sûre 8 %) et ses tests sont préparés pour Actions et une PR. Les 16 dessins restent à créer et à examiner un par un avant présentation. Aucune modification n'a été faite dans Lectura; l'adaptation de son emplacement est laissée à une décision d'intégration distincte.

- Nombre de sujets supprimés ou corrigés après revue : **0**.
- Visuels créés à ce stade : **0**.
- Dessins refaits : **0**.
- Limite SVG maintenue : strictement moins de **15 360 octets** par fichier.
