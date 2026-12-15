#!/usr/bin/env python3
"""Generate original, researched isometric scenes for HIS-011–020."""
from __future__ import annotations
import json
from pathlib import Path
import xml.etree.ElementTree as ET
from svgpathtools import parse_path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1]
DOMAIN = ROOT / "domains/007-histoire"
OUT = DOMAIN / "holograms"
REPORT = "../../docs/reports/DOMAIN-7-RESEARCH-BATCH-02.md"
DEFS = '''<defs>
<linearGradient id="sand" x2=".8" y2="1" data-volume-tone-count="3"><stop stop-color="#fff0bd"/><stop offset=".48" stop-color="#d7a85f"/><stop offset="1" stop-color="#876045"/></linearGradient>
<linearGradient id="brick" x2="0" y2="1" data-volume-tone-count="3"><stop stop-color="#ffd99a"/><stop offset=".48" stop-color="#d17a55"/><stop offset="1" stop-color="#67384b"/></linearGradient>
<linearGradient id="stone" x2=".8" y2="1" data-volume-tone-count="3"><stop stop-color="#f2dfbc"/><stop offset=".48" stop-color="#aa9077"/><stop offset="1" stop-color="#554957"/></linearGradient>
<linearGradient id="teal" x2="0" y2="1" data-volume-tone-count="3"><stop stop-color="#c9ffef"/><stop offset=".48" stop-color="#45aaa0"/><stop offset="1" stop-color="#155064"/></linearGradient>
<linearGradient id="blue" x2="0" y2="1"><stop stop-color="#9ce7ed"/><stop offset="1" stop-color="#334f88"/></linearGradient>
</defs><style>@keyframes drift{to{stroke-dashoffset:-28}}.atlas-motion{animation:drift 8s linear infinite}.atlas-motion-off .atlas-motion{animation:none!important}</style>'''

def box(cx,y,w,h,top='url(#sand)',front='url(#brick)',side='url(#stone)'):
    d=w*.57735; y=max(y,65+d/2); y=min(y,225-d/2-h)  # keep the volume between heading and footer
    a=(cx-w/2,y); b=(cx,y-d/2); c=(cx+w/2,y); z=(cx,y+d/2)
    p=lambda q:' '.join(f'{x:.1f},{yy:.1f}' for x,yy in q)
    attr='stroke="#fff0d5" stroke-width="1.5" stroke-linejoin="round" data-iso-face="true"'
    return (f'<polygon points="{p((a,b,c,z))}" fill="{top}" {attr} data-iso-orientation="top"/>'
            f'<polygon points="{p((a,z,(z[0],z[1]+h),(a[0],a[1]+h)))}" fill="{front}" {attr} data-iso-orientation="front"/>'
            f'<polygon points="{p((z,c,(c[0],c[1]+h),(z[0],z[1]+h)))}" fill="{side}" {attr} data-iso-orientation="side"/>')

