# Domaine 005 — Cybersécurité et protection des systèmes : recherche du lot 01

**CYB-001 à CYB-010.** Revue factuelle initiale des propositions. Les scènes sont des schémas originaux, pas des preuves d’efficacité ni des reproductions de sources.

**Vérification de statut des publications : 11 décembre 2026.** Les références sont des points d’appui pédagogiques, pas des prescriptions universelles; vérifier les textes officiels et les règles applicables avant toute mise en œuvre.

## Références consultées

- [NIST CSF 2.0 — Cybersecurity Framework](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf)
- [NIST SP 800-37 Rev. 2 — Risk Management Framework](https://csrc.nist.gov/pubs/sp/800/37/r2/final)
- [NIST SP 800-30 Rev. 1 — Guide for Conducting Risk Assessments](https://csrc.nist.gov/pubs/sp/800/30/r1/final)
- [NIST SP 800-53 Rev. 5 — Security and Privacy Controls](https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final)
- [NIST SP 800-161 Rev. 1 Update 1 — Cybersecurity Supply Chain Risk Management](https://csrc.nist.gov/pubs/sp/800/161/r1/upd1/final)
- [NIST SP 1326 — C-SCRM Due Diligence Quick-Start Guide (2026)](https://csrc.nist.gov/pubs/sp/1326/final)

**Actualité et portée :** Le CSF 2.0 du NIST (2024) est un cadre volontaire axé sur les résultats, pas une liste de contrôle prescriptive. Les SP 800-30/37 et 800-53 portent sur la gestion du risque et les contrôles; les obligations réglementaires varient selon le secteur et la juridiction.

## Fiches sujet par sujet

### CYB-001 — Confidentialité, intégrité et disponibilité
- **Concept proposé :** Le modèle CIA présente trois objectifs de sécurité qui peuvent entrer en tension selon les besoins du système.
- **Référence(s) directe(s) :** [NIST CSF 2.0 — Cybersecurity Framework](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf)
- **Vérification et limite :** La triade confidentialité-intégrité-disponibilité est un modèle utile; les besoins réels peuvent aussi inclure authenticité, imputabilité, sûreté, vie privée et résilience.
- **Choix visuel :** Les objectifs de confidentialité, d’intégrité et de disponibilité sont représentés comme trois protections complémentaires. Repères : `Donnée → CIA → Service`.

### CYB-002 — Inventaire des actifs
- **Concept proposé :** Un inventaire associe systèmes, données, responsables et dépendances pour savoir ce qui doit être protégé.
- **Référence(s) directe(s) :** [NIST CSF 2.0 — Cybersecurity Framework](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf), [NIST SP 800-53 Rev. 5 — Security and Privacy Controls](https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final)
- **Vérification et limite :** Un inventaire d’actifs n’est utile que si les responsables, dépendances, périmètre et fréquence de mise à jour sont définis.
- **Choix visuel :** Les actifs inventoriés se relient à leurs responsables et à leur niveau de priorité. Repères : `Actifs → inventaire → Priorités`.

### CYB-003 — Classification de l’information
- **Concept proposé :** Une classification attribue des niveaux de sensibilité et guide les règles de traitement, d’accès et de conservation.
- **Référence(s) directe(s) :** [NIST SP 800-53 Rev. 5 — Security and Privacy Controls](https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final)
- **Vérification et limite :** Les étiquettes de classification dépendent de l’organisation; elles n’imposent pas à elles seules des contrôles d’accès ou de traitement.
- **Choix visuel :** Les niveaux de classification orientent le traitement des données. Repères : `Public → sensible → Accès`.

### CYB-004 — Menace, vulnérabilité et risque
- **Concept proposé :** Une menace peut exploiter une vulnérabilité; le risque exprime les conséquences possibles dans un contexte donné.
- **Référence(s) directe(s) :** [NIST SP 800-30 Rev. 1 — Guide for Conducting Risk Assessments](https://csrc.nist.gov/pubs/sp/800/30/r1/final), [NIST SP 800-37 Rev. 2 — Risk Management Framework](https://csrc.nist.gov/pubs/sp/800/37/r2/final)
- **Vérification et limite :** Menace, faiblesse et risque sont liés mais distincts; les estimations dépendent des hypothèses et du contexte.
- **Choix visuel :** Un scénario relie une menace, une faiblesse et des conséquences possibles. Repères : `Menace → risque → Impact`.

### CYB-005 — Évaluation et traitement du risque
- **Concept proposé :** L’évaluation estime les scénarios et leurs impacts, puis aide à choisir réduction, transfert, acceptation ou évitement du risque.
- **Référence(s) directe(s) :** [NIST SP 800-30 Rev. 1 — Guide for Conducting Risk Assessments](https://csrc.nist.gov/pubs/sp/800/30/r1/final), [NIST SP 800-37 Rev. 2 — Risk Management Framework](https://csrc.nist.gov/pubs/sp/800/37/r2/final)
- **Vérification et limite :** Un score de risque n’est pas une probabilité précise; il faut conserver les hypothèses, incertitudes, impacts et responsable de la décision.
- **Choix visuel :** Les scénarios évalués alimentent une décision de traitement du risque. Repères : `Scénarios → évaluation → Décision`.

### CYB-006 — Modélisation des menaces
- **Concept proposé :** Une équipe décrit les actifs, frontières de confiance, adversaires et scénarios d’abus afin de prioriser les mesures de sécurité.
- **Référence(s) directe(s) :** [NIST CSF 2.0 — Cybersecurity Framework](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf), [NIST SP 800-30 Rev. 1 — Guide for Conducting Risk Assessments](https://csrc.nist.gov/pubs/sp/800/30/r1/final)
- **Vérification et limite :** Un modèle de menace est une hypothèse à réexaminer lorsque les actifs, frontières de confiance, menaces ou l’architecture changent.
- **Choix visuel :** Les frontières de confiance rendent visibles les chemins d’abus à analyser. Repères : `Frontières → modèle → Abus`.

### CYB-007 — Surface d’attaque
- **Concept proposé :** La surface d’attaque regroupe les interfaces, privilèges et dépendances qu’un adversaire pourrait tenter d’exploiter.
- **Référence(s) directe(s) :** [NIST CSF 2.0 — Cybersecurity Framework](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf), [NIST SP 800-53 Rev. 5 — Security and Privacy Controls](https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final)
- **Vérification et limite :** La surface d’attaque comprend les interfaces exposées et relations de confiance; un schéma n’est pas un inventaire exhaustif des vulnérabilités.
- **Choix visuel :** Les interfaces et dépendances exposées sont repérées autour d’un actif. Repères : `Interfaces → surface → Exposition`.

### CYB-008 — Défense en profondeur
- **Concept proposé :** Plusieurs contrôles complémentaires réduisent la dépendance à une unique barrière, sans garantir à eux seuls l’absence d’incident.
- **Référence(s) directe(s) :** [NIST CSF 2.0 — Cybersecurity Framework](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf), [NIST SP 800-53 Rev. 5 — Security and Privacy Controls](https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final)
- **Vérification et limite :** La défense en profondeur réduit la dépendance à un seul contrôle, mais des défaillances corrélées peuvent neutraliser plusieurs couches.
- **Choix visuel :** Plusieurs contrôles réduisent la dépendance à une seule barrière. Repères : `Barrière 1 → défense → Barrière 2`.

### CYB-009 — Sécurité dès la conception
- **Concept proposé :** Les exigences, contrôles et hypothèses de sécurité sont intégrés dès la conception puis réévalués au fil du cycle de vie.
- **Référence(s) directe(s) :** [NIST CSF 2.0 — Cybersecurity Framework](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf), [NIST SP 800-218 — Secure Software Development Framework v1.1 (Final)](https://csrc.nist.gov/pubs/sp/800/218/final)
- **Vérification et limite :** La sécurité dès la conception est une pratique de cycle de vie; choisir un cadre ne garantit pas une mise en œuvre sûre.
- **Choix visuel :** Les exigences de sécurité accompagnent le système de la conception à l’exploitation. Repères : `Conception → sécurité → Cycle de vie`.

### CYB-010 — Risque lié aux fournisseurs
- **Concept proposé :** L’évaluation d’un fournisseur examine les accès, dépendances, données et obligations partagées, puis prévoit une surveillance adaptée.
- **Référence(s) directe(s) :** [NIST SP 800-161 Rev. 1 Update 1 — Cybersecurity Supply Chain Risk Management](https://csrc.nist.gov/pubs/sp/800/161/r1/upd1/final), [NIST SP 1326 — C-SCRM Due Diligence Quick-Start Guide (2026)](https://csrc.nist.gov/pubs/sp/1326/final)
- **Vérification et limite :** La diligence envers les fournisseurs doit être proportionnée et continue; un questionnaire ne garantit pas la sécurité de la chaîne d’approvisionnement.
- **Choix visuel :** Les dépendances fournisseurs sont suivies avec les actifs et les contrôles partagés. Repères : `Organisation → fournisseur → Dépendance`.

## Frontières éditoriales et contrôle

Le domaine 003 Informatique conserve les bases de sécurité applicative et les concepts cryptographiques; le domaine 004 Réseaux conserve les protocoles, certificats et architecture de sécurité réseau. Ce domaine traite leur gouvernance et exploitation cyber, sans refaire les explications des principes ou protocoles.

Les 50 SVG passent la validation structurelle Atlas et l’audit automatisé strict de contraste à 390 px, taille minimale des libellés et rendu du relief à trois tons. Ces contrôles ne remplacent pas la revue humaine image par image du rendu pédagogique, ni l’analyse de conformité aux politiques ou lois locales.
