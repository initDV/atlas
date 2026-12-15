#!/usr/bin/env python3
"""Generate the researched SAN-022–026 educational SVG batch."""
from __future__ import annotations
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; DOMAIN=ROOT/'domains/006-sante'; REPORT='../../docs/reports/DOMAIN-6-RESEARCH-BATCH-06.md'
DEFS='''<defs>
<linearGradient id="teal" x1="0" y1="0" x2="1" y2="1" data-volume-tone-count="3"><stop stop-color="#e1ffff"/><stop offset=".48" stop-color="#55c9cf"/><stop offset="1" stop-color="#14566f"/></linearGradient>
<linearGradient id="blue" x1="0" y1="0" x2="0" y2="1" data-volume-tone-count="3"><stop stop-color="#72d9e1"/><stop offset=".48" stop-color="#286f8c"/><stop offset="1" stop-color="#10273d"/></linearGradient>
<linearGradient id="purple" x1="0" y1="0" x2="0" y2="1" data-volume-tone-count="3"><stop stop-color="#b6d2ff"/><stop offset=".48" stop-color="#4a6695"/><stop offset="1" stop-color="#202945"/></linearGradient>
<linearGradient id="coral" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#fff0d2"/><stop offset=".5" stop-color="#ff927e"/><stop offset="1" stop-color="#783b5e"/></linearGradient>
<linearGradient id="gold" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#fff4c2"/><stop offset="1" stop-color="#e69b45"/></linearGradient>
<linearGradient id="skin" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#ffe3c3"/><stop offset=".5" stop-color="#e7a18a"/><stop offset="1" stop-color="#86506c"/></linearGradient>
<radialGradient id="fruit"><stop stop-color="#ffdc83"/><stop offset="1" stop-color="#de7546"/></radialGradient>
<radialGradient id="cell"><stop stop-color="#ffe2e9"/><stop offset="1" stop-color="#ca7297"/></radialGradient>
</defs>'''
STYLE='<style>@keyframes flow{to{stroke-dashoffset:-24}}.atlas-motion{animation:flow 6s linear infinite}.atlas-motion-off .atlas-motion{animation:none!important}</style>'
FONT='font-family="Arial, Helvetica, sans-serif"'
def iso(cx,y,w,h=9):
 d=w*.57735026919;a=(cx-w/2,y);b=(cx,y-d/2);c=(cx+w/2,y);z=(cx,y+d/2);ad=(a[0],a[1]+h);zd=(z[0],z[1]+h);cd=(c[0],c[1]+h)
 pts=lambda arr:' '.join(f'{x:.1f},{yy:.1f}' for x,yy in arr); common='stroke="#e1ffff" stroke-width="1.1" stroke-linejoin="round" data-iso-face="true" data-volume-tone-count="3"'
 return f'<polygon points="{pts((a,b,c,z))}" fill="url(#teal)" {common}/><polygon points="{pts((a,z,zd,ad))}" fill="url(#blue)" {common}/><polygon points="{pts((z,c,cd,zd))}" fill="url(#purple)" {common}/>'