# (number, slug, title, desc, labels, artwork, motion)
ITEMS = [
(11,'kerma-royaumes-nubie','Kerma et les royaumes de Nubie','La Deffufa occidentale en brique crue domine un centre urbain de Kerma; une poterie rouge à bord noir rappelle une tradition céramique nubienne.','Kerma|Brique crue|Céramique',
 box(240,184,160,20,'#d6ae70','#925845','#62434b')+box(240,130,114,52,'url(#sand)','#a75f4d','#70464b')+box(240,105,82,28,'#f6d895','#b46c54','#774851')+
 '<path d="M202 148v-35l38-21 38 21v35m-70-30h64m-58 15h52" fill="#70464b" stroke="#ffe6b6" stroke-width="2"/><path d="M316 163q24-11 42 0v25q-19 12-42 0z" fill="#9c3f35" stroke="#fff0d5" stroke-width="2"/><ellipse cx="337" cy="163" rx="21" ry="8" fill="#312f3e" stroke="#fff0d5" stroke-width="2"/><path d="M320 174q17 8 34 0" fill="none" stroke="#e8b56a" stroke-width="3"/><path d="M134 195l32-19 33 19-32 19z" fill="#b77954" stroke="#ffe7bd" stroke-width="2"/>', '<path d="M123 204C158 187 178 173 205 158" fill="none" stroke="#9ce7ed" stroke-width="2.4" stroke-dasharray="5 8" class="atlas-motion"/>'),
(12,'hattusa-capitale-hittite','Hattusa, capitale hittite','Une porte fortifiée entre tours de pierre et deux lions sculptés évoque les entrées monumentales de Hattusa, capitale hittite en Anatolie.','Hattusa|Rempart|Porte des Lions',
 box(240,190,160,22,'#d9c39e','#7f6559','#504956')+box(155,140,70,56,'url(#stone)','#8a7366','#5a5058')+box(325,140,70,56,'url(#stone)','#8a7366','#5a5058')+
 '<path d="M205 188v-70q0-38 35-38t35 38v70z" fill="#302f3d" stroke="#fff0d5" stroke-width="3"/><path d="M207 118h66M214 104h52M220 92h40" stroke="#e9d6b5" stroke-width="3"/><g fill="#c6a983" stroke="#fff0d5" stroke-width="2"><path d="M153 155q-4-22 10-29l8 7 9-8 7 10-3 20-12 10-15-3z"/><path d="M295 155q-4-22 10-29l8 7 9-8 7 10-3 20-12 10-15-3z"/></g><path d="M164 143h12m-12 7h13m129-7h12m-12 7h13" stroke="#d2b58a" stroke-width="3"/><path d="M96 197l46-30m196 0 46 30" fill="none" stroke="#d4c29f" stroke-width="5"/>', '<path d="M100 205C150 177 181 157 213 136" fill="none" stroke="#9ce7ed" stroke-width="2.4" stroke-dasharray="5 8" class="atlas-motion"/>'),
(13,'navigation-reseaux-pheniciens','Navigation et réseaux phéniciens','Un navire marchand à voile transporte amphores entre cités côtières du Levant; les échanges maritimes relient des ports sans former un empire unique.','Ports|Navire|Échanges',
 '<path d="M93 192l290-5-35 37H134z" fill="#a5534a" stroke="#fff0d5" stroke-width="2"/><path d="M135 190l19 20m34-20 18 20m31-20 18 20m35-20 18 20m29-20 18 20" stroke="#ffd99a" stroke-width="2"/><path d="M238 76v111" stroke="#e6d2ac" stroke-width="6"/><path d="M232 87L151 165h81z" fill="url(#sand)" stroke="#fff0d5" stroke-width="2"/><path d="M245 91l74 70h-74z" fill="url(#teal)" stroke="#fff0d5" stroke-width="2"/><path d="M177 179q12-28 23 0m29 0q12-34 24 0m27 0q12-26 24 0" fill="#ba7252" stroke="#fff0d5" stroke-width="2"/><path d="M102 184v-28l18-14 18 14v28m211 0v-34l21-15 21 15v34" fill="#6d4a4d" stroke="#fff0d5" stroke-width="2"/><path d="M94 223q32 10 64 0m30 0q32 10 64 0m31 0q32 10 64 0" fill="none" stroke="#9ce7ed" stroke-width="3"/>', '<path d="M110 232C165 245 218 245 268 232" fill="none" stroke="#9ce7ed" stroke-width="2.4" stroke-dasharray="5 8" class="atlas-motion"/>'),
(14,'institutions-democratie-athenienne','Institutions de la démocratie athénienne','Gradins de la Pnyx font face à une estrade d’orateur; l’Assemblée réunissait des hommes citoyens, tandis que femmes, esclaves et étrangers en étaient exclus.','Pnyx|Assemblée|Citoyenneté limitée',
 box(240,208,160,15,'#a88e77','#62515a','#403c49')+'<path d="M123 188q117-95 234 0" fill="#49404a" stroke="#fff0d5" stroke-width="2"/><path d="M141 184q99-75 198 0m-175 1q76-57 152 0m-128 1q52-39 104 0" fill="none" stroke="#dfc89f" stroke-width="5"/><path d="M217 150l23-19 23 19v28h-46z" fill="#bd8858" stroke="#fff0d5" stroke-width="2"/><path d="M223 150h34m-27 0v28m20-28v28" stroke="#d2b58a" stroke-width="2"/><g fill="#d8bd8e" stroke="#fff0d5" stroke-width="1.5"><circle cx="169" cy="165" r="5"/><circle cx="191" cy="151" r="5"/><circle cx="289" cy="165" r="5"/><circle cx="267" cy="151" r="5"/></g><path d="M154 197l-18 12m190-12 18 12" stroke="#9ce7ed" stroke-width="3"/>', '<path d="M172 164C203 144 276 144 307 164" fill="none" stroke="#9ce7ed" stroke-width="2.4" stroke-dasharray="5 8" class="atlas-motion"/>'),
(15,'routes-provinces-achemenides','Routes et provinces achéménides','Un réseau de relais et de coursiers relie des provinces à un centre administratif; il évoque les communications de l’empire achéménide sans figer ses frontières.','Relais|Coursiers|Provinces',
 box(240,201,160,18,'#d6ae70','#8c634e','#584551')+box(240,126,96,28,'#f4d28c','#a76650','#69434d')+box(129,163,59,30,'#e9ca92','#94594d','#5b414b')+box(348,163,59,30,'#e9ca92','#94594d','#5b414b')+
 '<path d="M99 214q43-48 86-41t55-27q39 43 69 27t73 41" fill="none" stroke="#e9cb8c" stroke-width="8"/><path d="M99 214q43-48 86-41t55-27q39 43 69 27t73 41" fill="none" stroke="#d2b58a" stroke-width="2" stroke-dasharray="5 8"/><path d="M223 117v-29l17-14 17 14v29m-22-15h12" fill="#83514b" stroke="#fff0d5" stroke-width="2"/><g fill="#d8b776" stroke="#fff0d5" stroke-width="1.5"><circle cx="183" cy="168" r="5"/><circle cx="270" cy="151" r="5"/></g><path d="M177 177l-8 12m8-12 11 8m82-23-9 12m9-12 11 8" stroke="#fff0d5" stroke-width="2"/>', '<path d="M112 202C153 170 188 180 216 144" fill="none" stroke="#9ce7ed" stroke-width="2.4" stroke-dasharray="5 8" class="atlas-motion"/>'),
(16,'edits-ashoka-piliers','Édits d’Ashoka et empire Maurya','Un pilier de grès poli porte une inscription en lignes; les édits d’Ashoka furent gravés sur des piliers et des rochers, avec des textes variant selon les lieux.','Pilier|Brahmi|Grès poli',
 box(240,205,160,18,'#d4bd97','#847364','#514b52')+'<path d="M205 197l8-106q27-19 54 0l8 106z" fill="url(#stone)" stroke="#fff0d5" stroke-width="2.5"/><ellipse cx="240" cy="91" rx="27" ry="10" fill="#e5d4b5" stroke="#fff0d5" stroke-width="2"/><path d="M217 85q23-17 46 0l-5 11h-36z" fill="#b78c58" stroke="#fff0d5" stroke-width="2"/><path d="M227 76q13-12 26 0m-24 0h22" fill="none" stroke="#fff0d5" stroke-width="2"/><g stroke="#554b4c" stroke-width="2"><path d="M220 116h39m-40 11h40m-41 11h42m-42 11h42m-43 11h44m-44 11h44"/></g><path d="M224 115v3m8-3v3m8-3v3m8-3v3m8-3v3m-25 9v3m11-3v3m10-3v3m-14 9v3m10-3v3" stroke="#fff0d5" stroke-width="1.4"/>', '<path d="M225 120C237 116 249 116 258 120" fill="none" stroke="#9ce7ed" stroke-width="2.4" stroke-dasharray="4 8" class="atlas-motion"/>'),
(17,'han-administration-echanges','Administration Han et échanges eurasiatiques','Un relais Han, un rouleau de lamelles de bois et une caravane suggèrent l’administration et les circulations par étapes; les échanges reliaient des réseaux divers.','Relais|Registre|Échanges',
 box(240,192,160,18,'#c79c63','#855749','#55414b')+box(240,132,100,47,'#f0ce91','#9c5e4d','#62414b')+'<path d="M205 135v-37l35-23 35 23v37m-70-23h70" fill="#895247" stroke="#fff0d5" stroke-width="2"/><path d="M223 132v-32h34v32" fill="#312f3d" stroke="#ffe9c5" stroke-width="2"/><g fill="#d6a36b" stroke="#fff0d5" stroke-width="1.5"><path d="M127 185q4-21 18-23l15 6 9 17z"/><path d="M169 184q4-21 18-23l15 6 9 17z"/><circle cx="140" cy="190" r="6"/><circle cx="181" cy="190" r="6"/></g><path d="M307 145l51 28m-48-34 52 28m-54-23 52 28" stroke="#e8cf9a" stroke-width="4"/><path d="M310 139q19-12 39 0v34q-20 12-39 0z" fill="#9d694c" stroke="#fff0d5" stroke-width="2"/><path d="M95 212q54 12 108 0m70 0q54 12 108 0" stroke="#9ce7ed" stroke-width="2" fill="none"/>', '<path d="M101 211C151 220 184 220 221 209" fill="none" stroke="#9ce7ed" stroke-width="2.4" stroke-dasharray="5 8" class="atlas-motion"/>'),
(18,'numeration-manuscrit-bakhshali','Numération et mathématiques en Inde classique','Un feuillet fragmentaire d’écorce de bouleau montre des nombres de position et un point marqueur; les datations de 2024 concernent l’écorce, non l’encre ou l’invention du zéro.','Bouleau|Position|Point marqueur',
 '<path d="M149 100l164-18 31 115-168 20z" fill="#d6ad70" stroke="#fff0d5" stroke-width="2.5"/><path d="M164 111l138-15 20 88-141 15z" fill="#f0d39b" stroke="#9f704e" stroke-width="2"/><path d="M176 126l110-12m-105 26 116-12m-110 27 116-12m-110 27 108-11" stroke="#99684a" stroke-width="2"/><g fill="#4d3e45"><circle cx="186" cy="121" r="4"/><circle cx="204" cy="121" r="4"/><circle cx="224" cy="121" r="4"/><circle cx="253" cy="121" r="4"/><circle cx="186" cy="148" r="4"/><circle cx="214" cy="148" r="4"/><circle cx="253" cy="148" r="4"/><circle cx="186" cy="175" r="4"/><circle cx="209" cy="175" r="4"/><circle cx="240" cy="175" r="4"/><circle cx="267" cy="175" r="4"/></g><circle cx="245" cy="137" r="4" fill="#302f3d"/><path d="M164 202l-12 18 171-18" fill="#9d704f" stroke="#fff0d5" stroke-width="2"/><path d="M328 112l10 8m-8 9 10 8m-8 9 10 8" stroke="#fff0d5" stroke-width="2"/><path d="M111 102l27-13 18 22-27 14z" fill="#c99b62" stroke="#fff0d5" stroke-width="2"/><path d="M118 103l26 14m-20-21 19 19" stroke="#d2b58a" stroke-width="2"/><path d="M353 166l19-8 13 10-20 9z" fill="#9c6d50" stroke="#fff0d5" stroke-width="2"/>', '<path d="M200 138C225 134 251 131 275 128" fill="none" stroke="#9ce7ed" stroke-width="2.4" stroke-dasharray="4 8" class="atlas-motion"/>'),
(19,'republique-romaine-forum','République romaine et espaces civiques','Une maquette du Forum distingue l’espace ouvert du Comitium et le bâtiment de la Curie; ces institutions républicaines évoluèrent et les droits politiques restaient inégaux.','Forum|Comitium|Curie',
 box(240,203,160,17,'#d5bd91','#82634f','#56424c')+box(153,147,92,48,'#e3cca0','#9a694e','#68484e')+box(324,140,78,55,'#e1c99b','#9a694e','#68484e')+'<path d="M112 197l48-29 49 29m-85-5v-25m22 25v-25m22 25v-25m22 25v-25" fill="#c69d6b" stroke="#fff0d5" stroke-width="2"/><path d="M290 137v-26h46v26m-54 0h62m-54-27 23-20 23 20" fill="#bc8b5f" stroke="#fff0d5" stroke-width="2"/><path d="M246 151l45-26 46 26-46 26z" fill="#59444b" stroke="#fff0d5" stroke-width="2"/><path d="M246 151l45 26v14l-45-26zM291 177l46-26v14l-46 26z" fill="#82604e" stroke="#fff0d5" stroke-width="1.5"/><g fill="#dfc99f"><circle cx="258" cy="149" r="3"/><circle cx="274" cy="140" r="3"/><circle cx="292" cy="150" r="3"/><circle cx="309" cy="160" r="3"/></g>', '<path d="M132 209C175 222 228 218 267 195" fill="none" stroke="#9ce7ed" stroke-width="2.4" stroke-dasharray="5 8" class="atlas-motion"/>'),
(20,'via-appia-ingenierie-routiere','Routes, ponts et infrastructures romaines','Une chaussée en pierre s’éloigne entre bordures; une coupe révèle des couches de fondation et un caniveau, exemple d’ingénierie routière sans prétendre à une coupe universelle.','Via Appia|Fondations|Drainage',
 '<path d="M198 91h84l106 111H92z" fill="#71636a" stroke="#fff0d5" stroke-width="2"/><path d="M210 104h60l90 86H120z" fill="#b69d7a" stroke="#fff0d5" stroke-width="2"/><g fill="#c9b58e" stroke="#514851" stroke-width="1.5"><path d="M116 115h68l-10 15h-68z"/><path d="M193 115h67v15h-67z"/><path d="M270 115h82l-10 15h-82z"/><path d="M128 139h71l-10 15h-71z"/><path d="M210 139h69v15h-69z"/><path d="M289 139h69l-10 15h-69z"/></g><path d="M95 202h290v16H95z" fill="#d7a85f" stroke="#fff0d5" stroke-width="2"/><path d="M95 219h290v13H95z" fill="#98604c" stroke="#fff0d5" stroke-width="2"/><path d="M95 233h290v12H95z" fill="#55404a" stroke="#fff0d5" stroke-width="2"/><path d="M116 195v50m248-50v50" stroke="#9ce7ed" stroke-width="3"/><path d="M355 188v-44m-7 0h14m-14 44h14" stroke="#fff0d5" stroke-width="2"/>', '<path d="M132 111C158 146 176 173 196 197" fill="none" stroke="#9ce7ed" stroke-width="2.4" stroke-dasharray="5 8" class="atlas-motion"/>'),
]

