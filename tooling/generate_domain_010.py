#!/usr/bin/env python3
"""Generate PLT-001–050 researched plant SVG/JSON pairs in ten-topic batches."""
from __future__ import annotations
import argparse, json, math, xml.etree.ElementTree as ET
from pathlib import Path
from xml.sax.saxutils import escape
from svgpathtools import Arc, CubicBezier, Line, QuadraticBezier, parse_path

ROOT=Path(__file__).resolve().parents[1]
DOMAIN=ROOT/'domains/010-plantes'
OUT=DOMAIN/'holograms'
STYLE='<style>@keyframes flow{to{stroke-dashoffset:-24}}.atlas-motion{animation:flow 8s linear infinite}.atlas-motion-off .atlas-motion{animation:none!important}</style>'
DEFS='''<defs><linearGradient id="leaf-a" x2="0" y2="1" data-volume-tone-count="3"><stop stop-color="#b5dc8b"/><stop offset=".55" stop-color="#578d69"/><stop offset="1" stop-color="#315d54"/></linearGradient><linearGradient id="leaf-b" x2="0" y2="1" data-volume-tone-count="3"><stop stop-color="#f1d28b"/><stop offset=".55" stop-color="#bb8756"/><stop offset="1" stop-color="#785244"/></linearGradient></defs>'''