def txt(x,y,s,c,size=18): return f'<text x="{x}" y="{y}" text-anchor="middle" fill="{c}" {FONT} font-size="{size}" font-weight="700">{s}</text>'
def frame(title,heading,desc,art,labels): return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 300" preserveAspectRatio="xMidYMid meet" data-safe-margin="8%" data-depth-pass="1" data-depth-gradient-count="8" data-isometric-scene="true"><title>{title}</title><desc>{desc}</desc>{STYLE}{DEFS}<g class="depth-scene" data-safe-bounds="40 24 400 252"><text x="240" y="52" text-anchor="middle" fill="#effcff" {FONT} font-size="18" font-weight="700">{heading}</text><ellipse class="depth-ground-shadow" cx="240" cy="236" rx="190" ry="2.4" fill="#01070c" opacity=".9"/>{art}</g>{labels}</svg>'''
# 022: market-style still life plus mineral/vitamin molecular medallions.
a22=iso(123,196,88)+iso(352,196,94)
a22+='''<ellipse cx="120" cy="141" rx="63" ry="27" fill="#d4eef0" stroke="#f0ffff" stroke-width="1.5"/><ellipse cx="120" cy="137" rx="52" ry="20" fill="#f6f0dc" stroke="#fff" stroke-width="1.2"/>
<circle cx="90" cy="132" r="13" fill="url(#fruit)" stroke="#ffe5a2"/><path d="M88 119 Q91 109 99 108 Q98 117 91 121" fill="#70bd86" stroke="#e4ffed"/>
<path d="M104 143 C100 132 108 124 117 130 C122 120 135 127 131 137 C128 148 113 151 104 143Z" fill="#eb6d59" stroke="#ffe1d8" stroke-width="1"/><path d="M105 134 L119 140 L129 132" fill="none" stroke="#ffd3b0" stroke-width="1.2"/>
<path d="M140 128 C154 127 159 137 153 145 C148 152 136 148 135 139 C134 134 136 130 140 128Z" fill="#79b68a" stroke="#e5ffec"/><circle cx="147" cy="137" r="3" fill="#ffedb5"/>
<!-- organic vitamin molecule and elemental mineral ions, separate magnifying lenses -->
<circle cx="239" cy="126" r="34" fill="#1d3948" stroke="#b6eaff" stroke-width="1.6"/><path d="M221 126 L231 109 L250 109 L260 126 L250 143 L231 143 Z" fill="none" stroke="#ffe39a" stroke-width="3"/><circle cx="221" cy="126" r="4" fill="#ffb7a8"/><circle cx="260" cy="126" r="4" fill="#ffb7a8"/><circle cx="240" cy="96" r="3" fill="#67ddff"/>
<circle cx="355" cy="126" r="34" fill="#193344" stroke="#d4c6ff" stroke-width="1.6"/><circle cx="342" cy="122" r="8" fill="#80d5e4" stroke="#efffff"/><circle cx="366" cy="122" r="8" fill="#eab668" stroke="#fff1d2"/><path d="M342 122 L366 122" stroke="#f1ffff" stroke-width="2"/>
<path d="M176 135 C193 128 203 126 211 126 M276 126 L318 126" fill="none" stroke="#a7f1ff" stroke-width="2" stroke-dasharray="4 5" class="atlas-motion"/>
'''
l22=txt(120,259,'Aliments','#effcff')+txt(239,259,'Vitamines','#ffe39a')+txt(355,259,'Minéraux','#d4c6ff')
# 023: mitochondrial cutaway makes the energy-conversion organelle immediately recognizable.
a23=iso(141,198,92)+iso(353,198,92)
a23+='''<path d="M83 126 C83 94 122 76 166 88 C203 98 216 125 195 149 C173 173 123 173 96 153 C87 146 83 137 83 126Z" fill="url(#coral)" stroke="#ffe9da" stroke-width="1.8"/>
<path d="M94 126 C95 102 126 91 160 99 C188 106 200 124 183 141 C166 157 130 160 108 146 C99 141 94 134 94 126Z" fill="#273f68" stroke="#f3d1d4" stroke-width="1.5"/>
<path d="M102 119 C112 105 119 143 130 130 C141 116 147 151 159 136 C169 123 174 144 184 131 M104 132 C113 119 119 151 131 139 C142 127 151 154 161 143 C172 132 177 146 184 138" fill="none" stroke="#ffb7a8" stroke-width="3.5" stroke-linecap="round"/>
<circle cx="112" cy="92" r="4" fill="#ffe39a"/><circle cx="122" cy="88" r="4" fill="#ffe39a"/><circle cx="133" cy="86" r="4" fill="#ffe39a"/>
<path d="M74 117 L99 117" stroke="#67ddff" stroke-width="2.3" stroke-dasharray="4 5" class="atlas-motion"/><path d="M193 126 L227 126" stroke="#ffe39a" stroke-width="2.5" stroke-dasharray="4 5" class="atlas-motion"/>
<!-- ATP icon with three phosphate spheres -->
<path d="M250 111 L266 111 L274 126 L266 141 L250 141 L242 126 Z" fill="#42a7b9" stroke="#e4ffff" stroke-width="1.3"/><circle cx="290" cy="116" r="9" fill="#e5b55f" stroke="#fff0c8"/><circle cx="309" cy="126" r="9" fill="#d99550" stroke="#fff0c8"/><circle cx="290" cy="137" r="9" fill="#c97c53" stroke="#fff0c8"/><path d="M274 126 L281 119 M274 126 L300 126 M274 126 L281 133" stroke="#f1ffff" stroke-width="1.5"/>
<path d="M330 116 L379 116" fill="none" stroke="#a7f1ff" stroke-width="2" stroke-dasharray="3 5"/><circle cx="391" cy="116" r="10" fill="url(#gold)" stroke="#fff2ca"/><path d="M391 133 L391 153" stroke="#ffb7a8" stroke-width="2" stroke-dasharray="3 5"/>

'''
l23=txt(140,259,'Mitochondrie','#ffb7a8')+txt(286,259,'ATP','#ffe39a')+txt(391,259,'Énergie','#a7f1ff')
# 024: three contextual mini-scenes feed a shared water reservoir with multiple exits.
a24=iso(238,176,118)+iso(370,176,74)
a24+='''<!-- three differing contexts: rest, exertion and heat, not a universal intake gauge -->
<circle cx="103" cy="107" r="26" fill="#d8eaff" stroke="#f3f8ff" stroke-width="1.4"/><path d="M91 112 C97 99 113 99 118 111 C115 119 97 121 91 112Z" fill="url(#skin)"/><path d="M91 145 Q103 128 117 145 L121 165 L88 165Z" fill="#4c7298" stroke="#dbeaff"/>
<circle cx="222" cy="105" r="25" fill="#ffddb1" stroke="#fff0dc" stroke-width="1.3"/><path d="M211 110 Q223 96 234 109 Q232 119 216 120Z" fill="url(#skin)"/><path d="M204 145 L219 126 L231 138 L244 125 L252 146" fill="none" stroke="#80d5e4" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/><path d="M213 149 L205 167 M240 147 L247 166" stroke="#d4e9ff" stroke-width="5" stroke-linecap="round"/>
<circle cx="339" cy="105" r="22" fill="#ffd875" stroke="#fff1be" stroke-width="1.2"/><path d="M337 134 C322 139 319 153 331 162 C345 169 356 160 353 148 C351 140 345 136 337 134Z" fill="url(#skin)" stroke="#ffe4d6"/><path d="M329 133 L323 124 M344 132 L350 123" stroke="#67ddff" stroke-width="2"/>
<!-- incoming droplets and distinct urine/skin/breath losses -->
<path d="M156 115 C173 123 183 133 194 145 M269 144 C281 132 293 124 307 119 M359 130 C369 139 375 151 376 165" fill="none" stroke="#67ddff" stroke-width="2.2" stroke-dasharray="4 6" class="atlas-motion"/>
<path d="M112 178 C109 166 110 158 117 154 C124 161 123 170 112 178Z" fill="#a7f1ff" stroke="#eaffff"/><path d="M362 177 C358 166 360 159 367 155 C374 162 373 171 362 177Z" fill="#a7f1ff" stroke="#eaffff"/><path d="M391 93 C383 102 384 110 391 115 C399 110 399 102 391 93Z" fill="#a7f1ff" stroke="#eaffff"/>
<path d="M95 188 C125 187 143 182 158 172" fill="none" stroke="#ffe39a" stroke-width="2" stroke-dasharray="3 5"/>
'''
l24=txt(103,259,'Repos','#d8eaff')+txt(218,259,'Activité','#a7f1ff')+txt(318,259,'Chaleur','#ffe39a')+txt(407,259,'Pertes','#a7f1ff')
# 025: colon loop and inset with water-retaining fiber network and microbes.
a25=iso(164,198,100)+iso(357,198,82)
a25+='''<!-- large intestine framing the small bowel, shown as a thick haustrated loop -->
<path d="M87 111 C87 97 100 90 113 94 C127 98 131 111 128 126 L128 148 C128 160 140 165 152 164 L183 164 C195 164 201 155 199 142 L199 114 C199 100 211 94 224 98 C237 102 240 115 237 128 L234 158 C231 177 215 185 196 185 L145 185 C126 185 111 177 110 160 L110 126 C110 116 102 111 96 116 L96 153" fill="none" stroke="#ff9b8d" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M89 108 C96 100 105 101 112 105 M197 107 C205 100 215 102 222 108 M132 174 C141 179 151 179 159 178" fill="none" stroke="#ffd5c4" stroke-width="2"/>
<!-- zoomed colonic lumen with fibers holding water and commensal microbes -->
<circle cx="356" cy="126" r="49" fill="#182f43" stroke="#d6f6ff" stroke-width="1.6"/><path d="M315 111 C331 98 344 101 356 111 C367 122 378 116 393 106 M317 131 C333 119 345 126 355 137 C367 148 382 138 396 128 M323 151 C337 141 345 147 355 156 C366 166 382 158 390 149" fill="none" stroke="#ffe39a" stroke-width="3.4" stroke-linecap="round"/>
<circle cx="338" cy="116" r="5" fill="#67ddff"/><circle cx="372" cy="127" r="5" fill="#67ddff"/><circle cx="343" cy="148" r="4" fill="#67ddff"/><circle cx="380" cy="151" r="3.5" fill="#67ddff"/>
<path d="M326 114 L330 107 M374 132 L380 136 M345 148 L340 155" stroke="#efffff" stroke-width="1.2"/>
<ellipse cx="331" cy="132" rx="5" ry="3" fill="#a78bcf" stroke="#efe5ff"/><ellipse cx="371" cy="108" rx="5" ry="3" fill="#a78bcf" stroke="#efe5ff"/><ellipse cx="383" cy="142" rx="5" ry="3" fill="#a78bcf" stroke="#efe5ff"/>
<path d="M244 141 C276 138 291 133 309 129" fill="none" stroke="#a7f1ff" stroke-width="2" stroke-dasharray="4 5" class="atlas-motion"/>
'''
l25=txt(155,259,'Côlon','#ffb7a8')+txt(356,259,'Fibres + eau','#ffe39a')
# 026: 24-hour clock arc joins sunlight at eye to a deep brain clock and rest state.
a26=iso(166,198,98)+iso(354,198,92)
a26+='''<!-- raised day-night dial with luminous and dark halves -->
<circle cx="121" cy="132" r="50" fill="#172b48" stroke="#d8edff" stroke-width="2"/><path d="M121 82 C149 82 171 104 171 132 C171 160 149 182 121 182 Z" fill="#e6a851" opacity=".88"/><path d="M121 82 C93 82 71 104 71 132 C71 160 93 182 121 182 Z" fill="#415c94" opacity=".93"/>
<circle cx="121" cy="132" r="7" fill="#f6ffff" stroke="#fff"/><path d="M121 132 L146 111 M121 132 L101 99" stroke="#f7ffff" stroke-width="2" stroke-linecap="round"/>
<circle cx="148" cy="104" r="11" fill="#ffdc72" stroke="#fff3bb"/><path d="M148 87 L148 81 M148 127 L148 121 M131 104 L125 104 M171 104 L165 104" stroke="#fff1be" stroke-width="1.5"/>
<path d="M95 157 C106 143 123 144 134 158 C123 168 106 169 95 157Z" fill="#b5caff" stroke="#e8eeff"/><circle cx="119" cy="156" r="7" fill="#42578b"/>
<!-- head profile and eye carry light signal toward suprachiasmatic region -->
<path d="M232 106 C232 88 248 80 265 86 C281 92 285 108 278 122 L269 130 L269 159 L243 160 L239 137 C233 130 231 119 232 106Z" fill="url(#skin)" stroke="#ffe4d6" stroke-width="1.4"/>
<path d="M234 107 C240 101 248 101 254 105 C248 111 240 111 234 107Z" fill="#eaffff" stroke="#8ee3f2" stroke-width="1.2"/><circle cx="245" cy="106" r="3" fill="#253b5b"/>
<path d="M225 105 L196 105 M225 110 L197 116" stroke="#ffe39a" stroke-width="2" stroke-dasharray="3 5"/>
<!-- brain cutaway: tiny central clock sits above crossing optic pathways -->
<path d="M248 92 C255 83 270 88 272 100 C274 111 265 117 255 112 C248 108 246 100 248 92Z" fill="#d4b5dd" stroke="#fff0ff" stroke-width="1"/>
<circle cx="259" cy="101" r="4" fill="#ffe39a" stroke="#fff7d4" stroke-width="1"/>
<path d="M246 119 C265 119 275 126 286 139 C296 151 311 154 325 146" fill="none" stroke="#b6d2ff" stroke-width="3" stroke-dasharray="4 5" class="atlas-motion"/>
<path d="M325 146 C337 134 345 124 356 117" fill="none" stroke="#a7f1ff" stroke-width="2" stroke-dasharray="3 5"/>
<path d="M380 105 C391 117 390 136 379 145 C368 136 368 117 380 105Z" fill="#b6d2ff" stroke="#f0f3ff" stroke-width="1.2"/><circle cx="378" cy="125" r="3" fill="#eaffff"/>
'''
l26=txt(121,259,'Jour / nuit','#ffe39a')+txt(235,259,'Horloge','#d8c3e4')+txt(377,259,'Veille / repos','#b6d2ff')
RECORDS={
22:("san-022-micronutriments","SAN-022 — Micronutriments","Micronutriments","Vitamines et minéraux interviennent en petites quantités dans des fonctions diverses; ils ne sont ni des macronutriments énergétiques ni une prescription de supplément.",["micronutriments","vitamines mineraux","vitamines et mineraux exemples"],"Un étalage alimentaire est relié à des médaillons moléculaires et minéraux sans dosage."),
23:("san-023-metabolisme-energetique","SAN-023 — Métabolisme énergétique","Métabolisme énergétique","Les cellules transfèrent l'énergie des nutriments vers l'ATP; la glycolyse et les étapes mitochondriales de respiration cellulaire sont montrées schématiquement.",["metabolisme energetique","ATP mitochondrie glycolyse","production energie cellulaire"],"Des molécules entrent dans une mitochondrie en coupe et un symbole ATP en ressort; les flux n'indiquent aucun rendement."),
24:("san-024-hydratation-besoins-variables","SAN-024 — Hydratation et besoins variables","Hydratation variable","Les apports et pertes d'eau varient selon le contexte; repos, activité et chaleur ne sont pas convertis en quota universel.",["hydratation besoins variables","eau repos activite chaleur","pertes hydriques contexte"],"Trois contextes distincts contribuent aux entrées et sorties hydriques sans recommandation chiffrée."),
25:("san-025-fibres-et-digestion","SAN-025 — Fibres et digestion","Fibres et digestion","Les fibres alimentaires ne sont pas complètement décomposées par les enzymes humaines; certaines retiennent l'eau ou sont fermentées dans le côlon.",["fibres et digestion","colon eau fermentation","fibres alimentaires transit"],"Un côlon en coupe et un zoom montrent fibres, eau et microbes symboliques sans effet médical promis."),
26:("san-026-sommeil-rythmes-circadiens","SAN-026 — Sommeil et rythmes circadiens","Rythmes circadiens","La lumière peut synchroniser l'horloge circadienne centrale et contribuer au calendrier veille-sommeil; les rythmes varient selon les personnes.",["sommeil rythmes circadiens","lumiere horloge interne","veille repos cycle jour nuit"],"Une horloge jour-nuit relie la lumière captée par l'œil à une région cérébrale et au rythme veille-repos."),
}
SCENES={22:(a22,l22),23:(a23,l23),24:(a24,l24),25:(a25,l25),26:(a26,l26)}
def main():
 p=DOMAIN/'manifest.json';m=json.loads(p.read_text(encoding='utf-8'))
 for n,(slug,title,heading,desc,triggers,animation) in RECORDS.items():
  svg=f'holograms/{slug}.svg';meta=f'holograms/{slug}.json';art,labels=SCENES[n]
  (DOMAIN/svg).write_text(frame(title,heading,desc,art,labels),encoding='utf-8')
  data={"id":slug,"title_fr":title,"domain_id":"health","description_fr":desc,"triggers":triggers,"svg":svg,"research_report":REPORT,"animation_description_fr":animation}
  (DOMAIN/meta).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
  entry={"metadata":meta,"svg":svg}
  if entry not in m['holograms']:m['holograms'].append(entry)
 m['research_report']=REPORT;p.write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
 print('Generated SAN-022–026: 5 original SVG assets')
if __name__=='__main__':main()
