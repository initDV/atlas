# Domaine 005 — Cybersécurité et protection des systèmes : recherche du lot 05

**CYB-041 à CYB-050.** Revue factuelle initiale des propositions. Les scènes sont des schémas originaux, pas des preuves d’efficacité ni des reproductions de sources.

**Vérification de statut des publications : 11 décembre 2026.** Les références sont des points d’appui pédagogiques, pas des prescriptions universelles; vérifier les textes officiels et les règles applicables avant toute mise en œuvre.

## Références consultées

- [NIST SP 800-92 — Guide to Computer Security Log Management](https://csrc.nist.gov/pubs/sp/800/92/final)
- [NIST SP 800-92 Rev. 1 — Log Management Planning Guide (Draft)](https://csrc.nist.gov/pubs/sp/800/92/r1/ipd)
- [NIST SP 800-61 Rev. 3 — Incident Response and CSF 2.0 (2025)](https://csrc.nist.gov/pubs/sp/800/61/r3/final)
- [NIST SP 800-86 — Integrating Forensic Techniques into Incident Response](https://csrc.nist.gov/pubs/sp/800/86/final)
- [CISA — Incident Response Plan Basics](https://www.cisa.gov/resources-tools/resources/incident-response-plan-basics)
- [CISA — StopRansomware Guide](https://www.cisa.gov/stopransomware/ransomware-guide)
- [CISA — Cross-Sector Cybersecurity Performance Goals](https://www.cisa.gov/cross-sector-cybersecurity-performance-goals)
- [MITRE ATT&CK — Adversary Tactics, Techniques, and Procedures](https://attack.mitre.org/)
- [CISA — Cybersecurity tabletop exercise packages](https://www.cisa.gov/resources-tools/services/cybersecurity-tabletop-exercise-packages)

**Actualité et portée :** Statut vérifié le 11 décembre 2026 : la SP 800-61 Rev. 3 du NIST (avril 2025) remplace la Rev. 2. La SP 800-92 Rev. 1 (octobre 2023) reste un projet; le rapport cite la Rev. 0 finale comme référence de base et identifie explicitement le projet.

## Fiches sujet par sujet

### CYB-041 — Journalisation de sécurité
- **Concept proposé :** Les journaux utiles à l’investigation nécessitent des événements pertinents, horodatage cohérent, protection contre l’altération et règles de conservation.
- **Référence(s) directe(s) :** [NIST SP 800-92 — Guide to Computer Security Log Management](https://csrc.nist.gov/pubs/sp/800/92/final), [NIST SP 800-92 Rev. 1 — Log Management Planning Guide (Draft)](https://csrc.nist.gov/pubs/sp/800/92/r1/ipd), [NIST SP 800-53 Rev. 5 — Security and Privacy Controls](https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final)
- **Vérification et limite :** Ne collecter que les événements utiles, protéger leur intégrité et leur accès, synchroniser les horloges et définir la conservation selon les besoins juridiques et opérationnels.
- **Choix visuel :** Des événements issus de plusieurs sources sont transmis à un registre protégé. Repères : `Sources → Événements → Journal scellé`.

### CYB-042 — SIEM et corrélation d’événements
- **Concept proposé :** Un SIEM centralise et corrèle des événements pour aider à détecter des scénarios, sans garantir leur détection automatique.
- **Référence(s) directe(s) :** [NIST SP 800-92 — Guide to Computer Security Log Management](https://csrc.nist.gov/pubs/sp/800/92/final), [NIST CSF 2.0 — Cybersecurity Framework](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf)
- **Vérification et limite :** La corrélation SIEM dépend de la qualité des journaux, de l’heure, des parseurs et de règles ajustées; la centralisation seule ne détecte pas les incidents.
- **Choix visuel :** Des flux d’événements convergent dans un tableau de corrélation destiné à l’analyste. Repères : `Télémétrie → Corrélation → Analyste`.

### CYB-043 — Ingénierie des règles de détection
- **Concept proposé :** Une détection transforme une hypothèse de menace en signaux, seuils, contexte et procédure de triage mesurables.
- **Référence(s) directe(s) :** [NIST CSF 2.0 — Cybersecurity Framework](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf), [MITRE ATT&CK — Adversary Tactics, Techniques, and Procedures](https://attack.mitre.org/)
- **Vérification et limite :** Les règles de détection ont besoin d’une logique documentée, de données de test, d’une gestion des faux positifs, de responsables et d’actions de réponse.
- **Choix visuel :** Plusieurs filtres réduisent les signaux avant de produire une alerte à examiner. Repères : `Événements → Règles → Alerte triée`.

### CYB-044 — Renseignement sur les menaces
- **Concept proposé :** Les indicateurs et analyses de menace doivent être contextualisés, datés et évalués avant d’être utilisés comme décision de blocage.
- **Référence(s) directe(s) :** [NIST CSF 2.0 — Cybersecurity Framework](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf), [MITRE ATT&CK — Adversary Tactics, Techniques, and Procedures](https://attack.mitre.org/)
- **Vérification et limite :** Le renseignement sur les menaces peut être périmé ou trompeur; évaluer la fiabilité de la source, sa pertinence et l’impact défensif avant de bloquer.
- **Choix visuel :** Des renseignements de sources différentes passent par un filtre de confiance avant l’action. Repères : `Sources → Confiance → Action`.

### CYB-045 — Recherche proactive de menaces
- **Concept proposé :** Le threat hunting teste des hypothèses dans les données disponibles pour rechercher des activités non détectées par les alertes existantes.
- **Référence(s) directe(s) :** [MITRE ATT&CK — Adversary Tactics, Techniques, and Procedures](https://attack.mitre.org/), [NIST SP 800-92 — Guide to Computer Security Log Management](https://csrc.nist.gov/pubs/sp/800/92/final)
- **Vérification et limite :** La recherche proactive teste des hypothèses avec la télémétrie disponible, conservée et légalement exploitable; l’absence de résultat ne prouve pas l’absence d’activité.
- **Choix visuel :** Une loupe explore des traces dispersées pour tester une hypothèse de menace. Repères : `Hypothèse → Pistes → Recherche`.

### CYB-046 — Hameçonnage et ingénierie sociale
- **Concept proposé :** La prévention combine vérification des demandes, signalement simple et contrôles techniques; la sensibilisation seule ne suffit pas.
- **Référence(s) directe(s) :** [CISA — Cross-Sector Cybersecurity Performance Goals](https://www.cisa.gov/cross-sector-cybersecurity-performance-goals), [CISA — Incident Response Plan Basics](https://www.cisa.gov/resources-tools/resources/incident-response-plan-basics)
- **Vérification et limite :** La sensibilisation complète les contrôles techniques et les canaux de signalement; elle ne doit pas faire porter aux utilisateurs la responsabilité de défauts de conception systémiques.
- **Choix visuel :** Un courriel suspect est identifié puis envoyé vers un canal de signalement. Repères : `Courriel → Lien trompeur → Signalement`.

### CYB-047 — Défense contre les rançongiciels
- **Concept proposé :** La réduction du risque combine prévention, limitation des privilèges, détection, sauvegardes testées et procédures de reprise.
- **Référence(s) directe(s) :** [CISA — StopRansomware Guide](https://www.cisa.gov/stopransomware/ransomware-guide), [NIST SP 800-61 Rev. 3 — Incident Response and CSF 2.0 (2025)](https://csrc.nist.gov/pubs/sp/800/61/r3/final)
- **Vérification et limite :** La défense contre les rançongiciels repose sur plusieurs couches; isolement et restauration doivent tenir compte des preuves, de l’activité et de sauvegardes saines.
- **Choix visuel :** Une branche infectée est isolée pendant qu’une copie saine sert à la restauration. Repères : `Hôte touché → Confinement → Copie saine`.

### CYB-048 — Cycle de réponse aux incidents
- **Concept proposé :** La préparation, détection, analyse, confinement, éradication et rétablissement sont coordonnés selon le plan et le contexte de l’organisation.
- **Référence(s) directe(s) :** [NIST SP 800-61 Rev. 3 — Incident Response and CSF 2.0 (2025)](https://csrc.nist.gov/pubs/sp/800/61/r3/final), [CISA — Incident Response Plan Basics](https://www.cisa.gov/resources-tools/resources/incident-response-plan-basics)
- **Vérification et limite :** La réponse aux incidents couvre préparation, détection, réponse et rétablissement; les obligations juridiques, de confidentialité et de signalement varient selon le territoire.
- **Choix visuel :** Cinq phases relient préparation et rétablissement, avec le confinement au cœur de l’incident. Repères : `Préparer → Contenir → Rétablir`.

### CYB-049 — Investigation numérique et chaîne de conservation
- **Concept proposé :** La collecte préserve l’intégrité, la provenance et la traçabilité des éléments selon les exigences légales et opérationnelles applicables.
- **Référence(s) directe(s) :** [NIST SP 800-86 — Integrating Forensic Techniques into Incident Response](https://csrc.nist.gov/pubs/sp/800/86/final), [NIST SP 800-61 Rev. 3 — Incident Response and CSF 2.0 (2025)](https://csrc.nist.gov/pubs/sp/800/61/r3/final)
- **Vérification et limite :** La gestion des preuves dépend du droit applicable, du consentement, de l’autorité et des méthodes de collecte; l’intégrité doit être documentée.
- **Choix visuel :** Une pièce est scellée puis transférée entre responsables avec une trace de garde. Repères : `Élément → Scellé → Traçabilité`.

### CYB-050 — Continuité, reprise et exercices
- **Concept proposé :** Des objectifs de reprise et des exercices vérifient que les personnes, procédures et systèmes peuvent maintenir ou restaurer les activités essentielles.
- **Référence(s) directe(s) :** [NIST CSF 2.0 — Cybersecurity Framework](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf), [CISA — Cybersecurity tabletop exercise packages](https://www.cisa.gov/resources-tools/services/cybersecurity-tabletop-exercise-packages), [CISA — StopRansomware Guide](https://www.cisa.gov/stopransomware/ransomware-guide)
- **Vérification et limite :** Les objectifs de reprise et les résultats d’exercice dépendent de l’organisation; un exercice sur table ne prouve pas qu’une restauration technique fonctionnera.
- **Choix visuel :** Un service bascule vers un site secondaire pour maintenir les fonctions essentielles. Repères : `Site principal → Bascule → Reprise`.

## Frontières éditoriales et contrôle

Le domaine 003 Informatique conserve les bases de sécurité applicative et les concepts cryptographiques; le domaine 004 Réseaux conserve les protocoles, certificats et architecture de sécurité réseau. Ce domaine traite leur gouvernance et exploitation cyber, sans refaire les explications des principes ou protocoles.

Les 50 SVG passent la validation structurelle Atlas et l’audit automatisé strict de contraste à 390 px, taille minimale des libellés et rendu du relief à trois tons. Ces contrôles ne remplacent pas la revue humaine image par image du rendu pédagogique, ni l’analyse de conformité aux politiques ou lois locales.
