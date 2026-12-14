# Domaine 005 — Cybersécurité et protection des systèmes : recherche du lot 04

**CYB-031 à CYB-040.** Revue factuelle initiale des propositions. Les scènes sont des schémas originaux, pas des preuves d’efficacité ni des reproductions de sources.

**Vérification de statut des publications : 11 décembre 2026.** Les références sont des points d’appui pédagogiques, pas des prescriptions universelles; vérifier les textes officiels et les règles applicables avant toute mise en œuvre.

## Références consultées

- [NIST SP 800-40 Rev. 4 — Enterprise Patch Management Planning](https://csrc.nist.gov/pubs/sp/800/40/r4/final)
- [NIST SP 800-193 — Platform Firmware Resiliency Guidelines](https://csrc.nist.gov/pubs/sp/800/193/final)
- [NIST SP 800-190 — Application Container Security Guide](https://csrc.nist.gov/pubs/sp/800/190/final)
- [NIST SP 800-57 Part 1 Rev. 5 — Key Management](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final)
- [NIST SP 800-144 — Guidelines on Security and Privacy in Public Cloud Computing](https://csrc.nist.gov/pubs/sp/800/144/final)
- [NIST SP 800-207 — Zero Trust Architecture](https://csrc.nist.gov/pubs/sp/800/207/final)
- [NIST SP 800-53 Rev. 5 — Security and Privacy Controls](https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final)
- [CISA — StopRansomware Guide](https://www.cisa.gov/stopransomware/ransomware-guide)

**Actualité et portée :** Les SP 800-40 Rev. 4 et 800-161 Rev. 1 Update 1 du NIST sont citées comme éditions finales. Les SP 800-190 et 800-193 sont des guides : leur application ne prouve pas qu’un produit particulier est sûr.

## Fiches sujet par sujet

### CYB-031 — Gestion des vulnérabilités et correctifs
- **Concept proposé :** Le cycle comprend découverte, priorisation, correction ou mesure compensatoire, vérification et suivi des exceptions.
- **Référence(s) directe(s) :** [NIST SP 800-40 Rev. 4 — Enterprise Patch Management Planning](https://csrc.nist.gov/pubs/sp/800/40/r4/final), [CISA — Known Exploited Vulnerabilities Catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog), [FIRST — Common Vulnerability Scoring System v4.0](https://www.first.org/cvss/v4.0/)
- **Vérification et limite :** CVSS mesure une sévérité, pas le risque propre à l’organisation; considérer aussi l’exploitation connue (KEV), l’exposition, la criticité et les contrôles compensatoires.
- **Choix visuel :** Les vulnérabilités sont triées, corrigées ou compensées, puis la correction est vérifiée. Repères : `Découverte → correctif → Vérification`.

### CYB-032 — Durcissement d’un système d’exploitation
- **Concept proposé :** Le durcissement réduit les services, comptes et paramètres inutiles selon une base de configuration adaptée au rôle du système.
- **Référence(s) directe(s) :** [NIST SP 800-53 Rev. 5 — Security and Privacy Controls](https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final), [NIST CSF 2.0 — Cybersecurity Framework](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf)
- **Vérification et limite :** Les bases de durcissement doivent correspondre à la version du système et à son usage; une restriction excessive peut nuire aux fonctions et à la disponibilité.
- **Choix visuel :** La désactivation de fonctions inutiles réduit l’exposition d’un système. Repères : `Services → durcissement → Réduction`.

### CYB-033 — Détection et réponse sur les terminaux (EDR)
- **Concept proposé :** Un EDR collecte des signaux d’activité et peut soutenir l’investigation ou la réponse; ses capacités dépendent du produit et de son déploiement.
- **Référence(s) directe(s) :** [NIST SP 800-53 Rev. 5 — Security and Privacy Controls](https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final), [CISA — Cross-Sector Cybersecurity Performance Goals](https://www.cisa.gov/cross-sector-cybersecurity-performance-goals)
- **Vérification et limite :** La couverture et la réponse EDR dépendent de l’état de l’agent, de la télémétrie, des règles et de l’examen humain; ce n’est pas une garantie de prévention.
- **Choix visuel :** Les signaux d’un terminal sont collectés et reliés à une alerte à examiner. Repères : `Terminal → EDR → Alerte`.

### CYB-034 — Démarrage sécurisé et intégrité du micrologiciel
- **Concept proposé :** Une chaîne de démarrage vérifie des éléments selon des clés et politiques de confiance; elle ne protège pas de toutes les compromissions après le démarrage.
- **Référence(s) directe(s) :** [NIST SP 800-193 — Platform Firmware Resiliency Guidelines](https://csrc.nist.gov/pubs/sp/800/193/final), [NIST SP 800-53 Rev. 5 — Security and Privacy Controls](https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final)
- **Vérification et limite :** Le démarrage sécurisé aide à vérifier l’intégrité au démarrage selon la configuration de confiance; une compromission en cours d’exécution et une mauvaise gestion des clés restent possibles.
- **Choix visuel :** Les étapes de démarrage vérifient des éléments selon une chaîne de confiance. Repères : `Firmware → démarrage → Mesure`.

### CYB-035 — Gestion de configuration et dérive
- **Concept proposé :** La comparaison à une configuration approuvée révèle des changements inattendus, mais une base incorrecte peut automatiser un état non sûr.
- **Référence(s) directe(s) :** [NIST SP 800-53 Rev. 5 — Security and Privacy Controls](https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final), [NIST CSF 2.0 — Cybersecurity Framework](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf)
- **Vérification et limite :** La conformité de configuration dépend d’une base correcte, versionnée et assortie d’un processus d’exception; détecter une dérive ne la corrige pas sans risque.
- **Choix visuel :** La configuration observée est comparée à une base approuvée et les écarts sont signalés. Repères : `Base → configuration → Dérive`.

### CYB-036 — Sécurité des conteneurs et de l’orchestration
- **Concept proposé :** Images, privilèges, secrets, isolation et plan de contrôle demandent des mesures distinctes selon l’environnement.
- **Référence(s) directe(s) :** [NIST SP 800-190 — Application Container Security Guide](https://csrc.nist.gov/pubs/sp/800/190/final), [NIST SP 800-53 Rev. 5 — Security and Privacy Controls](https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final)
- **Vérification et limite :** Les conteneurs partagent souvent le noyau de l’hôte; l’analyse d’image ne remplace pas les contrôles d’exécution, de l’hôte et de l’orchestrateur.
- **Choix visuel :** L’image, le moteur et le plan d’orchestration forment plusieurs surfaces à protéger. Repères : `Image → conteneur → Runtime`.

### CYB-037 — Modèle de responsabilité partagée du cloud
- **Concept proposé :** Le fournisseur et le client se répartissent des responsabilités qui varient selon le service, le contrat et la configuration.
- **Référence(s) directe(s) :** [NIST SP 800-144 — Guidelines on Security and Privacy in Public Cloud Computing](https://csrc.nist.gov/pubs/sp/800/144/final), [NIST CSF 2.0 — Cybersecurity Framework](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf)
- **Vérification et limite :** Les responsabilités dans le nuage varient selon le service, le contrat et le déploiement; les réglages client et identités restent importants.
- **Choix visuel :** Les tâches de sécurité sont réparties selon le modèle de service et les responsabilités partagées. Repères : `Fournisseur → cloud → Client`.

### CYB-038 — Prévention des fuites de données
- **Concept proposé :** Des règles peuvent détecter ou limiter des transferts sensibles, avec un risque de faux positifs et des enjeux de confidentialité.
- **Référence(s) directe(s) :** [NIST SP 800-53 Rev. 5 — Security and Privacy Controls](https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final), [NIST CSF 2.0 — Cybersecurity Framework](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf)
- **Vérification et limite :** Les règles DLP peuvent collecter trop de données ou bloquer un travail légitime; minimisation des données, examen de la vie privée et recours humain sont pertinents.
- **Choix visuel :** Une règle de prévention des fuites examine un transfert selon une politique de données. Repères : `Donnée → règle DLP → Transfert`.

### CYB-039 — Gestion du cycle de vie des clés
- **Concept proposé :** Création, stockage, accès, rotation, sauvegarde, révocation et destruction des clés doivent être planifiés sur tout leur cycle de vie.
- **Référence(s) directe(s) :** [NIST SP 800-57 Part 1 Rev. 5 — Key Management](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final)
- **Vérification et limite :** Le cycle de vie des clés couvre leur génération, protection, usage, rotation, sauvegarde, révocation et destruction; les choix cryptographiques précis sont hors périmètre ici.
- **Choix visuel :** Une clé est protégée et suivie de sa création à sa révocation ou destruction. Repères : `Création → clé → Révocation`.

### CYB-040 — Sauvegardes isolées et immuables
- **Concept proposé :** Des copies séparées et protégées contre la modification facilitent la reprise, à condition que restauration et intégrité soient testées.
- **Référence(s) directe(s) :** [CISA — StopRansomware Guide](https://www.cisa.gov/stopransomware/ransomware-guide), [NIST SP 800-53 Rev. 5 — Security and Privacy Controls](https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final)
- **Vérification et limite :** Les sauvegardes hors ligne ou immuables réduisent certaines voies d’altération, mais nécessitent des identifiants isolés, des tests de restauration et une reprise saine.
- **Choix visuel :** Une copie isolée est préservée puis utilisée lors d’un test de restauration. Repères : `Copie active → sauvegarde → Copie isolée`.

## Frontières éditoriales et contrôle

Le domaine 003 Informatique conserve les bases de sécurité applicative et les concepts cryptographiques; le domaine 004 Réseaux conserve les protocoles, certificats et architecture de sécurité réseau. Ce domaine traite leur gouvernance et exploitation cyber, sans refaire les explications des principes ou protocoles.

Les 50 SVG passent la validation structurelle Atlas et l’audit automatisé strict de contraste à 390 px, taille minimale des libellés et rendu du relief à trois tons. Ces contrôles ne remplacent pas la revue humaine image par image du rendu pédagogique, ni l’analyse de conformité aux politiques ou lois locales.
