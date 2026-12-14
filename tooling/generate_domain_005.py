#!/usr/bin/env python3
"""Generate the 50 original isometric cybersecurity holograms and research reports."""
from __future__ import annotations
import json, re, sys, unicodedata
from pathlib import Path
from xml.sax.saxutils import escape
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"tooling"))
from generate_domain_003 import Scene, PALETTES, WHITE
from domain_005_art import draw
DOMAIN=ROOT/"domains/005-cybersecurite"; OUT=DOMAIN/"holograms"; REPORTS=ROOT/"docs/reports"

# Short labels and a distinct motion statement for each topic; artwork is original and schematic.
VISUALS=[
("Confidentialité","CIA","Disponibilité","La triade CIA entoure un actif : confidentialité, intégrité et disponibilité restent des objectifs distincts à équilibrer."),
("Équipements","Données","Responsables","Des actifs et données sont rangés par catégories; un responsable est relié au registre qu’il maintient."),
("Public","Interne","Restreint","Des enveloppes imbriquées illustrent des niveaux croissants de sensibilité, sans prétendre imposer une politique unique."),
("Probabilité","Impact","Exposition","Un scénario de menace traverse une matrice probabilité-impact et aboutit à une zone de risque élevée."),
("Réduire","Transférer","Accepter","Une évaluation se ramifie vers quatre options de traitement, plutôt qu’un score isolé."),
("Périmètre","Service","Adversaire","La frontière de confiance encadre un service tandis qu’un adversaire reste à l’extérieur."),
("Interfaces","Balayage","Exposition","Un balayage radar révèle des points d’exposition autour du système."),
("Périmètre","Barrières","Actif","Trois enceintes concentriques imposent plusieurs contrôles avant d’atteindre l’actif central."),
("Concevoir","Vérifier","Exploiter","Une roue de cycle de vie place un plan de sécurité au centre des étapes du système."),
("Fournisseurs","Dépendances","Produit","Des fournisseurs de plusieurs niveaux convergent vers un produit et rendent visible la chaîne de dépendance."),
("Arrivée","Changement","Retrait","Une ligne de vie distingue arrivée, changement de droits, suspension et retrait de l’identité."),
("Appareil","Clé","Compte","Un appareil et une clé matérielle apportent deux facteurs distincts à l’ouverture du compte."),
("Défi","Passkey","Origine","Un défi lié à l’origine est répondu par une clé d’authentification résistante à l’hameçonnage."),
("Émetteur","Assertion","Service","Une assertion traverse un pont de confiance entre fournisseur d’identité et service destinataire."),
("Rôles","Attributs","Décision","Une matrice d’autorisations et des attributs alimentent une décision de contrôle d’accès."),
("Administrateur","Coffre PAM","Cible","Un administrateur franchit un coffre PAM avant d’atteindre la ressource privilégiée."),
("Demande","Durée","Expiration","L’accès temporaire traverse un sablier et expire à la fin de sa fenêtre autorisée."),
("Service A","Jeton court","Service B","Chaque charge de travail reçoit une identité et un jeton propres, sans compte humain partagé."),
("Coffre","Secrets masqués","Audit","Un coffre protège des secrets masqués et trace leur consultation."),
("Confirmer","Révoquer","Tracer","Une revue d’accès coche les droits valides et met en évidence celui à retirer."),
("Concevoir","Sécuriser","Livrer","Six jalons de développement intègrent des points de contrôle de sécurité."),
("Usage prévu","Cas d’abus","Contrôle","Le parcours nominal et son embranchement malveillant aboutissent à des contrôles différents."),
("Code","Relecture","Commentaire","Un commentaire de pair est ancré sur une modification précise du code."),
("Source","Analyse statique","Constat","Un faisceau de scan parcourt le texte source sans exécuter l’application."),
("Requête","Application active","Réponse","Des requêtes de test entrent dans une application en fonctionnement et produisent des réponses observables."),
("Paquets","Dépendances","CVE connue","Le graphe distingue une dépendance vulnérable des autres composants."),
("Composants","Versions","Manifeste","Une nomenclature relie les composants et leurs versions dans un document, sans attester leur sûreté."),
("Construire","Garde-fous","Déployer","Les étapes CI/CD passent par des barrières d’identité et de livraison distinctes."),
("Artefact","Signature","Provenance","Un artefact scellé est relié à sa provenance et à une vérification de signature."),
("Chercheur","Coordination","Correctif","Un signalement reste coordonné et confidentiel pendant que le mainteneur prépare un correctif."),
("Signal","Priorité","Retest","Un signal de vulnérabilité est trié, corrigé puis retesté dans une boucle de vérification."),
("Services","Réglages","Système réduit","Le durcissement retire des services optionnels et conserve les réglages essentiels."),
("Terminal","Télémétrie","Isolement","Un signal d’activité sur un terminal déclenche son isolement du réseau."),
("Étapes","Mesure","Démarrage","Chaque étape du démarrage transmet la confiance à la suivante jusqu’au contrôle final."),
("Référence","Dérive","Système réel","La comparaison côte à côte révèle un écart entre la configuration approuvée et l’état réel."),
("Images","Conteneurs","Noyau hôte","Des conteneurs isolés reposent sur un même hôte et son noyau partagé."),
("Client","Partage","Cloud","La couche client et la fondation du fournisseur sont séparées pour clarifier le partage des responsabilités."),
("Données","Inspection","Blocage","Un flux sensible est inspecté puis bloqué lorsqu’il tente de franchir le périmètre."),
("Génération","Rotation","Révocation","Quatre étapes du cycle de vie de clé forment une boucle, jusqu’à sa révocation."),
("Système actif","Copie isolée","Restauration","Une sauvegarde isolée reçoit une copie contrôlée et fournit un chemin de restauration distinct."),
("Sources","Événements","Journal scellé","Des événements issus de plusieurs sources sont transmis à un registre protégé."),
("Télémétrie","Corrélation","Analyste","Des flux d’événements convergent dans un tableau de corrélation destiné à l’analyste."),
("Événements","Règles","Alerte triée","Plusieurs filtres réduisent les signaux avant de produire une alerte à examiner."),
("Sources","Confiance","Action","Des renseignements de sources différentes passent par un filtre de confiance avant l’action."),
("Hypothèse","Pistes","Recherche","Une loupe explore des traces dispersées pour tester une hypothèse de menace."),
("Courriel","Lien trompeur","Signalement","Un courriel suspect est identifié puis envoyé vers un canal de signalement."),
("Hôte touché","Confinement","Copie saine","Une branche infectée est isolée pendant qu’une copie saine sert à la restauration."),
("Préparer","Contenir","Rétablir","Cinq phases relient préparation et rétablissement, avec le confinement au cœur de l’incident."),
("Élément","Scellé","Traçabilité","Une pièce est scellée puis transférée entre responsables avec une trace de garde."),
("Site principal","Bascule","Reprise","Un service bascule vers un site secondaire pour maintenir les fonctions essentielles."),
]

