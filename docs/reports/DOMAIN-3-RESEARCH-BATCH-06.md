# Domaine 003 — Recherche et conception du lot 06

**Lot : INFO-051 à INFO-060 — Systèmes d’exploitation.** Recherche par sujet avant dessin; les rendus et la revue visuelle sont consignés après le lot.

## Références consultées et portée

- [MIT PDOS, xv6-riscv — teaching operating system source and labs](https://github.com/mit-pdos/xv6-riscv). Portée: concepts et implémentations représentés, pas une spécification universelle d’un langage, système ou service.
- [OSSU Computer Science curriculum — operating systems and systems foundations](https://github.com/ossu/computer-science). Portée: concepts et implémentations représentés, pas une spécification universelle d’un langage, système ou service.

## Fiches de recherche

### INFO-051 — Cycle de vie d’un processus
- **Fait retenu :** Les états de processus sont un modèle de suivi de l’exécution gérée par un système d’exploitation.
- **Limite :** Les noms et transitions varient selon noyau et stratégie.
- **Repère visuel :** `prêt→actif` ; exemple de compréhension : «prêt → actif → bloqué → prêt». Ce repère bref est inscrit dans le SVG.

### INFO-052 — Threads
- **Fait retenu :** Des threads d’un processus partagent ses ressources, mais chacun possède un état d’exécution.
- **Limite :** Concurrence ne garantit pas l’exécution simultanée sur plusieurs cœurs.
- **Repère visuel :** `T1 || T2` ; exemple de compréhension : «T1 || T2 : piles distinctes, tas partagé». Ce repère bref est inscrit dans le SVG.

### INFO-053 — Ordonnanceur
- **Fait retenu :** L’ordonnanceur arbitre l’exécution des tâches prêtes.
- **Limite :** Priorités, préemption et équité sont des choix de politique et d’implémentation.
- **Repère visuel :** `quantum` ; exemple de compréhension : «quantum écoulé → ordonnanceur choisit T2». Ce repère bref est inscrit dans le SVG.

### INFO-054 — Commutation de contexte
- **Fait retenu :** Une commutation doit préserver l’état requis pour reprendre une tâche interrompue.
- **Limite :** Le contexte et le coût varient selon l’architecture et le type de tâche.
- **Repère visuel :** `PC+regs` ; exemple de compréhension : «registres + PC → sauvegarder / restaurer». Ce repère bref est inscrit dans le SVG.

### INFO-055 — Mémoire virtuelle
- **Fait retenu :** Le mécanisme de traduction sépare les adresses utilisées par le processus de la mémoire physique.
- **Limite :** Le modèle dépend de l’architecture et des politiques du système.
- **Repère visuel :** `VPN→PFN` ; exemple de compréhension : «page virtuelle → cadre → mémoire physique». Ce repère bref est inscrit dans le SVG.

### INFO-056 — Pagination mémoire
- **Fait retenu :** Les tailles de page et niveaux de tables dépendent de l’architecture et des réglages.
- **Limite :** Une page absente peut provoquer une faute de page; elle n’indique pas nécessairement un défaut matériel.
- **Repère visuel :** `VPN|offset` ; exemple de compréhension : «VPN | offset → PTE → PFN | offset». Ce repère bref est inscrit dans le SVG.

### INFO-057 — Permissions de fichiers
- **Fait retenu :** Le modèle POSIX sépare les classes propriétaire, groupe et autres avec des bits de lecture, écriture et exécution.
- **Limite :** ACL, attributs étendus et politiques de sécurité peuvent compléter ce modèle; il n’est pas universel.
- **Repère visuel :** `u/g/o rwx` ; exemple de compréhension : «u:rwx  g:r-x  o:--- (droits POSIX)». Ce repère bref est inscrit dans le SVG.

### INFO-058 — Arborescence de fichiers
- **Fait retenu :** Un chemin permet de nommer un objet dans un espace de noms de fichiers.
- **Limite :** Liens, permissions, casse et stockage physique varient selon système.
- **Repère visuel :** `/home/...` ; exemple de compréhension : «/home/amina/docs/notes.txt (arbre)». Ce repère bref est inscrit dans le SVG.

### INFO-059 — Métadonnées de fichier
- **Fait retenu :** Dans certains systèmes de fichiers Unix, le nom et l’inode sont des objets distincts reliés par l’entrée de répertoire.
- **Limite :** La structure exacte n’est pas commune à tous les systèmes de fichiers.
- **Repère visuel :** `inode→bloc` ; exemple de compréhension : «inode 12 → blocs de données 7, 8, 9». Ce repère bref est inscrit dans le SVG.

### INFO-060 — Appel système
- **Fait retenu :** Les appels système sont une interface documentée entre programmes et noyau.
- **Limite :** Noms, conventions, permissions et disponibilité dépendent du système d’exploitation.
- **Repère visuel :** `user→kernel` ; exemple de compréhension : «mode utilisateur → syscall → noyau». Ce repère bref est inscrit dans le SVG.

## Revue visuelle individuelle et contrôles

Les dix vignettes INFO-051 à INFO-060 ont été réexaminées séparément après le retour signalant un rendu trop générique. Chaque SVG porte maintenant un repère central propre au sujet; l’exemple associé ci-dessus a été vérifié contre son concept. Les vues ont été rendues par Chromium et examinées une par une.

Le lot passe la validation structurelle globale et l’audit du contraste et du relief à 390 px. Les rapports gardent, pour chaque fiche, son fait, sa limite, son repère et son exemple concret.
