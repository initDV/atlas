#!/usr/bin/env python3
"""Generate the 50 original isometric cybersecurity holograms and research reports."""
from __future__ import annotations
import json, re, sys, unicodedata
from pathlib import Path
from xml.sax.saxutils import escape
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"tooling"))
from generate_domain_003 import Scene, PALETTES, WHITE
DOMAIN=ROOT/"domains/005-cybersecurite"; OUT=DOMAIN/"holograms"; REPORTS=ROOT/"docs/reports"

# Short labels and a distinct motion statement for each topic; artwork is original and schematic.
VISUALS=[
("Donnée","CIA","Service","Les objectifs de confidentialité, d’intégrité et de disponibilité sont représentés comme trois protections complémentaires."),
("Actifs","inventaire","Priorités","Les actifs inventoriés se relient à leurs responsables et à leur niveau de priorité."),
("Public","sensible","Accès","Les niveaux de classification orientent le traitement des données."),
("Menace","risque","Impact","Un scénario relie une menace, une faiblesse et des conséquences possibles."),
("Scénarios","évaluation","Décision","Les scénarios évalués alimentent une décision de traitement du risque."),
("Frontières","modèle","Abus","Les frontières de confiance rendent visibles les chemins d’abus à analyser."),
("Interfaces","surface","Exposition","Les interfaces et dépendances exposées sont repérées autour d’un actif."),
("Barrière 1","défense","Barrière 2","Plusieurs contrôles réduisent la dépendance à une seule barrière."),
("Conception","sécurité","Cycle de vie","Les exigences de sécurité accompagnent le système de la conception à l’exploitation."),
("Organisation","fournisseur","Dépendance","Les dépendances fournisseurs sont suivies avec les actifs et les contrôles partagés."),
("Arrivée","identité","Départ","Les droits suivent les événements d’arrivée, de changement de rôle et de départ."),
("Facteur 1","MFA","Facteur 2","Deux facteurs de catégories distinctes sont présentés pour l’authentification."),
("Clé liée","passkey","Service","Un authentificateur résistant à l’hameçonnage lie le défi au service attendu."),
("Utilisateur","fédération","IdP","Un fournisseur d’identité remet une assertion à un service selon une relation de confiance."),
("Rôles","droits","Attributs","Des rôles ou attributs alimentent une décision d’accès à une ressource."),
("Admin","PAM","Session","Une session privilégiée passe par un contrôle dédié et une trace d’audit."),
("Demande","temporaire","Expiration","Un privilège temporaire est accordé pour une tâche puis expire."),
("Service A","identité","Service B","Des identités non humaines dédiées remplacent les comptes partagés."),
("Secret","coffre","Rotation","Un secret est remis au service autorisé puis renouvelé sans être inscrit dans le code."),
("Permissions","revue","Retrait","La revue des accès confirme les droits nécessaires et retire ceux devenus superflus."),
("Conception","SDLC","Livraison","Les activités de sécurité jalonnent toutes les étapes du développement."),
("Besoin","exigence","Abus","Les exigences et cas d’abus sont reliés à des mesures et tests."),
("Code","revue","Correction","Une revue humaine suit un défaut potentiel jusqu’à sa correction."),
("Code","SAST","Constat","L’analyse statique inspecte le code sans lancer l’application."),
("Application","DAST","Réponse","Des requêtes de test observent le comportement d’une application active."),
("Dépendances","SCA","Avis","Les composants connus sont rapprochés des vulnérabilités publiées."),
("Composants","SBOM","Versions","Une nomenclature relie des composants logiciels à leurs versions déclarées."),
("Source","pipeline","Artefact","Les identités, agents et secrets du pipeline sont protégés de bout en bout."),
("Build","signature","Provenance","Une signature et une attestation relient un artefact à son origine déclarée."),
("Chercheur","divulgation","Mainteneur","Le signalement coordonné laisse le temps de corriger avant une publication détaillée."),
("Découverte","correctif","Vérification","Les vulnérabilités sont triées, corrigées ou compensées, puis la correction est vérifiée."),
("Services","durcissement","Réduction","La désactivation de fonctions inutiles réduit l’exposition d’un système."),
("Terminal","EDR","Alerte","Les signaux d’un terminal sont collectés et reliés à une alerte à examiner."),
("Firmware","démarrage","Mesure","Les étapes de démarrage vérifient des éléments selon une chaîne de confiance."),
("Base","configuration","Dérive","La configuration observée est comparée à une base approuvée et les écarts sont signalés."),
("Image","conteneur","Runtime","L’image, le moteur et le plan d’orchestration forment plusieurs surfaces à protéger."),
("Fournisseur","cloud","Client","Les tâches de sécurité sont réparties selon le modèle de service et les responsabilités partagées."),
("Donnée","règle DLP","Transfert","Une règle de prévention des fuites examine un transfert selon une politique de données."),
("Création","clé","Révocation","Une clé est protégée et suivie de sa création à sa révocation ou destruction."),
("Copie active","sauvegarde","Copie isolée","Une copie isolée est préservée puis utilisée lors d’un test de restauration."),
("Événements","journaux","Rétention","Les événements utiles sont horodatés, protégés et conservés selon une politique définie."),
("Sources","SIEM","Corrélation","Des événements centralisés sont corrélés pour fournir du contexte à l’analyste."),
("Hypothèse","détection","Triage","Une règle de détection relie un signal à une procédure de vérification et de triage."),
("Indicateur","contexte","Décision","Les renseignements sur une menace sont évalués avant de déclencher une action."),
("Hypothèse","recherche","Trace","Une recherche proactive examine des données pour tester une hypothèse de menace."),
("Message","hameçonnage","Signalement","Un message suspect est vérifié puis signalé par un canal prévu."),
("Prévention","rançongiciel","Restauration","La prévention, l’isolement et la restauration sont montrés comme des étapes complémentaires."),
("Détecter","répondre","Rétablir","L’équipe suit le cycle de réponse jusqu’au rétablissement et aux leçons apprises."),
("Source","preuve","Intégrité","Les éléments d’enquête sont collectés, scellés et tracés sans perdre leur provenance."),
("Activité","continuité","Reprise","Un exercice vérifie les objectifs, les rôles et la restauration des activités essentielles."),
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


def draw(s,n):
    fam=(n-1)//5; v=(n-1)%5; cols=(s.accent,"#ffc36b","#88efbd","#69a7ff",WHITE)
    def block(x,y,w,h,d,k=0,col=None): return s.box(x,y,w,h,d,col or cols[k%5],n+k,mirror=bool((n+k)%2))
    def node(x,y,k=0):
        block(x,y,39,31,16,k);s.circle(x+20,y-9,3,WHITE,cols[k%5],.8)
    def arrow(points,k=0): s.route(points,cols[k%5])
    def flow(points,k=0): s.path(points,cols[k%5],2.2,"5 4",True)
    # Each five-item set uses a distinct conceptual composition, not copied reference art.
    if fam==0: # security objectives, assets, classification and risk
        if v==0:
            for j,x in enumerate((91,207,323)):
                block(x,221,58,43,19,j);s.circle(x+28,170,13,"#102f44",cols[j],1.5)
                flow([(x+28,183),(x+28,198)],j)
        elif v==1:
            for j,(x,y) in enumerate(((72,217),(164,161),(256,217),(348,161))): node(x,y,j)
            for j in range(3): arrow([(107+j*92,177+(j%2)*34),(164+j*92,150 if j%2 else 206)],j)
        elif v==2:
            for j,y in enumerate((148,181,214)): block(121,y,235,24,12,j)
            for j,x in enumerate((137,198,259,320)): s.circle(x,130,5,cols[j%5],WHITE,1)
            flow([(137,128),(198,128),(259,128),(320,128)],2)
        elif v==3:
            node(72,219,0);node(352,219,2)
            for j,x in enumerate((160,210,260)): block(x,184,32,28,13,j)
            arrow([(111,176),(160,158),(210,158),(260,158),(352,176)],1)
            s.circle(238,126,12,"#132f43",cols[3],1.5)
        else:
            node(74,218,0);node(354,218,2)
            for j,x in enumerate((148,206,264)): s.polygon([(x,147),(x+22,155),(x+19,180),(x,194),(x-19,180),(x-22,155)],"#112d40",cols[j],1.7)
            arrow([(111,168),(150,168),(204,168),(263,168),(354,168)],1)
    elif fam==1: # threat modeling, surface, defense, secure design, vendors
        if v==0:
            for j,(x,y) in enumerate(((81,208),(202,144),(324,208))): node(x,y,j)
            arrow([(117,187),(202,135),(324,187)],2);s.line((191,115),(266,115),cols[3],2,"4 3")
        elif v==1:
            node(74,219,0);node(351,219,2)
            for j,x in enumerate((153,213,273)): block(x,182,38,35,14,j)
            arrow([(112,164),(351,164)],1)
        elif v==2:
            for j,(x,y) in enumerate(((87,171),(155,216),(221,148),(293,212),(359,165))): node(x,y,j)
            for j in range(4): flow([(105+j*66,165+(j%2)*42),(173+j*66,204-(j%2)*42)],j)
        elif v==3:
            for j,x in enumerate((72,155,238,321)): block(x,223-j*13,54,34,15,j)
            arrow([(90,159),(169,159),(252,159),(336,159)],2)
        else:
            node(68,217,0);node(351,217,2);block(200,192,77,46,22,1)
            flow([(105,163),(198,136),(279,136),(352,163)],1)
            for j in range(3): s.circle(212+j*22,116,4,cols[j],WHITE,.8)
    elif fam==2: # identities and authentication
        if v==0:
            node(80,216,0);block(205,184,64,44,19,1);node(340,216,2)
            arrow([(119,168),(205,146),(269,146),(340,168)],1)
        elif v==1:
            node(76,218,0);block(203,187,63,45,20,2);node(350,218,3)
            for j,x in enumerate((165,296)): s.circle(x,146,13,"#102f44",cols[j+1],1.5)
            flow([(115,171),(165,146),(203,171)],1);flow([(266,171),(296,146),(350,171)],3)
        elif v==2:
            node(74,219,0);block(194,183,68,43,18,1);node(351,219,2)
            s.polygon([(222,120),(245,132),(241,158),(222,172),(203,158),(199,132)],"#123448",WHITE,1.4)
            arrow([(113,163),(194,163),(351,163)],1)
        elif v==3:
            node(62,221,0);node(193,157,1);node(356,221,2)
            arrow([(98,177),(195,136),(356,177)],1);arrow([(356,197),(192,197),(98,197)],2)
        else:
            for j,x in enumerate((110,196,282)):
                block(x,222,52,40,18,j)
                for k in range(3): s.circle(x+9+k*16,168,4,cols[(j+k)%5],WHITE,.8)
            arrow([(125,149),(220,126),(319,149)],1)
    elif fam==3: # privileged access and credential operations
        if v==0:
            node(68,220,0);block(200,191,76,49,22,1);node(354,220,2)
            arrow([(111,170),(200,146),(276,146),(354,170)],1)
            s.circle(238,129,9,"#102f44",WHITE,1.2)
        elif v==1:
            node(74,220,0);block(200,195,75,43,20,2);node(354,220,3)
            flow([(112,170),(202,170),(274,170),(354,170)],2)
            s.circle(146,170,8,cols[0],WHITE,1);s.circle(319,170,8,cols[3],WHITE,1)
        elif v==2:
            for j,x in enumerate((91,217,343)):
                node(x,219,j);block(x-16,147,34,23,10,(j+1)%5)
                arrow([(x+18,169),(x+18,193)],j)
        elif v==3:
            node(70,218,0);block(201,185,77,45,20,2);node(352,218,3)
            for j in range(4): s.circle(166+j*39,150,5,cols[j],WHITE,.7)
            arrow([(109,167),(201,144),(278,144),(352,167)],2)
        else:
            for j,(x,y) in enumerate(((87,157),(240,157),(87,219),(240,219))):
                block(x,y,73,32,14,j)
            for j in range(3): arrow([(160,174+j*23),(240,174+j*23)],j)
    elif fam==4: # secure development and verification
        if v==0:
            for j,x in enumerate((66,151,236,321)): node(x,214-(j%2)*30,j)
            for j in range(3): arrow([(103+j*85,166+(j%2)*30),(151+j*85,166+((j+1)%2)*30)],j)
        elif v==1:
            node(76,215,0);block(192,181,79,49,18,1);node(355,215,2)
            s.line((159,140),(322,140),cols[3],2,"5 4")
            arrow([(115,166),(192,145),(271,145),(355,166)],1)
        elif v==2:
            block(112,207,92,52,18,0);block(274,207,92,52,18,2)
            for j in range(4): s.line((133+j*18,164),(160+j*18,164),cols[j],2)
            arrow([(204,178),(274,178)],1)
        elif v==3:
            for j,x in enumerate((91,208,325)):
                block(x,203,61,41,18,j);s.circle(x+31,145,12,"#102f44",cols[j],1.5)
                arrow([(x+31,157),(x+31,185)],j)
        else:
            node(69,218,0);block(200,185,76,44,20,1);node(353,218,2)
            arrow([(108,166),(200,142),(276,142),(353,166)],2)
            s.circle(238,126,16,"#102f44",cols[3],1.2)
    elif fam==5: # components, SBOM, pipeline provenance and disclosure
        if v==0:
            for j,(x,y) in enumerate(((75,214),(156,165),(238,215),(321,163))): node(x,y,j)
            for j in range(3): arrow([(111+j*82,174+(j%2)*32),(156+j*82,152+(j%2)*48)],j)
        elif v==1:
            for j in range(5): block(76+j*65,207-(j%2)*28,43,34,14,j)
            arrow([(82,150),(394,150)],2)
        elif v==2:
            block(96,205,88,50,18,0);block(297,205,88,50,18,2)
            s.box(193,156,95,47,20,cols[1],n+4,mirror=False)
            arrow([(184,169),(193,169)],1);arrow([(288,169),(297,169)],2)
            for j in range(3): s.circle(211+j*26,137,4,cols[j],WHITE,.8)
        elif v==3:
            node(73,215,0);block(195,187,83,47,20,1);node(353,215,2)
            s.polygon([(236,115),(258,129),(253,154),(236,168),(219,154),(214,129)],"#102f44",WHITE,1.4)
            arrow([(111,164),(195,141),(278,141),(353,164)],1)
        else:
            node(73,214,0);node(353,214,2)
            block(198,188,74,44,20,1)
            flow([(112,165),(198,142),(272,142),(353,165)],1)
            for j in range(4): s.circle(172+j*38,122,4,cols[j],WHITE,.8)
    elif fam==6: # vulnerabilities, patching, endpoint, boot and configuration
        if v==0:
            node(69,218,0);block(201,186,73,47,20,1);node(355,218,2)
            arrow([(109,165),(201,141),(274,141),(355,165)],1)
            s.circle(238,120,13,"#102f44",cols[3],1.4)
        elif v==1:
            for j,x in enumerate((85,199,313)):
                block(x,214,66,43,19,j)
                for k in range(3): s.line((x+13+k*14,174),(x+13+k*14,188),cols[j%5],2)
            flow([(94,161),(170,161),(256,161),(332,161)],2)
        elif v==2:
            node(71,218,0);block(202,184,73,47,20,1);node(354,218,2)
            for j in range(4): s.circle(153+j*42,145,5,cols[j],WHITE,.8)
            arrow([(110,168),(202,143),(275,143),(354,168)],2)
        elif v==3:
            for j,y in enumerate((105,145,185)):
                block(145,y,150,24,12,j);flow([(155,y-14),(285,y-14)],j)
        else:
            block(194,178,88,58,23,1)
            for j,(x,y) in enumerate(((91,156),(344,156),(91,220),(344,220))):
                node(x,y,j)
                flow([(128 if x<200 else 344,y-25),(194 if x<200 else 282,182)],j)
            s.circle(238,126,12,"#102f44",WHITE,1.2)
    elif fam==7: # containers, cloud, privacy, keys, backups
        if v==0:
            for j,(x,y) in enumerate(((89,180),(202,144),(315,180))):
                block(x,y,69,45,18,j)
                s.polygon([(x-11,y-12),(x+23,y-30),(x+81,y-30),(x+49,y-12)],"#102c3f",cols[j],1.2)
            flow([(112,160),(192,139),(285,160),(364,181)],1)
        elif v==1:
            block(77,181,112,67,24,0);block(291,181,112,67,24,2)
            s.line((240,126),(240,224),WHITE,1.5,"5 4")
            for j,x in enumerate((109,153,323,367)): s.circle(x,151,5,cols[j%5],WHITE,.8)
            arrow([(189,169),(220,151),(260,151),(291,169)],1)
        elif v==2:
            block(85,213,82,47,18,0);block(309,213,82,47,18,2)
            for j in range(3): s.polygon([(240,125+j*22),(251,136+j*22),(240,147+j*22),(229,136+j*22)],cols[j],WHITE,.8)
            arrow([(167,171),(229,150),(251,150),(309,171)],1)
        elif v==3:
            node(72,216,0);block(203,187,75,48,20,1);node(354,216,2)
            s.circle(241,126,15,"#102f44",WHITE,1.4)
            arrow([(111,168),(203,145),(278,145),(354,168)],1)
        else:
            block(76,211,85,49,20,0);block(319,211,85,49,20,2)
            for j in range(4): s.box(177+j*23,166,22,35,10,cols[j],n+j,mirror=False)
            arrow([(161,176),(177,150),(268,150),(319,176)],2)
    elif fam==8: # logs, SIEM, detection, intel, hunting
        if v==0:
            for j,y in enumerate((145,177,209)): block(75,y,95,24,12,j)
            block(282,183,95,45,19,2)
            for j in range(3): arrow([(170,157+j*22),(282,157+j*22)],j)
        elif v==1:
            for j,(x,y) in enumerate(((70,208),(145,158),(220,208),(295,158),(370,208))): node(x,y,j)
            for j in range(4): flow([(105+j*75,169+(j%2)*40),(145+j*75,145+(j%2)*65)],j)
        elif v==2:
            node(70,216,0);block(199,184,75,46,20,1);node(354,216,2)
            s.polygon([(236,117),(258,132),(251,154),(236,169),(221,154),(214,132)],"#102e42",WHITE,1.2)
            arrow([(108,167),(199,143),(274,143),(354,167)],1)
        elif v==3:
            for j in range(4): s.circle(91+j*90,163+(j%2)*36,16,"#102f44",cols[j],1.4)
            arrow([(106,163),(180,133),(269,171),(376,141)],2)
            block(194,221,72,33,15,1);block(309,221,58,30,13,3)
        else:
            node(70,217,0);block(204,186,69,44,18,1);node(354,217,2)
            for j in range(5): s.circle(138+j*42,147,4,cols[j],WHITE,.7)
            flow([(109,167),(204,144),(273,144),(354,167)],2)
    else: # phishing, ransomware, incident response, evidence, resilience
        if v==0:
            block(72,178,103,59,22,0);node(355,211,2)
            s.polygon([(238,114),(263,131),(257,157),(238,175),(219,157),(213,131)],"#102f44",cols[1],1.4)
            s.line((99,160),(148,160),WHITE,1.6);s.line((99,174),(148,174),WHITE,1.6)
            flow([(175,165),(213,145)],0);arrow([(263,145),(318,172),(355,172)],2)
        elif v==1:
            node(71,217,0);block(197,183,82,52,22,1);node(354,217,2)
            for j in range(5): s.circle(138+j*42,137+(j%2)*13,4,cols[j],WHITE,.7)
            flow([(111,168),(197,143),(279,143),(354,168)],1)
        elif v==2:
            for j,(x,y) in enumerate(((83,215),(204,154),(325,215))):
                block(x,y,64,42,18,j);s.circle(x+32,y-44,8,"#102f44",cols[j],1)
            arrow([(119,174),(204,132),(325,174)],1);flow([(119,194),(204,215),(325,194)],2)
        elif v==3:
            for j,x in enumerate((79,202,325)):
                block(x,210,65,44,19,j)
                for k in range(3): s.circle(x+13+k*19,167,4,cols[(j+k)%5],WHITE,.8)
            arrow([(143,156),(202,140)],1);arrow([(267,140),(325,156)],2)
        else:
            node(67,215,0);block(199,185,78,47,21,1);node(354,215,2)
            for j in range(3): block(183+j*37,126,25,19,9,j)
            arrow([(106,165),(199,141),(277,141),(354,165)],2)


def make_svg(row):
    n=row["number"]; s=Scene(n+500); s.y_offset+=15; draw(s,n)
    if s.face_count<6: raise ValueError(f"CYB-{n:03} lacks perspective faces")
    accent,front,top,side=PALETTES[((n-1)//5)%len(PALETTES)]; base=f"cyb-{n:03}"
    defs=f'''<defs><filter id="{base}-shadow" x="-20%" y="-40%" width="140%" height="200%"><feGaussianBlur stdDeviation="2.1"/></filter>
<linearGradient id="{base}-front" x1="0%" y1="0%" x2="0%" y2="100%" data-volume-tone-count="3"><stop offset="0%" stop-color="{top}"/><stop offset="48%" stop-color="{front}"/><stop offset="100%" stop-color="{side}"/></linearGradient>
<linearGradient id="{base}-top" x1="0%" y1="0%" x2="100%" y2="100%" data-volume-tone-count="3"><stop offset="0%" stop-color="{WHITE}"/><stop offset="48%" stop-color="{top}"/><stop offset="100%" stop-color="{accent}"/></linearGradient>
<linearGradient id="{base}-side" x1="0%" y1="0%" x2="0%" y2="100%" data-volume-tone-count="3"><stop offset="0%" stop-color="{top}"/><stop offset="48%" stop-color="{front}"/><stop offset="100%" stop-color="{side}"/></linearGradient></defs>'''
    art="".join(s.parts).replace(f'fill="{front}"',f'fill="url(#{base}-front)"').replace(f'fill="{top}"',f'fill="url(#{base}-top)"').replace(f'fill="{side}"',f'fill="url(#{base}-side)"')
    left,cue,right,_=VISUALS[n-1]; title=f"{row['id']} · {cue}"
    labels=[f'<text x="240" y="44" text-anchor="middle" fill="{WHITE}" font-family="Arial, Helvetica, sans-serif" font-size="17" font-weight="700">{escape(title)}</text>',
    f'<text x="108" y="266" text-anchor="middle" fill="#69a7ff" font-family="Arial, Helvetica, sans-serif" font-size="17" font-weight="700">{escape(left)}</text>',
    f'<text x="240" y="266" text-anchor="middle" fill="#ffc36b" font-family="Arial, Helvetica, sans-serif" font-size="17" font-weight="700">{escape(cue)}</text>',
    f'<text x="372" y="266" text-anchor="middle" fill="#88efbd" font-family="Arial, Helvetica, sans-serif" font-size="17" font-weight="700">{escape(right)}</text>']
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 300" preserveAspectRatio="xMidYMid meet" data-safe-margin="8%" data-depth-pass="1" data-depth-gradient-count="3" data-isometric-scene="true" data-isometric-tolerance-deg="3">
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