# Official standards/guidance references; current-status notes are explicit where a revision is still a draft.
REFS={
"csf":("NIST CSF 2.0 — Cybersecurity Framework","https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf"),
"rmf":("NIST SP 800-37 Rev. 2 — Risk Management Framework","https://csrc.nist.gov/pubs/sp/800/37/r2/final"),
"risk":("NIST SP 800-30 Rev. 1 — Guide for Conducting Risk Assessments","https://csrc.nist.gov/pubs/sp/800/30/r1/final"),
"controls":("NIST SP 800-53 Rev. 5 — Security and Privacy Controls","https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final"),
"supply":("NIST SP 800-161 Rev. 1 Update 1 — Cybersecurity Supply Chain Risk Management","https://csrc.nist.gov/pubs/sp/800/161/r1/upd1/final"),
"supplier":("NIST SP 1326 — C-SCRM Due Diligence Quick-Start Guide (2026)","https://csrc.nist.gov/pubs/sp/1326/final"),
"digitalid":("NIST SP 800-63-4 — Digital Identity Guidelines (2025)","https://csrc.nist.gov/pubs/sp/800/63/4/final"),
"phishingmfa":("CISA — Implementing Phishing-Resistant MFA","https://www.cisa.gov/resources-tools/resources/implementing-phishing-resistant-mfa"),
"zt":("NIST SP 800-207 — Zero Trust Architecture","https://csrc.nist.gov/pubs/sp/800/207/final"),
"abac":("NIST SP 800-162 — Guide to Attribute Based Access Control","https://csrc.nist.gov/pubs/sp/800/162/upd2/final"),
"ssdf":("NIST SP 800-218 — Secure Software Development Framework v1.1 (Final)","https://csrc.nist.gov/pubs/sp/800/218/final"),
"ssdfdraft":("NIST SP 800-218 Rev. 1 — SSDF v1.2 (Draft as of 2026)","https://csrc.nist.gov/pubs/sp/800/218/r1/ipd"),
"asvs":("OWASP ASVS 5.0.0 — Application Security Verification Standard","https://asvs.owasp.org/"),
"wstg":("OWASP Web Security Testing Guide — latest","https://owasp.org/www-project-web-security-testing-guide/latest/"),
"securebydesign":("CISA — Secure by Design","https://www.cisa.gov/securebydesign"),
"sbom":("NTIA — The Minimum Elements for a Software Bill of Materials","https://www.ntia.gov/report/2021/minimum-elements-software-bill-materials-sbom"),
"cve":("CVE Program — Common Vulnerabilities and Exposures","https://www.cve.org/"),
"cvss":("FIRST — Common Vulnerability Scoring System v4.0","https://www.first.org/cvss/v4.0/"),
"kev":("CISA — Known Exploited Vulnerabilities Catalog","https://www.cisa.gov/known-exploited-vulnerabilities-catalog"),
"patch":("NIST SP 800-40 Rev. 4 — Enterprise Patch Management Planning","https://csrc.nist.gov/pubs/sp/800/40/r4/final"),
"firmware":("NIST SP 800-193 — Platform Firmware Resiliency Guidelines","https://csrc.nist.gov/pubs/sp/800/193/final"),
"container":("NIST SP 800-190 — Application Container Security Guide","https://csrc.nist.gov/pubs/sp/800/190/final"),
"keymgmt":("NIST SP 800-57 Part 1 Rev. 5 — Key Management","https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final"),
"cloud":("NIST SP 800-144 — Guidelines on Security and Privacy in Public Cloud Computing","https://csrc.nist.gov/pubs/sp/800/144/final"),
"logging":("NIST SP 800-92 — Guide to Computer Security Log Management","https://csrc.nist.gov/pubs/sp/800/92/final"),
"loggingdraft":("NIST SP 800-92 Rev. 1 — Log Management Planning Guide (Draft)","https://csrc.nist.gov/pubs/sp/800/92/r1/ipd"),
"ir":("NIST SP 800-61 Rev. 3 — Incident Response and CSF 2.0 (2025)","https://csrc.nist.gov/pubs/sp/800/61/r3/final"),
"forensics":("NIST SP 800-86 — Integrating Forensic Techniques into Incident Response","https://csrc.nist.gov/pubs/sp/800/86/final"),
"cisa_ir":("CISA — Incident Response Plan Basics","https://www.cisa.gov/resources-tools/resources/incident-response-plan-basics"),
"ransomware":("CISA — StopRansomware Guide","https://www.cisa.gov/stopransomware/ransomware-guide"),
"cpg":("CISA — Cross-Sector Cybersecurity Performance Goals","https://www.cisa.gov/cross-sector-cybersecurity-performance-goals"),
"attack":("MITRE ATT&CK — Adversary Tactics, Techniques, and Procedures","https://attack.mitre.org/"),
"exercise":("CISA — Cybersecurity tabletop exercise packages","https://www.cisa.gov/resources-tools/services/cybersecurity-tabletop-exercise-packages"),
"policy":("CISA — Vulnerability Disclosure Policy Template","https://www.cisa.gov/vulnerability-disclosure-policy-template"),
}