# slug, editorial title, evidence-bounded description, three concise labels, scene family
D=[
('cellule-vegetale','Cellule végétale','La cellule végétale possède notamment une paroi, une membrane, une grande vacuole et des plastes; toutes ses cellules ne sont pas photosynthétiques.','Paroi|Vacuole|Plastes','cell'),
('chloroplaste','Chloroplaste','Le chloroplaste contient des membranes thylakoïdiennes et un stroma, deux compartiments impliqués dans des étapes de la photosynthèse.','Thylakoïdes|Grana|Stroma','chloroplast'),
('photosynthese','Photosynthèse','La photosynthèse utilise énergie lumineuse, eau et dioxyde de carbone pour former des composés carbonés et libérer de l’oxygène.','Lumière|CO₂|Sucres','photosyn'),
('reactions-photochimiques','Réactions photochimiques','Les réactions dépendantes de la lumière se déroulent dans les membranes thylakoïdiennes et produisent notamment ATP et NADPH.','Photons|Électrons|ATP','photosystem'),
('cycle-calvin-fixation-carbone','Cycle de Calvin','Dans le stroma, le cycle de Calvin fixe du CO₂, le réduit et régénère son accepteur de carbone.','Fixation|Réduction|Régénération','cycle'),
('anatomie-feuille','Anatomie de la feuille','Le limbe porte des nervures et comprend plusieurs tissus; ses dimensions et ses formes varient selon les espèces et les milieux.','Limbe|Nervures|Pétiole','leaf'),
('stomates-echanges-gazeux','Stomates et échanges','Les cellules de garde modulent l’ouverture des stomates, qui participent aux échanges gazeux et à la régulation de l’eau.','Garde|Pore|Échanges','stoma'),
('anatomie-racine','Anatomie de la racine','La coiffe protège l’extrémité racinaire; division, élongation et maturation correspondent à des zones de croissance et de différenciation.','Coiffe|Élongation|Poils','root-tip'),
('systemes-racinaires','Systèmes racinaires','Les racines pivotantes et fasciculées sont des architectures communes, mais leur distribution n’est pas une règle sans exception.','Pivot|Latérales|Fasciculées','root-systems'),
('tige-noeuds-entre-noeuds','Tige et nœuds','Les nœuds portent feuilles ou bourgeons; les entre-nœuds sont les portions de tige qui les séparent.','Nœud|Bourgeon|Entre-nœud','stem'),
('xyleme-conduction','Xylème','Le xylème conduit principalement l’eau et les minéraux depuis les racines vers les organes aériens.','Eau|Minéraux|Xylème','xylem'),
('phloeme-sources-puits','Phloème et assimilats','Le phloème distribue des composés organiques depuis des organes sources vers des organes puits selon le développement.','Source|Phloème|Puits','phloem'),
('transpiration-potentiel-hydrique','Transpiration','La transpiration s’inscrit dans un gradient de potentiel hydrique du sol vers l’atmosphère; les stomates modulent les pertes d’eau.','Sol|Feuille|Atmosphère','transpiration'),
('nutriments-mineraux','Nutrition minérale','Les plantes ont besoin d’éléments essentiels en quantités différentes; macronutriments et micronutriments sont tous nécessaires.','Macroéléments|Ions|Oligoéléments','nutrients'),
('sol-horizons','Sol et horizons','Le sol associe matière minérale, matière organique, eau et air, et peut présenter des horizons distincts.','Humus|Horizon A|Horizon B','soil'),
('rhizosphere-interactions','Rhizosphère','La rhizosphère est la zone de sol influencée par les racines et leurs interactions avec les organismes du sol.','Racine|Exsudats|Microbes','rhizosphere'),
('mycorhizes','Mycorhizes','Les mycorhizes associent racines et champignons; des échanges de ressources peuvent bénéficier aux deux partenaires selon le contexte.','Racine|Hyphes|Échanges','mycorrhiza'),
('nodules-fixation-azote','Nodules et azote','Des bactéries symbiotiques fixent l’azote atmosphérique dans des nodules racinaires de certaines légumineuses.','N₂|Nodule|Bactéries','nodules'),
('meristemes-croissance','Méristèmes','Les méristèmes apicaux contribuent à l’allongement des organes; les méristèmes latéraux contribuent à leur croissance en diamètre.','Apical|Division|Latéral','meristem'),
('cambium-anneaux-croissance','Cambium et bois','Les méristèmes latéraux produisent des tissus secondaires; les cernes reflètent des rythmes de croissance, qui dépendent du contexte.','Cambium|Bois|Cernes','rings'),
('phototropisme','Phototropisme','Une pousse peut orienter sa croissance vers la lumière par élongation différentielle de ses tissus.','Lumière|Courbure|Croissance','phototropism'),
('gravitropisme','Gravitropisme','Racines et pousses présentent souvent des orientations de croissance différentes en réponse à la gravité.','Gravité|Racine|Pousse','gravitropism'),
('hormones-vegetales','Hormones végétales','Les hormones végétales régulent croissance et développement; leurs effets peuvent interagir et dépendent des tissus et conditions.','Auxine|Signal|Réponse','hormones'),
('photoperiodisme-floraison','Photopériodisme','Chez certaines plantes, la durée relative du jour et de la nuit participe au déclenchement de réponses saisonnières comme la floraison.','Jour|Nuit|Floraison','photoperiod'),
('defenses-herbivorie','Défenses végétales','Les plantes combinent barrières physiques et réponses chimiques; les réponses à l’herbivorie diffèrent selon les espèces.','Épines|Feuille|Défense','defense'),
('feuilles-secheresse','Feuilles et sécheresse','Certaines feuilles limitent les pertes d’eau par leur forme, leur cuticule ou la régulation des stomates.','Cuticule|Surface|Eau','xerophyte'),
('plantes-aquatiques','Plantes aquatiques','Les adaptations aux milieux aquatiques ou saturés en eau varient; certaines plantes développent des espaces aériens internes.','Eau|Flottaison|Aération','aquatic'),
('epiphytes-support','Plantes épiphytes','Une épiphyte pousse sur une autre plante comme support sans nécessairement prélever ses ressources nutritives.','Support|Racines|Humidité','epiphyte'),
('plantes-parasites','Plantes parasites','Une plante parasite prélève des ressources à un hôte; certaines dépendent entièrement de lui, d’autres photosynthétisent.','Hôte|Connexion|Ressources','parasite'),
('plantes-carnivores','Plantes carnivores','Les pièges de certaines plantes capturent des proies et leur procurent des minéraux; la photosynthèse reste une source de carbone.','Piège|Proie|Minéraux','carnivory'),
('alternance-generations','Alternance des générations','Le cycle végétal alterne gamétophyte haploïde et sporophyte diploïde; méiose et fécondation relient ces phases.','n|Gamétophyte|Sporophyte','alternation'),
('cycle-de-vie-mousse','Cycle de vie des mousses','Chez les mousses, le gamétophyte constitue la phase visible dominante et porte le sporophyte.','Spore|Gamétophyte|Capsule','moss'),
('cycle-de-vie-fougere','Cycle de vie des fougères','La fougère adulte est un sporophyte qui forme des spores; le gamétophyte est un prothalle distinct.','Sores|Prothalle|Fougère','fern'),
('plantes-a-graines','Plantes à graines','Le pollen et les graines ont contribué à réduire la dépendance de la reproduction à l’eau libre chez les plantes à graines.','Pollen|Ovule|Graine','seedplants'),
('gymnospermes-cones','Gymnospermes et cônes','Les graines des gymnospermes ne sont pas enfermées dans un ovaire; leurs structures reproductrices varient selon les lignées.','Cône|Écaille|Graine','cone'),
('angiospermes-fleurs-fruits','Angiospermes','Les angiospermes portent des fleurs; leurs ovules se développent dans un ovaire qui contribue souvent au fruit.','Fleur|Ovaire|Fruit','angiosperm'),
('anatomie-fleur','Anatomie de la fleur','Une fleur courante comprend sépales, pétales, étamines et carpelles, avec de nombreuses variations de forme.','Sépales|Étamines|Carpelle','flower'),
('pollinisation','Pollinisation','La pollinisation est le transfert de pollen vers le stigmate chez les angiospermes; agents et adaptations varient.','Pollen|Transport|Stigmate','pollination'),
('double-fecondation','Double fécondation','Chez les angiospermes, deux fusions impliquant les gamètes mâles participent à la formation du zygote et de l’endosperme.','Gamètes|Embryon|Réserves','fertilization'),
('anatomie-graine','Anatomie de la graine','Une graine renferme un embryon et des tissus protecteurs et de réserve dont l’organisation varie entre groupes.','Enveloppe|Embryon|Réserves','seed'),
('germination','Germination','La germination reprend lorsque les conditions nécessaires à une espèce donnée sont réunies.','Eau|Radicule|Plantule','germination'),
('dormance-graines','Dormance des graines','La dormance retarde la germination de graines viables jusqu’à ce que des signaux favorables soient présents.','Dormance|Signal|Réveil','dormancy'),
('fruits-protection','Fruit et protection','Le fruit protège les graines et peut contribuer à leur dispersion; certaines structures florales autres que l’ovaire y participent.','Ovaire|Paroi|Graines','fruit'),
('dispersion-graines','Dispersion des graines','Le vent, l’eau et les animaux peuvent disperser des graines ou des fruits par des mécanismes différents.','Vent|Eau|Animaux','dispersal'),
('reproduction-vegetative','Reproduction végétative','Stolons, rhizomes et tubercules peuvent produire de nouveaux individus sans fécondation.','Stolon|Rhizome|Tubercule','vegetative'),
('mouvements-rapides','Mouvements végétaux rapides','Certaines plantes produisent des mouvements rapides après un stimulus mécanique, sans locomotion de l’organisme.','Toucher|Signal|Mouvement','movement'),
('senescence-abscission','Sénescence et abscission','La sénescence et la chute des feuilles sont des processus régulés qui varient avec l’âge et l’environnement.','Feuille|Sénescence|Chute','abscission'),
('symbioses-plantes','Symbioses des plantes','Des plantes établissent des associations avec bactéries ou champignons où des ressources peuvent être échangées.','Plante|Partenaire|Échange','symbiosis'),
('adaptations-secheresse','Adaptations à la sécheresse','Les adaptations à la sécheresse influencent les échanges de carbone et d’eau; aucune stratégie ne convient à toutes les espèces.','Réserve|Stomate|Eau','drought'),
('diversite-vegetale','Diversité des plantes terrestres','Les plantes terrestres comprennent des lignées non vasculaires, vasculaires sans graines et à graines, issues d’une histoire ramifiée.','Mousses|Fougères|Graines','diversity'),
]


