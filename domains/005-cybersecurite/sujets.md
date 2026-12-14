# Domaine 005 — Cybersécurité et protection des systèmes : catalogue de 50 sujets

**État :** catalogue de 50 sujets recherché et révisé; les références et limites pédagogiques sont documentées par sujet dans `../../docs/reports/DOMAIN-5-RESEARCH-BATCH-01.md` à `DOMAIN-5-RESEARCH-BATCH-05.md`. Les illustrations originales et métadonnées SVG/JSON sont produites dans `holograms/`. La validation Atlas et l’audit automatisé strict contraste/relief passent; la revue humaine image par image reste à finaliser.

**Frontières éditoriales :** ce domaine traite la gouvernance de la sécurité, les contrôles d’accès appliqués, l’ingénierie logicielle sécurisée, la protection des systèmes et la réponse aux incidents. Les bases de l’authentification, de l’autorisation, du moindre privilège et des primitives cryptographiques sont déjà couvertes dans le domaine 003; TLS, certificats, pare-feu réseau, segmentation et DDoS sont abordés dans le domaine 004. Ici, ces notions ne sont reprises que sous l’angle de leur mise en œuvre, de leur gestion ou de leur exploitation, sans refaire les mêmes explications protocolaires.

**Précaution :** les contrôles, obligations, métriques de risque et recommandations évoluent selon les versions des normes, la juridiction, le secteur et le contexte de déploiement. Les descriptions ci-dessous sont des propositions de portée, pas encore des conclusions de recherche ou des prescriptions de sécurité.

## Famille 1 — Gouvernance, risque et architecture

1. **CYB-001 — Confidentialité, intégrité et disponibilité** — Le modèle CIA présente trois objectifs de sécurité qui peuvent entrer en tension selon les besoins du système.
2. **CYB-002 — Inventaire des actifs** — Un inventaire associe systèmes, données, responsables et dépendances pour savoir ce qui doit être protégé.
3. **CYB-003 — Classification de l’information** — Une classification attribue des niveaux de sensibilité et guide les règles de traitement, d’accès et de conservation.
4. **CYB-004 — Menace, vulnérabilité et risque** — Une menace peut exploiter une vulnérabilité; le risque exprime les conséquences possibles dans un contexte donné.
5. **CYB-005 — Évaluation et traitement du risque** — L’évaluation estime les scénarios et leurs impacts, puis aide à choisir réduction, transfert, acceptation ou évitement du risque.
6. **CYB-006 — Modélisation des menaces** — Une équipe décrit les actifs, frontières de confiance, adversaires et scénarios d’abus afin de prioriser les mesures de sécurité.
7. **CYB-007 — Surface d’attaque** — La surface d’attaque regroupe les interfaces, privilèges et dépendances qu’un adversaire pourrait tenter d’exploiter.
8. **CYB-008 — Défense en profondeur** — Plusieurs contrôles complémentaires réduisent la dépendance à une unique barrière, sans garantir à eux seuls l’absence d’incident.
9. **CYB-009 — Sécurité dès la conception** — Les exigences, contrôles et hypothèses de sécurité sont intégrés dès la conception puis réévalués au fil du cycle de vie.
10. **CYB-010 — Risque lié aux fournisseurs** — L’évaluation d’un fournisseur examine les accès, dépendances, données et obligations partagées, puis prévoit une surveillance adaptée.

## Famille 2 — Identités et privilèges en pratique