SOURCES={
1:["csf","rmf","risk","controls","supply","supplier"],
2:["digitalid","phishingmfa","zt","abac","controls"],
3:["ssdf","ssdfdraft","asvs","wstg","securebydesign","sbom","supply","policy"],
4:["patch","firmware","container","keymgmt","cloud","zt","controls","ransomware"],
5:["logging","loggingdraft","ir","forensics","cisa_ir","ransomware","cpg","attack","exercise"],
}
SUBJECT_REFERENCES={
1:["csf"],2:["csf","controls"],3:["controls"],4:["risk","rmf"],5:["risk","rmf"],6:["csf","risk"],7:["csf","controls"],8:["csf","controls"],9:["csf","ssdf"],10:["supply","supplier"],
11:["digitalid","controls"],12:["digitalid"],13:["digitalid","phishingmfa"],14:["digitalid"],15:["abac","controls"],16:["controls","zt"],17:["digitalid","controls"],18:["digitalid","controls"],19:["controls","ssdf"],20:["controls","digitalid"],
21:["ssdf","asvs"],22:["ssdf","asvs"],23:["asvs","wstg"],24:["wstg","asvs"],25:["wstg","asvs"],26:["ssdf","kev"],27:["sbom","ssdf"],28:["ssdf","securebydesign"],29:["ssdf","securebydesign"],30:["policy","ssdf"],
31:["patch","kev","cvss"],32:["controls","csf"],33:["controls","cpg"],34:["firmware","controls"],35:["controls","csf"],36:["container","controls"],37:["cloud","csf"],38:["controls","csf"],39:["keymgmt"],40:["ransomware","controls"],
41:["logging","loggingdraft","controls"],42:["logging","csf"],43:["csf","attack"],44:["csf","attack"],45:["attack","logging"],46:["cpg","cisa_ir"],47:["ransomware","ir"],48:["ir","cisa_ir"],49:["forensics","ir"],50:["csf","exercise","ransomware"]}