def _fmt(value: float) -> str:
    return f'{value:.2f}'.rstrip('0').rstrip('.')

def _absolute_path(data: str) -> str:
    parsed=parse_path(data); output=[]; previous=None
    for segment in parsed:
        if previous is None or abs(segment.start-previous)>1e-7:
            output.append(f'M {_fmt(segment.start.real)} {_fmt(segment.start.imag)}')
        pieces=list(segment.as_cubic_curves()) if isinstance(segment,Arc) else [segment]
        for part in pieces:
            if isinstance(part,Line): output.append(f'L {_fmt(part.end.real)} {_fmt(part.end.imag)}')
            elif isinstance(part,CubicBezier): output.append(f'C {_fmt(part.control1.real)} {_fmt(part.control1.imag)} {_fmt(part.control2.real)} {_fmt(part.control2.imag)} {_fmt(part.end.real)} {_fmt(part.end.imag)}')
            elif isinstance(part,QuadraticBezier): output.append(f'Q {_fmt(part.control.real)} {_fmt(part.control.imag)} {_fmt(part.end.real)} {_fmt(part.end.imag)}')
        previous=segment.end
    return ' '.join(output)

def tile(cx,y,w,h,colors):
    top,front,side=colors; dx=w*.57735; y=max(69+dx/2,min(223-dx/2-h,y)); a=(cx-w/2,y); b=(cx,y-dx/2); c=(cx+w/2,y); d=(cx,y+dx/2)
    pts=lambda p:' '.join(f'{x:.1f},{yy:.1f}' for x,yy in p)
    at='stroke="#f7ecd2" stroke-width="1.5" stroke-linejoin="round" data-iso-face="true"'
    return (f'<polygon points="{pts((a,b,c,d))}" fill="{top}" {at} data-iso-orientation="top"/><polygon points="{pts((a,d,(d[0],d[1]+h),(a[0],a[1]+h)))}" fill="{front}" {at} data-iso-orientation="front"/><polygon points="{pts((d,c,(c[0],c[1]+h),(d[0],d[1]+h)))}" fill="{side}" {at} data-iso-orientation="side"/>')


def path(d,color='#b8e8a2',width=3,extra=''):
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
def circle(x,y,r,fill='#4f8870',stroke='#f7ecd2',width=2,extra=''):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{width}" {extra}/>'
def rect(x,y,w,h,fill='#426d60',stroke='#f7ecd2',width=2,rx=0,extra=''):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{width}" {extra}/>'