ANIM = ['Un repère longe lentement la base du monument vers la poterie, sans clignotement.','Un reflet se déplace lentement le long du passage de la porte.','Un tracé doux suit lentement la route maritime entre les ports.','Un repère suit lentement la courbe des gradins vers l’estrade.','Un filet lumineux progresse lentement le long du réseau de relais.','Un reflet discret parcourt une ligne gravée, sans pulsation.','Un repère suit lentement le chemin vers le relais.','Un point de lumière glisse lentement le long de la ligne de chiffres.','Un tracé lent relie la place ouverte à la Curie.','Un repère parcourt lentement la chaussée vers l’horizon.']

def normalize(svg):
    ns="http://www.w3.org/2000/svg"
    ET.register_namespace("", ns)
    root=ET.fromstring(svg)
    for node in root.iter(f"{{{ns}}}path"):
        node.set("d", parse_path(node.attrib["d"]).d())
    return ET.tostring(root, encoding="unicode")

DISPLAY = {11:"Kerma et Nubie",12:"Porte de Hattusa",13:"Réseaux phéniciens",14:"Assemblée à la Pnyx",15:"Routes achéménides",16:"Édits d’Ashoka",17:"Réseaux Han",18:"Manuscrit de Bakhshali",19:"Forum romain",20:"Voie Appienne"}
EXTRAS = {
14: box(240,185,44,18,'#e5cf9c','#9e7655','#624b50'),
16: box(240,192,70,16,'#d7c09a','#887362','#564e54'),
13: box(110,165,48,22,'#dfc58f','#95644f','#57414b') + box(370,165,48,22,'#dfc58f','#95644f','#57414b'),
18: box(110,190,48,19,'#e2c48d','#a67554','#62464b') + box(370,190,48,19,'#e2c48d','#a67554','#62464b'),
20: box(108,190,48,24,'#d9c49c','#847363','#524b51') + box(372,190,48,24,'#d9c49c','#847363','#524b51'),
}
SHORT_LABELS = {11:"Kerma|Deffufa|Poterie",12:"Hattusa|Rempart|Lions",13:"Phéniciens|Voile|Ports",14:"Pnyx|Débat|Citoyens",15:"Relais|Provinces|Route",16:"Ashoka|Pilier|Édit",17:"Han|Poste|Échanges",18:"Folio|Chiffres|Zéro",19:"Forum|Curie|Comitium",20:"Appia|Strates|Drainage"}