11. **CYB-011 — Cycle de vie des identités** — La création, modification, suspension et suppression des identités doivent suivre les événements de travail et les responsabilités réelles.
12. **CYB-012 — Authentification multifacteur** — L’authentification multifacteur combine des facteurs distincts; plusieurs secrets du même type ne constituent pas nécessairement plusieurs facteurs.
13. **CYB-013 — Authentificateur résistant à l’hameçonnage** — Des mécanismes liés au contexte du site ou du service réduisent le risque de réutilisation d’un code volé, sans supprimer toutes les attaques.
14. **CYB-014 — Fédération d’identités et SSO** — La fédération permet à un service de s’appuyer sur une identité fournie par un autre domaine selon des règles de confiance explicites.
15. **CYB-015 — Modèles de contrôle d’accès** — RBAC associe des permissions à des rôles et ABAC évalue des attributs; leur adéquation dépend de la politique et de son administration.
16. **CYB-016 — Gestion des accès privilégiés (PAM)** — Les comptes à privilèges sont isolés, surveillés et administrés avec des contrôles renforcés et des sessions traçables.
17. **CYB-017 — Accès juste-à-temps** — Un privilège temporaire est accordé pour une tâche et une durée limitées, avec approbation et journalisation lorsque la politique l’exige.
18. **CYB-018 — Identités de service et de charge de travail** — Les services utilisent des identités dédiées, limitées et renouvelables plutôt que des comptes humains partagés.
19. **CYB-019 — Gestion centralisée des secrets** — Les clés, jetons et mots de passe applicatifs sont protégés, distribués et renouvelés sans être intégrés en clair au code ou aux journaux.
20. **CYB-020 — Revue périodique des accès** — Les responsables vérifient que les droits restent nécessaires et retirent les autorisations devenues excessives ou obsolètes.

## Famille 3 — Développement sécurisé et chaîne logicielle

21. **CYB-021 — Cycle de développement logiciel sécurisé** — Des activités de sécurité sont planifiées à la conception, au développement, aux tests, à la livraison et à la maintenance.
22. **CYB-022 — Exigences de sécurité et cas d’abus** — Les exigences décrivent les comportements sûrs attendus et les scénarios d’utilisation malveillante à prévenir ou détecter.
23. **CYB-023 — Revue de code orientée sécurité** — Une revue recherche les défauts exploitables et vérifie les hypothèses de confiance; elle complète, mais ne remplace pas, les tests.
24. **CYB-024 — Analyse statique de sécurité (SAST)** — L’analyse statique examine le code ou le bytecode sans exécuter le programme et peut produire des faux positifs ou manquer des défauts.
25. **CYB-025 — Analyse dynamique de sécurité (DAST)** — L’analyse dynamique teste une application en fonctionnement depuis des entrées observables; sa couverture dépend des scénarios exécutés.
26. **CYB-026 — Analyse des dépendances logicielles** — L’analyse de composition identifie des composants connus et leurs vulnérabilités, mais ne prouve ni l’exploitabilité ni l’absence de défauts.
27. **CYB-027 — Nomenclature des composants (SBOM)** — Une SBOM décrit des composants logiciels déclarés et leurs relations; sa fraîcheur et son exhaustivité dépendent du processus de génération.
28. **CYB-028 — Protection de la chaîne CI/CD** — Les identités, permissions, secrets et agents de construction sont protégés car une chaîne compromise peut produire des artefacts malveillants.
29. **CYB-029 — Signature et provenance des artefacts** — Les signatures et attestations peuvent aider à vérifier l’origine et l’intégrité d’un artefact si les clés et la chaîne de confiance sont gérées correctement.
30. **CYB-030 — Divulgation coordonnée de vulnérabilités** — Un processus de divulgation facilite le signalement, la coordination avec les mainteneurs et la publication d’informations exploitables au bon moment.

## Famille 4 — Protection des systèmes et des données