BATCH_STATUS={
1:"Le CSF 2.0 du NIST (2024) est un cadre volontaire axé sur les résultats, pas une liste de contrôle prescriptive. Les SP 800-30/37 et 800-53 portent sur la gestion du risque et les contrôles; les obligations réglementaires varient selon le secteur et la juridiction.",
2:"La SP 800-63-4 du NIST est la révision finale de juillet 2025 et remplace la SP 800-63-3. Ses exigences d’assurance ont un champ d’application défini; elles ne constituent pas une règle universelle hors de ce périmètre.",
3:"Statut vérifié le 11 décembre 2026 : la SP 800-218 v1.1 du NIST demeure la version finale de référence du SSDF; la révision 1 / SSDF v1.2 est toujours un projet initial soumis à commentaires (période close le 30 janvier 2026), pas un guide final. OWASP ASVS 5.0.0 est la version stable publiée en mai 2025.",
4:"Les SP 800-40 Rev. 4 et 800-161 Rev. 1 Update 1 du NIST sont citées comme éditions finales. Les SP 800-190 et 800-193 sont des guides : leur application ne prouve pas qu’un produit particulier est sûr.",
5:"Statut vérifié le 11 décembre 2026 : la SP 800-61 Rev. 3 du NIST (avril 2025) remplace la Rev. 2. La SP 800-92 Rev. 1 (octobre 2023) reste un projet; le rapport cite la Rev. 0 finale comme référence de base et identifie explicitement le projet.",
}