def art(kind,i):
    # All scenes are original schematic vectors; coordinates intentionally vary by topic.
    c='#9ce7ed'; gold='#f0d18a'; coral='#e88b70'; green='#8bc18a'; pale='#f7ecd2'
    if kind=='cell':
        return '<path d="M132 115L214 80 335 100 370 151 322 196 164 190 116 150Z" fill="#294d4b" stroke="#f7ecd2" stroke-width="3"/><path d="M145 119L216 91 324 109 352 150 311 182 170 178 133 148Z" fill="#315e50" stroke="#6fa783" stroke-width="1.5"/><ellipse cx="263" cy="140" rx="46" ry="27" fill="#53816a" stroke="#b5dc8b" stroke-width="2"/><circle cx="175" cy="151" r="18" fill="#b78366" stroke="#f7ecd2" stroke-width="2"/><circle cx="175" cy="151" r="6" fill="#f5d48d"/><g fill="#7fa96e" stroke="#f7ecd2" stroke-width="1.5"><ellipse cx="212" cy="123" rx="12" ry="6"/><ellipse cx="317" cy="151" rx="12" ry="6"/><ellipse cx="219" cy="169" rx="12" ry="6"/></g>'
    if kind=='chloroplast':
        return '<ellipse cx="240" cy="145" rx="132" ry="63" fill="#346b4f" stroke="#f7ecd2" stroke-width="3"/><ellipse cx="240" cy="145" rx="119" ry="51" fill="none" stroke="#9ce7ed" stroke-width="2"/>'+''.join(rect(x,116,24,58,'#74a966','#f7ecd2',1.5,5) for x in (153,194,235,276,317))+''.join(path(f'M{x} 124h24M{x} 137h24M{x} 150h24M{x} 163h24',gold,2) for x in (153,194,235,276,317))
    if kind in ('photosyn','photosystem'):
        sun=circle(140,105,28,gold,pale,2)+''.join(path(f'M{140+math.cos(a)*40:.0f} {105+math.sin(a)*40:.0f}L{140+math.cos(a)*51:.0f} {105+math.sin(a)*51:.0f}',gold,2) for a in [0,1.57,3.14,4.71])
        leaf='<path d="M218 173Q261 74 365 102Q345 197 218 173Z" fill="url(#leaf-a)" stroke="#f7ecd2" stroke-width="3"/>'+path('M222 172Q292 140 356 108',pale,2)+path('M271 150l-2-31M297 139l17-28M279 149l22 15M321 128l17 14',c,2)
        return sun+leaf+path('M178 113h45m-10-8 10 8-10 8',gold,3)+path('M224 194h116m-10-8 10 8-10 8',coral,3)+circle(232,112,7,coral)
    if kind=='cycle':
        pts=[(240,87),(332,130),(302,194),(178,194),(148,130)]
        out=''.join(circle(x,y,19,['#4d805f','#b78555','#578b77','#825d64','#729d6c'][j],pale,2) for j,(x,y) in enumerate(pts))
        out+=path('M259 90Q315 94 330 118m-10-5 10 5 1-12M327 148Q332 177 310 188m1-11-1 11 11-3M281 202h-76m10-8-10 8 10 8M160 183q-24-18-14-43m-4 10 4-10 8 8M157 119q18-26 55-29m-11 8 11-8-2 12',gold,2.5)
        return out
    if kind=='leaf':
        out='<path d="M105 180Q157 73 354 91Q328 204 105 180Z" fill="url(#leaf-a)" stroke="#f7ecd2" stroke-width="3"/>'+path('M111 179Q233 135 348 96',gold,3)
        for x,y in [(155,148),(190,135),(224,124),(258,114),(293,105)]: out+=path(f'M{x} {y}l-12 -24M{x+7} {y-2}l17 -23',c,2)
        return out+circle(110,180,7,coral)
    if kind=='stoma':
        return '<path d="M183 92C130 112 134 180 188 198Q219 184 214 146Q219 108 183 92Z" fill="url(#leaf-a)" stroke="#f7ecd2" stroke-width="3"/><path d="M297 92C350 112 346 180 292 198Q261 184 266 146Q261 108 297 92Z" fill="url(#leaf-a)" stroke="#f7ecd2" stroke-width="3"/>'+path('M238 102Q222 145 238 188M242 102Q258 145 242 188',gold,4)+''.join(circle(x,y,5,c,c,1) for x,y in [(206,121),(215,161),(273,121),(265,161)])
    if kind in ('root-tip','root-systems','xylem','phloem','transpiration','nutrients','soil','rhizosphere','mycorrhiza','nodules'):
        if kind=='soil':
            return rect(104,90,272,35,'#8c684a',pale,2,2)+rect(104,125,272,36,'#795b49',pale,2,2)+rect(104,161,272,42,'#5b4f48',pale,2,2)+path('M236 84v65m0 0-37 37m37-37 39 39m-39-39-61 8m61-8 64 8',green,4)+''.join(circle(x,y,5,gold,gold,1) for x,y in [(137,108),(321,145),(163,181),(333,184)])
        if kind=='root-systems':
            return path('M164 82v54m0 0-33 36m33-36 36 36m-36-20-23 20M304 89v43m0 0-42 31m42-31 42 31m-42-18-27 18m27-18 28 18',green,5)+path('M164 82l-8-12m8 12 9-12M304 89l-8-10m8 10 9-10',gold,3)+circle(164,137,7,coral)
        if kind=='root-tip':
            return path('M240 75v103m0 0-38 33m38-33 39 33m-39-33-58 23m58-23 59 23',green,5)+path('M232 179q8 17 16 0',gold,4)+''.join(path(f'M{194+x} {127+y}h-14',c,2) for x,y in [(0,0),(8,14),(17,25),(25,36)])+circle(240,182,9,coral)
        if kind=='xylem':
            return rect(140,93,80,110,'#326d7a',pale,2,20)+rect(259,93,80,110,'#805d5c',pale,2,20)+path('M180 186V112m-8 11 8-11 8 11M300 111v76m-8-11 8 11 8-11',c,4)+''.join(circle(180,y,7,gold,gold,1) for y in (170,151,132))+path('M221 147h34m-9-8 9 8-9 8',pale,3)
        if kind=='phloem':
            return '<path d="M124 106h90v90h-90zM266 106h90v90h-90z" fill="#3e715f" stroke="#f7ecd2" stroke-width="2.5"/><path d="M145 127h48v48h-48zm142 0h48v48h-48z" fill="#b78356" stroke="#f7ecd2" stroke-width="2"/>'+path('M168 182v-45m-8 12 8-12 8 12m142 32v-45m-8 12 8-12 8 12',gold,3)+path('M214 151h50m-10-8 10 8-10 8',c,3)+circle(239,151,9,coral)
        if kind=='transpiration':
            return path('M190 194v-85m-9 14 9-14 9 14M239 194v-103m-9 14 9-14 9 14M288 194v-85m-9 14 9-14 9 14',c,4)+path('M173 198h133',gold,3)+circle(240,81,15,'#71a7a3',pale,2)+path('M215 80q25-17 50 0',pale,2)
        if kind=='nutrients':
            return path('M240 194v-74m0 74-44 18m44-18 42 18',green,5)+''.join(circle(x,y,12,col,pale,2) for x,y,col in [(149,111,'#4a8394'),(190,83,'#c0885b'),(292,84,'#8d728b'),(337,121,'#547f5e'),(157,175,'#bd8b61'),(333,180,'#5b8c88')])+path('M167 116l54 40m41-52-22 48m59-32-43 30m-97 24 66-20m88 15-76-17',gold,2)
        if kind=='rhizosphere':
            return path('M239 79v72m0 0-45 47m45-47 47 47m-47-47-67 27m67-27 67 27',green,5)+''.join(circle(x,y,8,col,pale,1) for x,y,col in [(137,107,coral),(340,112,c),(150,188,gold),(333,189,'#ac7bac'),(185,86,c),(302,80,coral)])+path('M153 110q34-24 66-7m75 2q25-18 44 8m-163 63q27 23 56 7m56 3q28 22 53 4',gold,2,'stroke-dasharray="4 5"')
        if kind=='mycorrhiza':
            return path('M235 84v92m0 0-39 34m39-34 39 34m-39-34-56 13m56-13 58 13',green,5)+path('M184 188l-34-18m34 18-13 25m115-21 39-19m-39 19 31 28m-126-44-27-35m126 42 27-44',c,2.5,'stroke-dasharray="5 5"')+''.join(circle(x,y,5,gold,gold,1) for x,y in [(149,170),(184,213),(323,168),(310,213)])
        if kind=='nodules':
            return path('M238 82v120m0-78-39 32m39-18 40 25m-40-41-67 48m67 0 70-40',green,5)+''.join(circle(x,y,13,'#cf9666',pale,2) for x,y in [(199,136),(278,151),(171,170),(308,132)])+''.join(circle(x,y,4,c,c,1) for x,y in [(194,133),(202,139),(273,150),(281,154),(169,168),(308,130)])
    if kind in ('stem','meristem','rings'):
        if kind=='rings':
            return '<circle cx="239" cy="146" r="72" fill="#775b44" stroke="#f7ecd2" stroke-width="3"/><circle cx="239" cy="146" r="59" fill="#a57b52" stroke="#e8cf91" stroke-width="3"/><circle cx="239" cy="146" r="45" fill="#765941" stroke="#f7ecd2" stroke-width="2"/><circle cx="239" cy="146" r="31" fill="#a87d4f" stroke="#e8cf91" stroke-width="3"/><circle cx="239" cy="146" r="16" fill="#755941" stroke="#f7ecd2" stroke-width="2"/>'+path('M239 74v-19m-8 9 8-9 8 9',green,3)
        if kind=='meristem':
            return path('M240 197V94m-9 14 9-14 9 14M240 139l-53-35m53 35 52-36',green,6)+circle(240,88,13,coral,pale,2)+circle(183,100,11,gold,pale,2)+circle(297,100,11,c,pale,2)+path('M188 178h104m-104 9h104',gold,3)+''.join(circle(x,188,4,coral,coral,1) for x in (202,224,246,268,286))
        return path('M240 204V88m-8 15 8-15 8 15M240 126l-58-27m58 27 58-29m-58 47-55 27m55-27 59 28',green,7)+''.join(circle(240,y,8,gold,pale,2) for y in (109,145,183))+circle(182,99,13,c,pale,2)+circle(298,97,13,coral,pale,2)
    if kind in ('phototropism','gravitropism','hormones','photoperiod','defense','xerophyte','aquatic','epiphyte','parasite','carnivory','drought'):
        if kind=='phototropism':
            return circle(125,104,24,gold,pale,2)+path('M150 104h41m-10-8 10 8-10 8M150 121h41',gold,3)+path('M240 198v-49q0-19 18-31 13-9 33-9m-9-7 9 7-9 7',green,6)+path('M240 149l-35-31',c,3)+circle(241,150,8,coral)
        if kind=='gravitropism':
            return path('M185 92v71m-7-10 7 10 7-10m54-61v68m-8-12 8 12 8-12m54-56v-63m-8 10 8-10 8 10',gold,3)+path('M185 162l-28 34m28-34 30 34m69-135v35l-26 31m26-31 26 31',green,5)+path('M115 92h250',c,2,'stroke-dasharray="5 6"')
        if kind=='hormones':
            return ''.join(circle(x,y,17,col,pale,2) for x,y,col in [(148,105,coral),(240,87,gold),(333,110,c),(190,174,'#8d6c9c'),(286,178,green)])+path('M164 111l59-19m33 0 61 15m-164 12 30 40m107-33-49 40m-61 13h91',pale,2.5)+path('M135 208q104 25 208 0',c,3)
        if kind=='photoperiod':
            return circle(157,110,28,gold,pale,2)+circle(321,110,25,'#547581',pale,2)+''.join(circle(x,y,2,pale,pale,1) for x,y in [(313,104),(329,118),(326,99)])+path('M118 177q51-43 103 0t103 0',c,4)+path('M115 198h247m-247-6v12m247-12v12',pale,2)+circle(240,156,8,coral)
        if kind=='defense':
            return '<path d="M111 179Q163 86 346 99Q322 187 111 179Z" fill="url(#leaf-a)" stroke="#f7ecd2" stroke-width="3"/>'+path('M117 178Q230 142 339 102',gold,3)+path('M168 159l-13-25m67 4-7-26m60 12 6-28m31 15 17-21',coral,4)+''.join(circle(x,y,6,col,pale,1) for x,y,col in [(146,105,c),(300,177,gold),(362,137,coral),(196,90,'#9f77a3')])
        if kind=='xerophyte' or kind=='drought':
            return path('M240 199V98m0 51q-41 0-41-30m41 30q40 0 40-35m-40 58q-32 0-32-25m32 25q32 0 32-25',green,8)+circle(240,89,13,gold,pale,2)+path('M178 205h124',pale,3)+''.join(path(f'M{x} 113v17m-7-8 7 8 7-8',c,2) for x in (175,305,334))
        if kind=='aquatic':
            return path('M100 177q35-9 70 0t70 0 70 0 70 0',c,4)+path('M240 177v-63m0 42-43-32m43 21 45-28',green,6)+''.join(path(f'M{x} 83v58m-8-11 8 11 8-11',gold,2) for x in (143,331))+circle(240,105,8,coral)
        if kind=='epiphyte':
            return path('M113 111q53-26 106 0t108 0',gold,14)+path('M239 118v41m0 0-28 26m28-26 31 29m-31-29-49 15m49-15 48 14',green,5)+path('M211 184l-16 16m74-7 17 13m-68-20-4 25m66-19 8 22',c,2.5)
        if kind=='parasite':
            return path('M190 85v117m-8-15 8 15 8-15',green,10)+path('M260 194q-24-67 8-94t33 17q-20 38-1 77',coral,5)+path('M259 143l-45 10m47 3 39 6m-42-1-24 25',gold,4)+circle(213,153,7,c,pale,1)+circle(302,151,7,c,pale,1)
        if kind=='carnivory':
            return path('M240 196V147m0 0q-55-37-59 4t59 11q55-37 59 4t-59 11',green,6)+path('M181 151q23-27 59-4v36q-35 20-59-4m118-24q-23-27-59-4v36q35 20 59-4',gold,3)+''.join(path(f'M{x} {y}l-8 -9m8 9 8-9',pale,2) for x,y in [(193,145),(210,159),(287,145),(270,159)])+circle(240,162,7,coral)
    if kind in ('alternation','moss','fern','seedplants','cone','angiosperm','flower','pollination','fertilization','seed','germination','dormancy','fruit','dispersal','vegetative','movement','abscission','symbiosis','diversity'):
        if kind in ('alternation','moss'):
            return art('cycle',i)+path('M239 110v-18m-7 8 7-8 7 8M333 130l-16 7m11-1 5 1-1-5',c,2.5)
        if kind=='fern':
            out=path('M239 198V101',green,5)+''.join(path(f'M239 {190-j*17}l{-48+j*2} {-18}m48 18 48 -18',c,3) for j in range(1,6))+circle(145,165,26,'#826c82',pale,2)+path('M127 166q18-24 36 0m-18-26v26',gold,2)+''.join(circle(x,y,4,coral,pale,1) for x,y in [(204,75),(226,68),(249,72),(272,79)])
            return out
        if kind=='seedplants':
            return circle(151,141,27,'#617f67',pale,2)+circle(329,141,30,'#a37553',pale,2)+path('M183 141h111m-12-8 12 8-12 8',gold,3)+path('M329 113v56m-16-28h32',pale,2)+circle(329,141,10,coral,pale,1)
        if kind=='cone':
            out=path('M158 83v120m0 0 44 0m-44-14 42 0m-42-15 42 0m-42-15 42 0m-42-15 42 0m0-44v120',green,4)
            for y in (98,122,146,170,194): out+=path(f'M200 {y}l25 -12m-25 12 25 12',gold,3)+circle(231,y,5,coral,pale,1)
            return out+path('M252 140h42m-10-8 10 8-10 8',c,3)+circle(326,141,19,'#b8875b',pale,2)+path('M312 141h28m-14-14v28',pale,2)
        if kind in ('angiosperm','flower','pollination','fertilization'):
            if kind=='pollination':
                return '<path d="M144 147q-27-30-50-4 20 25 50 4m0 0q27-30 50-4-20 25-50 4" fill="#c78164" stroke="#f7ecd2" stroke-width="2.5"/>'+circle(144,147,8,gold)+ '<path d="M334 147q-27-30-50-4 20 25 50 4m0 0q27-30 50-4-20 25-50 4" fill="#8a6b9e" stroke="#f7ecd2" stroke-width="2.5"/>'+circle(334,147,8,gold)+path('M190 121q43-45 93 0m-10-1 10 0-3-10',c,3,'stroke-dasharray="5 5"')+circle(239,117,7,coral)
            if kind=='fertilization':
                return rect(191,91,98,116,'#395e54',pale,2,34)+circle(240,122,16,coral,pale,2)+circle(222,166,7,c,pale,1)+circle(258,166,7,gold,pale,1)+path('M222 159l15-24m21 24-15-24',pale,2.5)+circle(240,187,13,'#8e7397',pale,2)
            if kind=='angiosperm':
                return art('flower',i)+rect(224,164,32,39,'#a36c4f',pale,2,6)+circle(240,182,8,gold,pale,1)
            # flower top/longitudinal organization
            out=''
            for j in range(8):
                a=j*math.pi/4
                polar=lambda radius,angle:(240+radius*math.cos(angle),144+radius*math.sin(angle))
                points=[polar(12,a-.20),polar(34,a-.42),polar(49,a),polar(34,a+.42),polar(12,a+.20)]
                out+=f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x,y in points)}" fill="{["#ad796e","#78986c","#c08c5d","#8975a1"][j%4]}" stroke="#f7ecd2" stroke-width="1.8" stroke-linejoin="round"/>'
            out+=circle(240,144,14,gold,pale,2)+path('M240 144v-65m-8 13 8-13 8 13m0 52 34-23m-8-1 8 1-2 8',c,3)
            return out
        if kind=='seed':
            return '<path d="M240 83C334 83 340 180 240 204 142 182 145 84 240 83Z" fill="#936744" stroke="#f7ecd2" stroke-width="3"/><path d="M240 95Q199 116 207 155t34 37q30-18 8-48-11-14-9-32" fill="#e9cc8d" stroke="#fff0d5" stroke-width="2.5"/>'+path('M242 179l-14 22m14-22 18 7',green,3)+circle(261,118,11,coral,pale,1.5)
        if kind in ('germination','dormancy'):
            return '<path d="M109 177h262" stroke="#a67b58" stroke-width="12"/><path d="M110 183h260" stroke="#d5b783" stroke-width="2"/>'+path('M240 178v-52m0 0q-28-29-47-7 15 28 47 18m0-11q28-29 47-7-15 28-47 18m0 8-21 24m21-24 21 24',green,4)+circle(240,120,7,gold,pale,1)+circle(145,164,12,'#a57550',pale,2)+circle(334,164,12,'#a57550',pale,2)+path('M140 140q-9-13 0-21m-5 8 5-8 5 8',c,2)
        if kind=='dormancy': return circle(240,145,42,'#8e654d',pale,3)+path('M240 108v35m0 0-17 19m17-19 19 17',gold,4)+path('M176 146h-28m8-8-8 8 8 8m128-8h28m-8-8 8 8-8 8',c,3)
        if kind=='fruit':
            return '<path d="M240 104q-61-34-84 21-18 53 37 76 25 7 47-15 22 22 47 15 55-23 37-76-23-55-84-21Z" fill="#ad624f" stroke="#f7ecd2" stroke-width="3"/><path d="M240 104q-2-28 15-36" stroke="#a87b4e" stroke-width="7" fill="none"/>'+circle(213,155,8,gold,pale,1)+circle(240,168,8,gold,pale,1)+circle(268,154,8,gold,pale,1)+path('M217 159l19-26m28 21-19-21',pale,1.5)
        if kind=='dispersal':
            return circle(139,145,12,'#9e704a',pale,2)+circle(240,145,12,'#9e704a',pale,2)+circle(340,145,12,'#9e704a',pale,2)+path('M156 145h62m-10-8 10 8-10 8M258 145h61m-10-8 10 8-10 8',c,3,'stroke-dasharray="5 5"')+path('M139 130q-21-31-42-20m143 7q18-26 40-19m60 38q20-29 42-17',gold,2)
        if kind=='vegetative':
            return path('M113 177h252m-252 0v-45m0 45 38-34m51 34 37-44m51 44 39-35',gold,4)+path('M145 143q35-37 68-8t68 0',green,5)+''.join(path(f'M{x} 177v-27m-8 9 8-9 8 9',c,3) for x in (145,213,281,349))+circle(213,133,8,coral,pale,1)
        if kind=='movement':
            return path('M239 201V148m0 0q-36-26-61-7m61 7q36-26 61-7m-61 0q-27-38-53-25m53 25q27-38 53-25',green,5)+path('M148 125q19-32 39 0m106 0q20-32 39 0',c,3)+circle(239,147,10,gold,pale,2)+path('M180 108l-10-16m131 16 10-16',coral,3)
        if kind=='abscission':
            return path('M240 199V94m0 25-47-25m47 25 47-25',gold,5)+path('M193 94q-32-19-51 9 25 24 51-9m94-1q32-19 51 9-25 24-51-9',green,4)+path('M144 118q-20 25-4 43m-6-11 6 11 7-9M337 117q18 24 4 42m7-10-7 10-7-8',coral,3)+circle(154,179,6,coral,pale,1)+circle(324,178,6,gold,pale,1)
        if kind=='symbiosis':
            return circle(167,145,39,'#587e67',pale,2)+circle(312,145,39,'#806d8e',pale,2)+circle(167,145,13,green,pale,1)+path('M207 132q36-27 65 0m-65 26q36 27 65 0',gold,3,'stroke-dasharray="5 5"')+path('M159 145h16m137 0h16',c,2)
        if kind=='diversity':
            return path('M125 196V147m0 0-29-23m29 23 29-23m70 72v-71m0 34-23-22m23 22 24-22m70 59V123m0 73-23-27m23 27 24-27',green,5)+circle(125,113,15,'#789966',pale,2)+''.join(circle(x,y,12,col,pale,1) for x,y,col in [(223,105,coral),(294,96,gold),(365,103,c)])+path('M100 204h280',pale,2)
    # The fallback is never expected; it remains a safe, distinct abstract botanical motif.
    return path('M240 203V108m0 39q-55-46-87-7 28 38 87 7m0-22q50-49 86-9-25 42-86 9',green,5)+circle(240,101,13,gold,pale,2)


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--batch',type=int,choices=range(1,6),required=True);args=parser.parse_args()
    OUT.mkdir(parents=True,exist_ok=True);start=(args.batch-1)*10
    for i in range(start,start+10):
        slug,title,desc,labels,kind=D[i]; number=i+1; ident=f'plt-{number:03d}-{slug}'
        art_svg=art(kind,i)
        left_y=31+(i*29+23)%160; right_y=33+(i*47+101)%160
        accents=(f'<path d="M42 {left_y+30}L58 {left_y+16}L71 {left_y+2}M51 {left_y+22}L47 {left_y+9}L60 {left_y+15}M60 {left_y+14}L72 {left_y+5}L69 {left_y+20}Z" fill="none" stroke="#9ce7ed" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" opacity=".9"/>'
                 f'<path d="M438 {right_y+31}L422 {right_y+16}L409 {right_y+2}M429 {right_y+23}L433 {right_y+10}L420 {right_y+15}M420 {right_y+14}L408 {right_y+5}L411 {right_y+20}Z" fill="none" stroke="#f0d18a" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" opacity=".9"/>')
        x=190+(i%4)*21; y=218
        platform=tile(x,y,58,11,('#b4aa78','#75815a','#51634e'))+tile(min(354,x+47),y,54,11,('#d0bd80','#8a7352','#65534b'))
        motion=f'<path d="M{122+(i%5)*43} {112+(i%3)*12}h{28+(i%4)*9}m-8-7 8 7-8 7" fill="none" stroke="#b8e8a2" stroke-width="2.6" stroke-dasharray="4 8" class="atlas-motion"/>'
        labels_svg=''.join(f'<text x="{cx}" y="267" text-anchor="middle" fill="{col}" font-family="Arial, Helvetica, sans-serif" font-size="18" font-weight="700">{escape(label)}</text>' for cx,col,label in zip((110,240,370),('#ffe2a1','#9ce7ed','#ffc0a4'),labels.split('|')))
        svg=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 300" preserveAspectRatio="xMidYMid meet" data-safe-margin="8%" data-depth-pass="1" data-depth-gradient-count="4" data-isometric-scene="true"><title>PLT-{number:03d} — {escape(title)}</title><desc>{escape(desc)}</desc>{STYLE}{DEFS}<g class="depth-scene" data-safe-bounds="40 24 400 252"><ellipse class="depth-ground-shadow" cx="240" cy="237" rx="172" ry="2.2" fill="#01070c" opacity=".82"/>{platform}{accents}{art_svg}{motion}</g>{labels_svg}</svg>'''
        root=ET.fromstring(svg);ET.register_namespace('', 'http://www.w3.org/2000/svg')
        for node in root.iter():
            if node.tag.endswith('}path') and 'd' in node.attrib: node.set('d',_absolute_path(node.attrib['d']))
        svg=ET.tostring(root,encoding='unicode')
        meta={'id':ident,'title_fr':f'PLT-{number:03d} — {title}','domain_id':'plants','description_fr':desc,'triggers':list(dict.fromkeys([title.casefold(),f'{title.casefold()} plantes botanique',slug.replace('-',' ')])),'svg':f'holograms/{ident}.svg','research_report':f'../../docs/reports/DOMAIN-10-RESEARCH-BATCH-{args.batch:02d}.md','animation_description_fr':f'Le motif animé illustre lentement le processus associé à {title.casefold()}.'}
        (OUT/f'{ident}.svg').write_text(svg,encoding='utf-8');(OUT/f'{ident}.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    records=[]
    for p in sorted(OUT.glob('plt-*.json')):
        m=json.loads(p.read_text());records.append({'metadata':f'holograms/{p.name}','svg':m['svg']})
    if records:
        manifest={'domain_id':'plants','version':'0.1.0','research_report':'../../docs/reports/DOMAIN-10-TOPICS.md','holograms':records}
        (DOMAIN/'manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(f'PLT-{start+1:03d}–PLT-{start+10:03d} générés; {len(records)} sujet(s) au manifeste')

if __name__=='__main__':main()
