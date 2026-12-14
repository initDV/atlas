# Domaine 005 — Cybersécurité et protection des systèmes : recherche du lot 03

**CYB-021 à CYB-030.** Revue factuelle initiale des propositions. Les scènes sont des schémas originaux, pas des preuves d’efficacité ni des reproductions de sources.

**Vérification de statut des publications : 11 décembre 2026.** Les références sont des points d’appui pédagogiques, pas des prescriptions universelles; vérifier les textes officiels et les règles applicables avant toute mise en œuvre.

## Références consultées

- [NIST SP 800-218 — Secure Software Development Framework v1.1 (Final)](https://csrc.nist.gov/pubs/sp/800/218/final)
- [NIST SP 800-218 Rev. 1 — SSDF v1.2 (Draft as of 2026)](https://csrc.nist.gov/pubs/sp/800/218/r1/ipd)
- [OWASP ASVS 5.0.0 — Application Security Verification Standard](https://asvs.owasp.org/)
- [OWASP Web Security Testing Guide — latest](https://owasp.org/www-project-web-security-testing-guide/latest/)
- [CISA — Secure by Design](https://www.cisa.gov/securebydesign)
- [NTIA — The Minimum Elements for a Software Bill of Materials](https://www.ntia.gov/report/2021/minimum-elements-software-bill-materials-sbom)
- [NIST SP 800-161 Rev. 1 Update 1 — Cybersecurity Supply Chain Risk Management](https://csrc.nist.gov/pubs/sp/800/161/r1/upd1/final)
- [CISA — Vulnerability Disclosure Policy Template](https://www.cisa.gov/vulnerability-disclosure-policy-template)

**Actualité et portée :** Statut vérifié le 11 décembre 2026 : la SP 800-218 v1.1 du NIST demeure la version finale de référence du SSDF; la révision 1 / SSDF v1.2 est toujours un projet initial soumis à commentaires (période close le 30 janvier 2026), pas un guide final. OWASP ASVS 5.0.0 est la version stable publiée en mai 2025.

## Fiches sujet par sujet

### CYB-021 — Cycle de développement logiciel sécurisé
- **Concept proposé :** Des activités de sécurité sont planifiées à la conception, au développement, aux tests, à la livraison et à la maintenance.
- **Référence(s) directe(s) :** [NIST SP 800-218 — Secure Software Development Framework v1.1 (Final)](https://csrc.nist.gov/pubs/sp/800/218/final), [OWASP ASVS 5.0.0 — Application Security Verification Standard](https://asvs.owasp.org/)
- **Vérification et limite :** Les pratiques SSDF complètent un cycle de développement; leur application et les preuves associées doivent être proportionnées au risque, pas traitées comme recette universelle.
- **Choix visuel :** Six jalons de développement intègrent des points de contrôle de sécurité. Repères : `Concevoir → Sécuriser → Livrer`.

### CYB-022 — Exigences de sécurité et cas d’abus
- **Concept proposé :** Les exigences décrivent les comportements sûrs attendus et les scénarios d’utilisation malveillante à prévenir ou détecter.
- **Référence(s) directe(s) :** [NIST SP 800-218 — Secure Software Development Framework v1.1 (Final)](https://csrc.nist.gov/pubs/sp/800/218/final), [OWASP ASVS 5.0.0 — Application Security Verification Standard](https://asvs.owasp.org/)
- **Vérification et limite :** Les cas d’abus complètent les exigences fonctionnelles; ils ne remplacent ni l’analyse de menace de l’architecture ni la recherche auprès des utilisateurs.
- **Choix visuel :** Le parcours nominal et son embranchement malveillant aboutissent à des contrôles différents. Repères : `Usage prévu → Cas d’abus → Contrôle`.

### CYB-023 — Revue de code orientée sécurité
- **Concept proposé :** Une revue recherche les défauts exploitables et vérifie les hypothèses de confiance; elle complète, mais ne remplace pas, les tests.
- **Référence(s) directe(s) :** [OWASP ASVS 5.0.0 — Application Security Verification Standard](https://asvs.owasp.org/), [OWASP Web Security Testing Guide — latest](https://owasp.org/www-project-web-security-testing-guide/latest/)
- **Vérification et limite :** La revue de code peut repérer des défauts de logique et de conception, mais dépend du contexte des réviseurs et ne prouve pas l’absence de vulnérabilités.
- **Choix visuel :** Un commentaire de pair est ancré sur une modification précise du code. Repères : `Code → Relecture → Commentaire`.

### CYB-024 — Analyse statique de sécurité (SAST)
- **Concept proposé :** L’analyse statique examine le code ou le bytecode sans exécuter le programme et peut produire des faux positifs ou manquer des défauts.
- **Référence(s) directe(s) :** [OWASP Web Security Testing Guide — latest](https://owasp.org/www-project-web-security-testing-guide/latest/), [OWASP ASVS 5.0.0 — Application Security Verification Standard](https://asvs.owasp.org/)
- **Vérification et limite :** Les résultats SAST peuvent comporter des faux positifs ou des faux négatifs; une validation et un triage fondé sur le risque sont nécessaires.
- **Choix visuel :** Un faisceau de scan parcourt le texte source sans exécuter l’application. Repères : `Source → Analyse statique → Constat`.

### CYB-025 — Analyse dynamique de sécurité (DAST)
- **Concept proposé :** L’analyse dynamique teste une application en fonctionnement depuis des entrées observables; sa couverture dépend des scénarios exécutés.
- **Référence(s) directe(s) :** [OWASP Web Security Testing Guide — latest](https://owasp.org/www-project-web-security-testing-guide/latest/), [OWASP ASVS 5.0.0 — Application Security Verification Standard](https://asvs.owasp.org/)
- **Vérification et limite :** Le DAST observe le comportement accessible d’une application en fonctionnement; il peut manquer des routes non testées, défauts logiques ou états inaccessibles.
- **Choix visuel :** Des requêtes de test entrent dans une application en fonctionnement et produisent des réponses observables. Repères : `Requête → Application active → Réponse`.

### CYB-026 — Analyse des dépendances logicielles
- **Concept proposé :** L’analyse de composition identifie des composants connus et leurs vulnérabilités, mais ne prouve ni l’exploitabilité ni l’absence de défauts.
- **Référence(s) directe(s) :** [NIST SP 800-218 — Secure Software Development Framework v1.1 (Final)](https://csrc.nist.gov/pubs/sp/800/218/final), [CISA — Known Exploited Vulnerabilities Catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog)
- **Vérification et limite :** L’analyse de composition repère des composants connus; l’exploitabilité, l’accessibilité du code, la configuration et la correction doivent être évaluées séparément.
- **Choix visuel :** Le graphe distingue une dépendance vulnérable des autres composants. Repères : `Paquets → Dépendances → CVE connue`.

### CYB-027 — Nomenclature des composants (SBOM)
- **Concept proposé :** Une SBOM décrit des composants logiciels déclarés et leurs relations; sa fraîcheur et son exhaustivité dépendent du processus de génération.
- **Référence(s) directe(s) :** [NTIA — The Minimum Elements for a Software Bill of Materials](https://www.ntia.gov/report/2021/minimum-elements-software-bill-materials-sbom), [NIST SP 800-218 — Secure Software Development Framework v1.1 (Final)](https://csrc.nist.gov/pubs/sp/800/218/final)
- **Vérification et limite :** Une SBOM décrit des composants déclarés, pas leur innocuité; exhaustivité, format, provenance et fréquence d’actualisation comptent.
- **Choix visuel :** Une nomenclature relie les composants et leurs versions dans un document, sans attester leur sûreté. Repères : `Composants → Versions → Manifeste`.

### CYB-028 — Protection de la chaîne CI/CD
- **Concept proposé :** Les identités, permissions, secrets et agents de construction sont protégés car une chaîne compromise peut produire des artefacts malveillants.
- **Référence(s) directe(s) :** [NIST SP 800-218 — Secure Software Development Framework v1.1 (Final)](https://csrc.nist.gov/pubs/sp/800/218/final), [CISA — Secure by Design](https://www.cisa.gov/securebydesign)
- **Vérification et limite :** Protéger les identités du pipeline, agents de construction, entrées et sorties; séparer les étapes et appliquer le moindre privilège limite la propagation d’une compromission.
- **Choix visuel :** Les étapes CI/CD passent par des barrières d’identité et de livraison distinctes. Repères : `Construire → Garde-fous → Déployer`.

### CYB-029 — Signature et provenance des artefacts
- **Concept proposé :** Les signatures et attestations peuvent aider à vérifier l’origine et l’intégrité d’un artefact si les clés et la chaîne de confiance sont gérées correctement.
- **Référence(s) directe(s) :** [NIST SP 800-218 — Secure Software Development Framework v1.1 (Final)](https://csrc.nist.gov/pubs/sp/800/218/final), [CISA — Secure by Design](https://www.cisa.gov/securebydesign)
- **Vérification et limite :** Une signature valide prouve que la clé correspondante a signé des octets, pas que le logiciel est inoffensif; la provenance et la confiance dans la clé comptent.
- **Choix visuel :** Un artefact scellé est relié à sa provenance et à une vérification de signature. Repères : `Artefact → Signature → Provenance`.

### CYB-030 — Divulgation coordonnée de vulnérabilités
- **Concept proposé :** Un processus de divulgation facilite le signalement, la coordination avec les mainteneurs et la publication d’informations exploitables au bon moment.
- **Référence(s) directe(s) :** [CISA — Vulnerability Disclosure Policy Template](https://www.cisa.gov/vulnerability-disclosure-policy-template), [NIST SP 800-218 — Secure Software Development Framework v1.1 (Final)](https://csrc.nist.gov/pubs/sp/800/218/final)
- **Vérification et limite :** Les délais de divulgation, protections juridiques, coordination et publication dépendent du droit et des règles du programme; aucun calendrier universel ne doit être promis.
- **Choix visuel :** Un signalement reste coordonné et confidentiel pendant que le mainteneur prépare un correctif. Repères : `Chercheur → Coordination → Correctif`.

## Frontières éditoriales et contrôle

Le domaine 003 Informatique conserve les bases de sécurité applicative et les concepts cryptographiques; le domaine 004 Réseaux conserve les protocoles, certificats et architecture de sécurité réseau. Ce domaine traite leur gouvernance et exploitation cyber, sans refaire les explications des principes ou protocoles.

Les 50 SVG passent la validation structurelle Atlas et l’audit automatisé strict de contraste à 390 px, taille minimale des libellés et rendu du relief à trois tons. Ces contrôles ne remplacent pas la revue humaine image par image du rendu pédagogique, ni l’analyse de conformité aux politiques ou lois locales.