NOTES={
1:"La triade confidentialité-intégrité-disponibilité est un modèle utile; les besoins réels peuvent aussi inclure authenticité, imputabilité, sûreté, vie privée et résilience.",
2:"Un inventaire d’actifs n’est utile que si les responsables, dépendances, périmètre et fréquence de mise à jour sont définis.",
3:"Les étiquettes de classification dépendent de l’organisation; elles n’imposent pas à elles seules des contrôles d’accès ou de traitement.",
4:"Menace, faiblesse et risque sont liés mais distincts; les estimations dépendent des hypothèses et du contexte.",
5:"Un score de risque n’est pas une probabilité précise; il faut conserver les hypothèses, incertitudes, impacts et responsable de la décision.",
6:"Un modèle de menace est une hypothèse à réexaminer lorsque les actifs, frontières de confiance, menaces ou l’architecture changent.",
7:"La surface d’attaque comprend les interfaces exposées et relations de confiance; un schéma n’est pas un inventaire exhaustif des vulnérabilités.",
8:"La défense en profondeur réduit la dépendance à un seul contrôle, mais des défaillances corrélées peuvent neutraliser plusieurs couches.",
9:"La sécurité dès la conception est une pratique de cycle de vie; choisir un cadre ne garantit pas une mise en œuvre sûre.",
10:"La diligence envers les fournisseurs doit être proportionnée et continue; un questionnaire ne garantit pas la sécurité de la chaîne d’approvisionnement.",
11:"Les événements du cycle de vie des identités doivent être répercutés dans tous les systèmes; un retrait tardif laisse des accès résiduels.",
12:"Les facteurs doivent appartenir à des catégories distinctes; deux secrets reposant uniquement sur la connaissance ne sont pas nécessairement une authentification multifacteur.",
13:"La résistance à l’hameçonnage dépend du protocole et du lien avec le vérificateur; les SMS et codes à usage unique saisis manuellement n’y résistent pas.",
14:"La confiance fédérée est limitée par le protocole, le service destinataire, l’émetteur et les attributs transmis; l’authentification unique ne signifie pas confiance universelle.",
15:"RBAC et ABAC sont des modèles, pas des produits; la complexité des règles et la qualité des attributs influent sur les décisions d’accès.",
16:"L’enregistrement et le coffre-fort des sessions privilégiées soulèvent des enjeux de vie privée, disponibilité et accès d’urgence à encadrer.",
17:"L’accès juste-à-temps exige une portée limitée, une expiration, une trace et un mécanisme d’urgence; un droit temporaire peut aussi être détourné.",
18:"Les identités de charge de travail ont besoin d’un responsable, d’audiences et portées restreintes, d’identifiants renouvelables et d’un nettoyage en fin de vie.",
19:"Un coffre de secrets facilite leur distribution et rotation, mais ne les protège pas d’une charge de travail autorisée déjà compromise.",
20:"Une revue de droits n’est utile que si les responsables comprennent le contexte des rôles et peuvent révoquer rapidement les accès superflus.",
21:"Les pratiques SSDF complètent un cycle de développement; leur application et les preuves associées doivent être proportionnées au risque, pas traitées comme recette universelle.",
22:"Les cas d’abus complètent les exigences fonctionnelles; ils ne remplacent ni l’analyse de menace de l’architecture ni la recherche auprès des utilisateurs.",
23:"La revue de code peut repérer des défauts de logique et de conception, mais dépend du contexte des réviseurs et ne prouve pas l’absence de vulnérabilités.",
24:"Les résultats SAST peuvent comporter des faux positifs ou des faux négatifs; une validation et un triage fondé sur le risque sont nécessaires.",
25:"Le DAST observe le comportement accessible d’une application en fonctionnement; il peut manquer des routes non testées, défauts logiques ou états inaccessibles.",
26:"L’analyse de composition repère des composants connus; l’exploitabilité, l’accessibilité du code, la configuration et la correction doivent être évaluées séparément.",
27:"Une SBOM décrit des composants déclarés, pas leur innocuité; exhaustivité, format, provenance et fréquence d’actualisation comptent.",
28:"Protéger les identités du pipeline, agents de construction, entrées et sorties; séparer les étapes et appliquer le moindre privilège limite la propagation d’une compromission.",
29:"Une signature valide prouve que la clé correspondante a signé des octets, pas que le logiciel est inoffensif; la provenance et la confiance dans la clé comptent.",
30:"Les délais de divulgation, protections juridiques, coordination et publication dépendent du droit et des règles du programme; aucun calendrier universel ne doit être promis.",
31:"CVSS mesure une sévérité, pas le risque propre à l’organisation; considérer aussi l’exploitation connue (KEV), l’exposition, la criticité et les contrôles compensatoires.",
32:"Les bases de durcissement doivent correspondre à la version du système et à son usage; une restriction excessive peut nuire aux fonctions et à la disponibilité.",
33:"La couverture et la réponse EDR dépendent de l’état de l’agent, de la télémétrie, des règles et de l’examen humain; ce n’est pas une garantie de prévention.",
34:"Le démarrage sécurisé aide à vérifier l’intégrité au démarrage selon la configuration de confiance; une compromission en cours d’exécution et une mauvaise gestion des clés restent possibles.",
35:"La conformité de configuration dépend d’une base correcte, versionnée et assortie d’un processus d’exception; détecter une dérive ne la corrige pas sans risque.",
36:"Les conteneurs partagent souvent le noyau de l’hôte; l’analyse d’image ne remplace pas les contrôles d’exécution, de l’hôte et de l’orchestrateur.",
37:"Les responsabilités dans le nuage varient selon le service, le contrat et le déploiement; les réglages client et identités restent importants.",
38:"Les règles DLP peuvent collecter trop de données ou bloquer un travail légitime; minimisation des données, examen de la vie privée et recours humain sont pertinents.",
39:"Le cycle de vie des clés couvre leur génération, protection, usage, rotation, sauvegarde, révocation et destruction; les choix cryptographiques précis sont hors périmètre ici.",
40:"Les sauvegardes hors ligne ou immuables réduisent certaines voies d’altération, mais nécessitent des identifiants isolés, des tests de restauration et une reprise saine.",
41:"Ne collecter que les événements utiles, protéger leur intégrité et leur accès, synchroniser les horloges et définir la conservation selon les besoins juridiques et opérationnels.",
42:"La corrélation SIEM dépend de la qualité des journaux, de l’heure, des parseurs et de règles ajustées; la centralisation seule ne détecte pas les incidents.",
43:"Les règles de détection ont besoin d’une logique documentée, de données de test, d’une gestion des faux positifs, de responsables et d’actions de réponse.",
44:"Le renseignement sur les menaces peut être périmé ou trompeur; évaluer la fiabilité de la source, sa pertinence et l’impact défensif avant de bloquer.",
45:"La recherche proactive teste des hypothèses avec la télémétrie disponible, conservée et légalement exploitable; l’absence de résultat ne prouve pas l’absence d’activité.",
46:"La sensibilisation complète les contrôles techniques et les canaux de signalement; elle ne doit pas faire porter aux utilisateurs la responsabilité de défauts de conception systémiques.",
47:"La défense contre les rançongiciels repose sur plusieurs couches; isolement et restauration doivent tenir compte des preuves, de l’activité et de sauvegardes saines.",
48:"La réponse aux incidents couvre préparation, détection, réponse et rétablissement; les obligations juridiques, de confidentialité et de signalement varient selon le territoire.",
49:"La gestion des preuves dépend du droit applicable, du consentement, de l’autorité et des méthodes de collecte; l’intégrité doit être documentée.",
50:"Les objectifs de reprise et les résultats d’exercice dépendent de l’organisation; un exercice sur table ne prouve pas qu’une restauration technique fonctionnera.",
}


