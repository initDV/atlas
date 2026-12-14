# Domaine 005 — Cybersécurité et protection des systèmes : recherche du lot 02

**CYB-011 à CYB-020.** Revue factuelle initiale des propositions. Les scènes sont des schémas originaux, pas des preuves d’efficacité ni des reproductions de sources.

**Vérification de statut des publications : 11 décembre 2026.** Les références sont des points d’appui pédagogiques, pas des prescriptions universelles; vérifier les textes officiels et les règles applicables avant toute mise en œuvre.

## Références consultées

- [NIST SP 800-63-4 — Digital Identity Guidelines (2025)](https://csrc.nist.gov/pubs/sp/800/63/4/final)
- [CISA — Implementing Phishing-Resistant MFA](https://www.cisa.gov/resources-tools/resources/implementing-phishing-resistant-mfa)
- [NIST SP 800-207 — Zero Trust Architecture](https://csrc.nist.gov/pubs/sp/800/207/final)
- [NIST SP 800-162 — Guide to Attribute Based Access Control](https://csrc.nist.gov/pubs/sp/800/162/upd2/final)
- [NIST SP 800-53 Rev. 5 — Security and Privacy Controls](https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final)

**Actualité et portée :** La SP 800-63-4 du NIST est la révision finale de juillet 2025 et remplace la SP 800-63-3. Ses exigences d’assurance ont un champ d’application défini; elles ne constituent pas une règle universelle hors de ce périmètre.

## Fiches sujet par sujet

### CYB-011 — Cycle de vie des identités
- **Concept proposé :** La création, modification, suspension et suppression des identités doivent suivre les événements de travail et les responsabilités réelles.
- **Référence(s) directe(s) :** [NIST SP 800-63-4 — Digital Identity Guidelines (2025)](https://csrc.nist.gov/pubs/sp/800/63/4/final), [NIST SP 800-53 Rev. 5 — Security and Privacy Controls](https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final)
- **Vérification et limite :** Les événements du cycle de vie des identités doivent être répercutés dans tous les systèmes; un retrait tardif laisse des accès résiduels.
- **Choix visuel :** Une ligne de vie distingue arrivée, changement de droits, suspension et retrait de l’identité. Repères : `Arrivée → Changement → Retrait`.

### CYB-012 — Authentification multifacteur
- **Concept proposé :** L’authentification multifacteur combine des facteurs distincts; plusieurs secrets du même type ne constituent pas nécessairement plusieurs facteurs.
- **Référence(s) directe(s) :** [NIST SP 800-63-4 — Digital Identity Guidelines (2025)](https://csrc.nist.gov/pubs/sp/800/63/4/final)
- **Vérification et limite :** Les facteurs doivent appartenir à des catégories distinctes; deux secrets reposant uniquement sur la connaissance ne sont pas nécessairement une authentification multifacteur.
- **Choix visuel :** Un appareil et une clé matérielle apportent deux facteurs distincts à l’ouverture du compte. Repères : `Appareil → Clé → Compte`.

### CYB-013 — Authentificateur résistant à l’hameçonnage
- **Concept proposé :** Des mécanismes liés au contexte du site ou du service réduisent le risque de réutilisation d’un code volé, sans supprimer toutes les attaques.
- **Référence(s) directe(s) :** [NIST SP 800-63-4 — Digital Identity Guidelines (2025)](https://csrc.nist.gov/pubs/sp/800/63/4/final), [CISA — Implementing Phishing-Resistant MFA](https://www.cisa.gov/resources-tools/resources/implementing-phishing-resistant-mfa)
- **Vérification et limite :** La résistance à l’hameçonnage dépend du protocole et du lien avec le vérificateur; les SMS et codes à usage unique saisis manuellement n’y résistent pas.
- **Choix visuel :** Un défi lié à l’origine est répondu par une clé d’authentification résistante à l’hameçonnage. Repères : `Défi → Passkey → Origine`.

### CYB-014 — Fédération d’identités et SSO
- **Concept proposé :** La fédération permet à un service de s’appuyer sur une identité fournie par un autre domaine selon des règles de confiance explicites.
- **Référence(s) directe(s) :** [NIST SP 800-63-4 — Digital Identity Guidelines (2025)](https://csrc.nist.gov/pubs/sp/800/63/4/final)
- **Vérification et limite :** La confiance fédérée est limitée par le protocole, le service destinataire, l’émetteur et les attributs transmis; l’authentification unique ne signifie pas confiance universelle.
- **Choix visuel :** Une assertion traverse un pont de confiance entre fournisseur d’identité et service destinataire. Repères : `Émetteur → Assertion → Service`.

### CYB-015 — Modèles de contrôle d’accès
- **Concept proposé :** RBAC associe des permissions à des rôles et ABAC évalue des attributs; leur adéquation dépend de la politique et de son administration.
- **Référence(s) directe(s) :** [NIST SP 800-162 — Guide to Attribute Based Access Control](https://csrc.nist.gov/pubs/sp/800/162/upd2/final), [NIST SP 800-53 Rev. 5 — Security and Privacy Controls](https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final)
- **Vérification et limite :** RBAC et ABAC sont des modèles, pas des produits; la complexité des règles et la qualité des attributs influent sur les décisions d’accès.
- **Choix visuel :** Une matrice d’autorisations et des attributs alimentent une décision de contrôle d’accès. Repères : `Rôles → Attributs → Décision`.

### CYB-016 — Gestion des accès privilégiés (PAM)
- **Concept proposé :** Les comptes à privilèges sont isolés, surveillés et administrés avec des contrôles renforcés et des sessions traçables.
- **Référence(s) directe(s) :** [NIST SP 800-53 Rev. 5 — Security and Privacy Controls](https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final), [NIST SP 800-207 — Zero Trust Architecture](https://csrc.nist.gov/pubs/sp/800/207/final)
- **Vérification et limite :** L’enregistrement et le coffre-fort des sessions privilégiées soulèvent des enjeux de vie privée, disponibilité et accès d’urgence à encadrer.
- **Choix visuel :** Un administrateur franchit un coffre PAM avant d’atteindre la ressource privilégiée. Repères : `Administrateur → Coffre PAM → Cible`.

### CYB-017 — Accès juste-à-temps
- **Concept proposé :** Un privilège temporaire est accordé pour une tâche et une durée limitées, avec approbation et journalisation lorsque la politique l’exige.
- **Référence(s) directe(s) :** [NIST SP 800-63-4 — Digital Identity Guidelines (2025)](https://csrc.nist.gov/pubs/sp/800/63/4/final), [NIST SP 800-53 Rev. 5 — Security and Privacy Controls](https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final)
- **Vérification et limite :** L’accès juste-à-temps exige une portée limitée, une expiration, une trace et un mécanisme d’urgence; un droit temporaire peut aussi être détourné.
- **Choix visuel :** L’accès temporaire traverse un sablier et expire à la fin de sa fenêtre autorisée. Repères : `Demande → Durée → Expiration`.

### CYB-018 — Identités de service et de charge de travail
- **Concept proposé :** Les services utilisent des identités dédiées, limitées et renouvelables plutôt que des comptes humains partagés.
- **Référence(s) directe(s) :** [NIST SP 800-63-4 — Digital Identity Guidelines (2025)](https://csrc.nist.gov/pubs/sp/800/63/4/final), [NIST SP 800-53 Rev. 5 — Security and Privacy Controls](https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final)
- **Vérification et limite :** Les identités de charge de travail ont besoin d’un responsable, d’audiences et portées restreintes, d’identifiants renouvelables et d’un nettoyage en fin de vie.
- **Choix visuel :** Chaque charge de travail reçoit une identité et un jeton propres, sans compte humain partagé. Repères : `Service A → Jeton court → Service B`.

### CYB-019 — Gestion centralisée des secrets
- **Concept proposé :** Les clés, jetons et mots de passe applicatifs sont protégés, distribués et renouvelés sans être intégrés en clair au code ou aux journaux.
- **Référence(s) directe(s) :** [NIST SP 800-53 Rev. 5 — Security and Privacy Controls](https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final), [NIST SP 800-218 — Secure Software Development Framework v1.1 (Final)](https://csrc.nist.gov/pubs/sp/800/218/final)
- **Vérification et limite :** Un coffre de secrets facilite leur distribution et rotation, mais ne les protège pas d’une charge de travail autorisée déjà compromise.
- **Choix visuel :** Un coffre protège des secrets masqués et trace leur consultation. Repères : `Coffre → Secrets masqués → Audit`.

### CYB-020 — Revue périodique des accès
- **Concept proposé :** Les responsables vérifient que les droits restent nécessaires et retirent les autorisations devenues excessives ou obsolètes.
- **Référence(s) directe(s) :** [NIST SP 800-53 Rev. 5 — Security and Privacy Controls](https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final), [NIST SP 800-63-4 — Digital Identity Guidelines (2025)](https://csrc.nist.gov/pubs/sp/800/63/4/final)
- **Vérification et limite :** Une revue de droits n’est utile que si les responsables comprennent le contexte des rôles et peuvent révoquer rapidement les accès superflus.
- **Choix visuel :** Une revue d’accès coche les droits valides et met en évidence celui à retirer. Repères : `Confirmer → Révoquer → Tracer`.

## Frontières éditoriales et contrôle

Le domaine 003 Informatique conserve les bases de sécurité applicative et les concepts cryptographiques; le domaine 004 Réseaux conserve les protocoles, certificats et architecture de sécurité réseau. Ce domaine traite leur gouvernance et exploitation cyber, sans refaire les explications des principes ou protocoles.

Les 50 SVG passent la validation structurelle Atlas et l’audit automatisé strict de contraste à 390 px, taille minimale des libellés et rendu du relief à trois tons. Ces contrôles ne remplacent pas la revue humaine image par image du rendu pédagogique, ni l’analyse de conformité aux politiques ou lois locales.