31. **CYB-031 — Gestion des vulnérabilités et correctifs** — Le cycle comprend découverte, priorisation, correction ou mesure compensatoire, vérification et suivi des exceptions.
32. **CYB-032 — Durcissement d’un système d’exploitation** — Le durcissement réduit les services, comptes et paramètres inutiles selon une base de configuration adaptée au rôle du système.
33. **CYB-033 — Détection et réponse sur les terminaux (EDR)** — Un EDR collecte des signaux d’activité et peut soutenir l’investigation ou la réponse; ses capacités dépendent du produit et de son déploiement.
34. **CYB-034 — Démarrage sécurisé et intégrité du micrologiciel** — Une chaîne de démarrage vérifie des éléments selon des clés et politiques de confiance; elle ne protège pas de toutes les compromissions après le démarrage.
35. **CYB-035 — Gestion de configuration et dérive** — La comparaison à une configuration approuvée révèle des changements inattendus, mais une base incorrecte peut automatiser un état non sûr.
36. **CYB-036 — Sécurité des conteneurs et de l’orchestration** — Images, privilèges, secrets, isolation et plan de contrôle demandent des mesures distinctes selon l’environnement.
37. **CYB-037 — Modèle de responsabilité partagée du cloud** — Le fournisseur et le client se répartissent des responsabilités qui varient selon le service, le contrat et la configuration.
38. **CYB-038 — Prévention des fuites de données** — Des règles peuvent détecter ou limiter des transferts sensibles, avec un risque de faux positifs et des enjeux de confidentialité.
39. **CYB-039 — Gestion du cycle de vie des clés** — Création, stockage, accès, rotation, sauvegarde, révocation et destruction des clés doivent être planifiés sur tout leur cycle de vie.
40. **CYB-040 — Sauvegardes isolées et immuables** — Des copies séparées et protégées contre la modification facilitent la reprise, à condition que restauration et intégrité soient testées.

## Famille 5 — Détection, réponse et résilience

41. **CYB-041 — Journalisation de sécurité** — Les journaux utiles à l’investigation nécessitent des événements pertinents, horodatage cohérent, protection contre l’altération et règles de conservation.
42. **CYB-042 — SIEM et corrélation d’événements** — Un SIEM centralise et corrèle des événements pour aider à détecter des scénarios, sans garantir leur détection automatique.
43. **CYB-043 — Ingénierie des règles de détection** — Une détection transforme une hypothèse de menace en signaux, seuils, contexte et procédure de triage mesurables.
44. **CYB-044 — Renseignement sur les menaces** — Les indicateurs et analyses de menace doivent être contextualisés, datés et évalués avant d’être utilisés comme décision de blocage.
45. **CYB-045 — Recherche proactive de menaces** — Le threat hunting teste des hypothèses dans les données disponibles pour rechercher des activités non détectées par les alertes existantes.
46. **CYB-046 — Hameçonnage et ingénierie sociale** — La prévention combine vérification des demandes, signalement simple et contrôles techniques; la sensibilisation seule ne suffit pas.
47. **CYB-047 — Défense contre les rançongiciels** — La réduction du risque combine prévention, limitation des privilèges, détection, sauvegardes testées et procédures de reprise.
48. **CYB-048 — Cycle de réponse aux incidents** — La préparation, détection, analyse, confinement, éradication et rétablissement sont coordonnés selon le plan et le contexte de l’organisation.
49. **CYB-049 — Investigation numérique et chaîne de conservation** — La collecte préserve l’intégrité, la provenance et la traçabilité des éléments selon les exigences légales et opérationnelles applicables.
50. **CYB-050 — Continuité, reprise et exercices** — Des objectifs de reprise et des exercices vérifient que les personnes, procédures et systèmes peuvent maintenir ou restaurer les activités essentielles.

## Contrôle éditorial et périmètre

Les références ci-dessus sont des cadres et guides à appliquer selon le contexte, pas des prescriptions universelles. Le domaine 003 conserve l’explication des concepts cryptographiques et fondamentaux de sécurité applicative; le domaine 004 conserve les protocoles, certificats, pare-feu, segmentation et l’architecture réseau. Le domaine 005 traite leur gouvernance, mise en œuvre, administration et réponse opérationnelle, sans réenseigner ces bases. Les sujets sont synthétisés et ne constituent ni audit, ni avis juridique, ni certification de conformité.

Les cinq rapports associés donnent les sources, statuts éditoriaux actuels des versions citées et une limite précise pour chaque sujet. Les versions NIST en projet sont signalées explicitement comme drafts et ne sont pas présentées comme finales. Voir `../../docs/reports/DOMAIN-5-RESEARCH-BATCH-01.md` à `DOMAIN-5-RESEARCH-BATCH-05.md`.