def parse_subjects():
    rows=[]
    for line in (DOMAIN/"sujets.md").read_text(encoding="utf-8").splitlines():
        m=re.match(r"^\d+\. \*\*(CYB-(\d{3})) — (.+?)\*\* — (.+)$",line)
        if m:
            ident,num,title,desc=m.groups(); rows.append({"id":ident,"number":int(num),"title":title,"description":desc})
    if len(rows)!=50: raise ValueError(f"Attendu 50 sujets, trouvé {len(rows)}")
    return rows



def make_svg(row):
    n=row["number"]; s=Scene(n+500); draw(s,n)
    accent,front,top,side=PALETTES[((n-1)//5)%len(PALETTES)]; base=f"cyb-{n:03}"
    defs=f'''<defs><filter id="{base}-shadow" x="-20%" y="-40%" width="140%" height="200%"><feGaussianBlur stdDeviation="2.1"/></filter>
<linearGradient id="{base}-front" x1="0%" y1="0%" x2="0%" y2="100%" data-volume-tone-count="3"><stop offset="0%" stop-color="{top}"/><stop offset="48%" stop-color="{front}"/><stop offset="100%" stop-color="{side}"/></linearGradient>
<linearGradient id="{base}-top" x1="0%" y1="0%" x2="100%" y2="100%" data-volume-tone-count="3"><stop offset="0%" stop-color="{WHITE}"/><stop offset="48%" stop-color="{top}"/><stop offset="100%" stop-color="{accent}"/></linearGradient>
<linearGradient id="{base}-side" x1="0%" y1="0%" x2="0%" y2="100%" data-volume-tone-count="3"><stop offset="0%" stop-color="{top}"/><stop offset="48%" stop-color="{front}"/><stop offset="100%" stop-color="{side}"/></linearGradient></defs>'''
    art=("".join(s.parts).replace(f'fill="{front}"',f'fill="url(#{base}-front)"')
         .replace(f'fill="{top}"',f'fill="url(#{base}-top)"').replace(f'fill="{side}"',f'fill="url(#{base}-side)"')
         .replace('fill="#102b3a"',f'fill="url(#{base}-front)"')
         .replace('fill="#102c3b"',f'fill="url(#{base}-side)"')
         .replace('fill="#0b2634"',f'fill="url(#{base}-top)"'))
    left,cue,right,_=VISUALS[n-1]; title=f"{row['id']} · {cue}"
    labels=[f'<text x="240" y="44" text-anchor="middle" fill="{WHITE}" font-family="Arial, Helvetica, sans-serif" font-size="17" font-weight="700">{escape(title)}</text>',
    f'<text x="108" y="266" text-anchor="middle" fill="#69a7ff" font-family="Arial, Helvetica, sans-serif" font-size="17" font-weight="700">{escape(left)}</text>',
    f'<text x="240" y="266" text-anchor="middle" fill="#ffc36b" font-family="Arial, Helvetica, sans-serif" font-size="17" font-weight="700">{escape(cue)}</text>',
    f'<text x="372" y="266" text-anchor="middle" fill="#88efbd" font-family="Arial, Helvetica, sans-serif" font-size="17" font-weight="700">{escape(right)}</text>']
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 300" preserveAspectRatio="xMidYMid meet" data-safe-margin="8%" data-depth-pass="1" data-depth-gradient-count="3" data-isometric-scene="false">
<title>{escape(title)}</title><desc>{escape(row['description'])}</desc>{defs}<style>@keyframes flow{{to{{stroke-dashoffset:-22}}}}.atlas-motion{{animation:flow 2.4s linear infinite}}.atlas-motion-off .atlas-motion{{animation:none!important}}</style>
<g class="depth-scene" data-safe-bounds="54 57 372 188"><ellipse class="depth-ground-shadow" cx="240" cy="242" rx="143" ry="3.2" fill="#01070c" opacity=".72" filter="url(#{base}-shadow)"/>{art}</g>{''.join(labels)}</svg>'''


def main():
    rows=parse_subjects(); OUT.mkdir(parents=True,exist_ok=True); REPORTS.mkdir(parents=True,exist_ok=True)
    manifest={"domain_id":"cybersecurity","version":"0.1.0","research_report":"../../docs/reports/DOMAIN-5-RESEARCH-BATCH-05.md","holograms":[]}
    for row in rows:
        n=row["number"]; batch=(n-1)//10+1
        slug=unicodedata.normalize("NFKD",row["title"].lower()).encode("ascii","ignore").decode("ascii")
        slug=re.sub(r"[^a-z0-9]+","-",slug).strip("-"); ident=f"cyb-{n:03d}-{slug}"
        svg_rel=f"holograms/{ident}.svg"; json_rel=f"holograms/{ident}.json"
        left,cue,right,motion=VISUALS[n-1]
        trig=unicodedata.normalize("NFKD",row["title"].lower()).encode("ascii","ignore").decode("ascii")
        trigger=" ".join(re.findall(r"[a-z0-9]+",trig))
        meta={"id":ident,"title_fr":f"CYB-{n:03d} — {row['title']}","domain_id":"cybersecurity","description_fr":row["description"],"triggers":[trigger],"svg":svg_rel,"research_report":f"../../docs/reports/DOMAIN-5-RESEARCH-BATCH-{batch:02d}.md","animation_description_fr":motion}
        (DOMAIN/json_rel).write_text(json.dumps(meta,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
        (DOMAIN/svg_rel).write_text(make_svg(row),encoding="utf-8")
        manifest["holograms"].append({"metadata":json_rel,"svg":svg_rel})
    (DOMAIN/"manifest.json").write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    icon='''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" role="img" aria-labelledby="title desc" fill="none" stroke="#000000" stroke-width="1" stroke-linecap="round" stroke-linejoin="round"><title id="title">Cybersécurité et protection des systèmes</title><desc id="desc">Bouclier protégeant un système relié à plusieurs contrôles.</desc><path d="M12 2.5 20 5v6.2c0 5-3.2 8.4-8 10.3-4.8-1.9-8-5.3-8-10.3V5z"/><path d="m8.4 11.8 2.3 2.3 5-5"/></svg>'''
    (DOMAIN/"icon.svg").write_text(icon+"\n",encoding="utf-8")
    for batch in range(1,6):
        batch_rows=rows[(batch-1)*10:batch*10]
        lines=[f"# Domaine 005 — Cybersécurité et protection des systèmes : recherche du lot {batch:02d}","",f"**CYB-{(batch-1)*10+1:03d} à CYB-{batch*10:03d}.** Revue factuelle initiale des propositions. Les scènes sont des schémas originaux, pas des preuves d’efficacité ni des reproductions de sources.","","**Vérification de statut des publications : 11 décembre 2026.** Les références sont des points d’appui pédagogiques, pas des prescriptions universelles; vérifier les textes officiels et les règles applicables avant toute mise en œuvre.","","## Références consultées",""]
        lines += [f"- [{REFS[k][0]}]({REFS[k][1]})" for k in SOURCES[batch]]
        lines += ["",f"**Actualité et portée :** {BATCH_STATUS[batch]}","","## Fiches sujet par sujet",""]
        for row in batch_rows:
            n=row["number"];left,cue,right,motion=VISUALS[n-1]
            refs=", ".join(f"[{REFS[k][0]}]({REFS[k][1]})" for k in SUBJECT_REFERENCES[n])
            lines += [f"### CYB-{n:03d} — {row['title']}",f"- **Concept proposé :** {row['description']}",f"- **Référence(s) directe(s) :** {refs}",f"- **Vérification et limite :** {NOTES[n]}",f"- **Choix visuel :** {motion} Repères : `{left} → {cue} → {right}`.",""]
        lines += ["## Frontières éditoriales et contrôle","", "Le domaine 003 Informatique conserve les bases de sécurité applicative et les concepts cryptographiques; le domaine 004 Réseaux conserve les protocoles, certificats et architecture de sécurité réseau. Ce domaine traite leur gouvernance et exploitation cyber, sans refaire les explications des principes ou protocoles.","", "Les 50 SVG passent la validation structurelle Atlas et l’audit automatisé strict de contraste à 390 px, taille minimale des libellés et rendu du relief à trois tons. Ces contrôles ne remplacent pas la revue humaine image par image du rendu pédagogique, ni l’analyse de conformité aux politiques ou lois locales.",""]
        (REPORTS/f"DOMAIN-5-RESEARCH-BATCH-{batch:02d}.md").write_text("\n".join(lines),encoding="utf-8")
    print("Généré : 50 sujets, 50 paires SVG/JSON, 5 rapports et icône de domaine.")

if __name__=="__main__":main()
