# Domaine 003 — Recherche et conception du lot 06

**Lot : INFO-051 à INFO-060 — Systèmes d’exploitation.** Recherche par sujet avant dessin; les rendus et la revue visuelle sont consignés après le lot.

## Références consultées et portée

- [MIT PDOS, xv6-riscv — teaching operating system source and labs](https://github.com/mit-pdos/xv6-riscv). Portée: concepts et implémentations représentés, pas une spécification universelle d’un langage, système ou service.
- [OSSU Computer Science curriculum — operating systems and systems foundations](https://github.com/ossu/computer-science). Portée: concepts et implémentations représentés, pas une spécification universelle d’un langage, système ou service.

## Fiches de recherche

### INFO-051 — Cycle de vie d’un processus
- **Fait retenu :** Les états de processus sont un modèle de suivi de l’exécution gérée par un système d’exploitation.
- **Limite :** Les noms et transitions varient selon noyau et stratégie.
- **Dessin :** scène isométrique originale avec faces et composants distincts; les libellés nomment les éléments et le chemin animé montre le lien fonctionnel.

### INFO-052 — Threads
- **Fait retenu :** Des threads d’un processus partagent ses ressources, mais chacun possède un état d’exécution.
- **Limite :** Concurrence ne garantit pas l’exécution simultanée sur plusieurs cœurs.
- **Dessin :** scène isométrique originale avec faces et composants distincts; les libellés nomment les éléments et le chemin animé montre le lien fonctionnel.

### INFO-053 — Ordonnanceur
- **Fait retenu :** L’ordonnanceur arbitre l’exécution des tâches prêtes.
- **Limite :** Priorités, préemption et équité sont des choix de politique et d’implémentation.
- **Dessin :** scène isométrique originale avec faces et composants distincts; les libellés nomment les éléments et le chemin animé montre le lien fonctionnel.

### INFO-054 — Commutation de contexte
- **Fait retenu :** Une commutation doit préserver l’état requis pour reprendre une tâche interrompue.
- **Limite :** Le contexte et le coût varient selon l’architecture et le type de tâche.
- **Dessin :** scène isométrique originale avec faces et composants distincts; les libellés nomment les éléments et le chemin animé montre le lien fonctionnel.

### INFO-055 — Mémoire virtuelle
- **Fait retenu :** Le mécanisme de traduction sépare les adresses utilisées par le processus de la mémoire physique.
- **Limite :** Le modèle dépend de l’architecture et des politiques du système.
- **Dessin :** scène isométrique originale avec faces et composants distincts; les libellés nomment les éléments et le chemin animé montre le lien fonctionnel.

### INFO-056 — Pagination mémoire
- **Fait retenu :** Les tailles de page et niveaux de tables dépendent de l’architecture et des réglages.
- **Limite :** Une page absente peut provoquer une faute de page; elle n’indique pas nécessairement un défaut matériel.
- **Dessin :** scène isométrique originale avec faces et composants distincts; les libellés nomment les éléments et le chemin animé montre le lien fonctionnel.

### INFO-057 — Permissions de fichiers
- **Fait retenu :** Le modèle POSIX sépare les classes propriétaire, groupe et autres avec des bits de lecture, écriture et exécution.
- **Limite :** ACL, attributs étendus et politiques de sécurité peuvent compléter ce modèle; il n’est pas universel.
- **Dessin :** scène isométrique originale avec faces et composants distincts; les libellés nomment les éléments et le chemin animé montre le lien fonctionnel.

### INFO-058 — Arborescence de fichiers
- **Fait retenu :** Un chemin permet de nommer un objet dans un espace de noms de fichiers.
- **Limite :** Liens, permissions, casse et stockage physique varient selon système.
- **Dessin :** scène isométrique originale avec faces et composants distincts; les libellés nomment les éléments et le chemin animé montre le lien fonctionnel.

### INFO-059 — Métadonnées de fichier
- **Fait retenu :** Dans certains systèmes de fichiers Unix, le nom et l’inode sont des objets distincts reliés par l’entrée de répertoire.
- **Limite :** La structure exacte n’est pas commune à tous les systèmes de fichiers.
- **Dessin :** scène isométrique originale avec faces et composants distincts; les libellés nomment les éléments et le chemin animé montre le lien fonctionnel.

### INFO-060 — Appel système
- **Fait retenu :** Les appels système sont une interface documentée entre programmes et noyau.
- **Limite :** Noms, conventions, permissions et disponibilité dépendent du système d’exploitation.
- **Dessin :** scène isométrique originale avec faces et composants distincts; les libellés nomment les éléments et le chemin animé montre le lien fonctionnel.

## Revue et validation du lot

- **Revue visuelle :** INFO-051 à INFO-055 puis INFO-056 à INFO-060, examinés individuellement par séries de cinq.
- **Décision de périmètre :** INFO-057 est consacré aux permissions POSIX de fichiers plutôt qu’à une hiérarchie de caches, afin d’éviter le doublon avec les entrées cache du catalogue Processeur. La fiche limite explicitement le modèle à POSIX; ACL et politiques complémentaires varient.
- **Validation :** validateur global réussi (300 hologrammes, 3 domaines); audit visuel réussi sur les dix SVG du lot.
- **Blocage restant :** aucun.