def main():
    records=[]
    for n,slug,title,desc,labels,art,motion in ITEMS:
        code=f'HIS-{n:03d}'; ident=f'his-{n:03d}-{slug}'
        label_svg=''.join(f'<text x="{x}" y="268" text-anchor="middle" fill="{c}" font-family="Arial, Helvetica, sans-serif" font-size="18" font-weight="700">{escape(t)}</text>' for x,c,t in zip((105,240,375),('#ffe2a1','#9ce7ed','#ffc0a4'),SHORT_LABELS[n].split('|')))
        svg=f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 300" preserveAspectRatio="xMidYMid meet" data-safe-margin="8%" data-depth-pass="1" data-depth-gradient-count="4" data-isometric-scene="true">
<title>{code} — {escape(title)}</title><desc>{escape(desc)}</desc>{DEFS}<g class="depth-scene" data-safe-bounds="40 24 400 252"><text x="240" y="48" text-anchor="middle" fill="#effcff" font-family="Arial, Helvetica, sans-serif" font-size="18" font-weight="700">{code} · {escape(DISPLAY[n])}</text><ellipse class="depth-ground-shadow" cx="240" cy="238" rx="184" ry="2.4" fill="#01070c" opacity=".88"/>{EXTRAS.get(n, '')}{art}{motion}</g>{label_svg}</svg>'''
        meta={'id':ident,'title_fr':f'{code} — {title}','domain_id':'history','description_fr':desc,'triggers':[title.lower(),f'{title.lower()} histoire civilisation',slug.replace('-',' ')],'svg':f'holograms/{ident}.svg','research_report':REPORT,'animation_description_fr':ANIM[n-11]}
        (OUT/f'{ident}.svg').write_text(normalize(svg),encoding='utf-8')
        (OUT/f'{ident}.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
        records.append({'metadata':f'holograms/{ident}.json','svg':f'holograms/{ident}.svg'})
    records=[{'metadata':f'holograms/{p.stem}.json','svg':f'holograms/{p.stem}.svg'} for p in sorted(OUT.glob('his-*.json')) if (OUT/f'{p.stem}.svg').exists()]
    manifest={'domain_id':'history','version':'0.1.0','research_report':'../../docs/reports/DOMAIN-7-PROGRESS.md','holograms':records}
    (DOMAIN/'manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(f'Créé : {len(records)} hologrammes HIS-011–HIS-020')
if __name__=='__main__': main()
