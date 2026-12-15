#!/usr/bin/env python3
"""Generate researched SAN-037–040 prevention and epidemiology SVGs."""
from __future__ import annotations
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];DOMAIN=ROOT/'domains/006-sante';REPORT='../../docs/reports/DOMAIN-6-RESEARCH-BATCH-09.md'
DEFS='''<defs><linearGradient id="teal" x1="0" y1="0" x2="1" y2="1" data-volume-tone-count="3"><stop stop-color="#e1ffff"/><stop offset=".48" stop-color="#55c9cf"/><stop offset="1" stop-color="#14566f"/></linearGradient><linearGradient id="blue" x1="0" y1="0" x2="0" y2="1" data-volume-tone-count="3"><stop stop-color="#72d9e1"/><stop offset=".48" stop-color="#286f8c"/><stop offset="1" stop-color="#10273d"/></linearGradient><linearGradient id="purple" x1="0" y1="0" x2="0" y2="1" data-volume-tone-count="3"><stop stop-color="#b6d2ff"/><stop offset=".48" stop-color="#4a6695"/><stop offset="1" stop-color="#202945"/></linearGradient><linearGradient id="coral" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#fff0d2"/><stop offset=".5" stop-color="#ff927e"/><stop offset="1" stop-color="#783b5e"/></linearGradient><linearGradient id="gold" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#fff4c2"/><stop offset="1" stop-color="#e69b45"/></linearGradient><linearGradient id="skin" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#ffe3c3"/><stop offset=".5" stop-color="#e7a18a"/><stop offset="1" stop-color="#86506c"/></linearGradient></defs>'''
STYLE='<style>@keyframes flow{to{stroke-dashoffset:-24}}.atlas-motion{animation:flow 6s linear infinite}.atlas-motion-off .atlas-motion{animation:none!important}</style>';FONT='font-family="Arial, Helvetica, sans-serif"'
def iso(cx,y,w,h=9):
 d=w*.57735;a=(cx-w/2,y);b=(cx,y-d/2);c=(cx+w/2,y);z=(cx,y+d/2);ad=(a[0],y+h);zd=(z[0],z[1]+h);cd=(c[0],y+h);p=lambda v:' '.join(f'{x:.1f},{yy:.1f}' for x,yy in v);q='stroke="#e1ffff" stroke-width="1.1" data-iso-face="true" data-volume-tone-count="3"';return f'<polygon points="{p((a,b,c,z))}" fill="url(#teal)" {q}/><polygon points="{p((a,z,zd,ad))}" fill="url(#blue)" {q}/><polygon points="{p((z,c,cd,zd))}" fill="url(#purple)" {q}/>'
def t(x,y,s,c,size=18):return f'<text x="{x}" y="{y}" text-anchor="middle" fill="{c}" {FONT} font-size="{size}" font-weight="700">{s}</text>'
def frame(title,head,desc,art,lab):return f'''<?xml version="1.0" encoding="UTF-8"?><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 300" preserveAspectRatio="xMidYMid meet" data-safe-margin="8%" data-depth-pass="1" data-depth-gradient-count="8" data-isometric-scene="true"><title>{title}</title><desc>{desc}</desc>{STYLE}{DEFS}<g class="depth-scene" data-safe-bounds="40 24 400 252"><text x="240" y="52" text-anchor="middle" fill="#effcff" {FONT} font-size="18" font-weight="700">{head}</text><ellipse class="depth-ground-shadow" cx="240" cy="236" rx="190" ry="2.4" fill="#01070c" opacity=".9"/>{art}</g>{lab}</svg>'''
# 037 three prevention stages on a temporal stepped pathway.
a37=iso(239,193,120)+iso(367,193,72)
a37+='''<path d="M73 169 L73 142 L168 142 L168 122 L263 122 L263 102 L358 102 L358 169Z" fill="#173246" stroke="#a7f1ff" stroke-width="1.5"/><path d="M73 142 L168 142 L168 122 L263 122 L263 102 L358 102" fill="none" stroke="#5fc3d2" stroke-width="4"/>
<!-- primary barrier before exposure -->
<path d="M105 96 C105 85 116 78 127 78 C138 78 149 85 149 96 L149 132 L105 132Z" fill="#4d8b96" stroke="#e4ffff" stroke-width="1.5"/><path d="M116 98 L127 86 L138 98 M127 86 L127 123" fill="none" stroke="#e5ffff" stroke-width="2"/>
<!-- secondary screening lens over an asymptomatic person -->
<circle cx="211" cy="99" r="23" fill="#243d63" stroke="#d7e8ff" stroke-width="2"/><circle cx="211" cy="99" r="13" fill="none" stroke="#ffe39a" stroke-width="2.5"/><path d="M227 116 L241 130" stroke="#ffe39a" stroke-width="5" stroke-linecap="round"/><circle cx="211" cy="99" r="4" fill="#ffb7a8"/>
<!-- tertiary support handrail and cared-for person -->
<circle cx="315" cy="83" r="11" fill="url(#skin)"/><path d="M304 98 L325 98 L332 126 L300 126Z" fill="url(#blue)" stroke="#dffaff"/><path d="M302 126 L298 147 M327 126 L333 147 M306 104 L288 117 M323 105 L341 115" stroke="#ffe4d4" stroke-width="4" stroke-linecap="round"/><path d="M340 113 L349 143 L359 143" fill="none" stroke="#ffe39a" stroke-width="3"/>
<path d="M81 181 C134 180 173 173 206 159 M211 159 C247 149 276 144 301 140" fill="none" stroke="#a7f1ff" stroke-width="2" stroke-dasharray="4 5" class="atlas-motion"/>
'''
l37=t(125,259,'Avant','#b9eff4')+t(239,259,'Dépistage','#ffe39a')+t(350,259,'Après','#b6d2ff')
# 038 screening funnel sends only a subset to diagnostic assessment.
a38=iso(171,193,100)+iso(356,193,90)
a38+='''<!-- population cohort -->
<g fill="#8fc3d8" stroke="#efffff" stroke-width=".8"><circle cx="80" cy="103" r="7"/><circle cx="101" cy="103" r="7"/><circle cx="122" cy="103" r="7"/><circle cx="143" cy="103" r="7"/><circle cx="164" cy="103" r="7"/><circle cx="90" cy="126" r="7"/><circle cx="111" cy="126" r="7"/><circle cx="132" cy="126" r="7"/><circle cx="153" cy="126" r="7"/></g>
<path d="M75 143 L168 143 L151 171 L92 171Z" fill="#2b6680" stroke="#c9f8ff" stroke-width="1.4"/><path d="M91 149 L151 149 M98 157 L145 157" stroke="#84dbe8" stroke-width="2"/>
<path d="M171 156 C200 153 216 144 231 133" fill="none" stroke="#ffe39a" stroke-width="2" stroke-dasharray="4 5" class="atlas-motion"/><circle cx="235" cy="128" r="25" fill="#27445f" stroke="#ffe39a" stroke-width="2"/><circle cx="235" cy="128" r="14" fill="none" stroke="#fff2c8" stroke-width="2"/><path d="M253 147 L268 162" stroke="#ffe39a" stroke-width="5" stroke-linecap="round"/>
<!-- follow-up evaluation desk, professional and patient; not every screened person reaches it -->
<path d="M308 156 L413 156 L413 168 L308 168Z" fill="url(#teal)" stroke="#e1ffff"/><circle cx="331" cy="112" r="11" fill="url(#skin)"/><path d="M319 126 L343 126 L347 153 L316 153Z" fill="#bd83a6" stroke="#ffeafa"/><circle cx="381" cy="112" r="11" fill="url(#skin)"/><path d="M369 126 L393 126 L397 153 L366 153Z" fill="#527e9b" stroke="#dff7ff"/><path d="M346 137 L363 137" stroke="#ffe39a" stroke-width="3"/><rect x="349" y="145" width="22" height="10" rx="2" fill="#f1e3bf" stroke="#fff"/>
<path d="M266 129 C282 121 296 120 313 125" fill="none" stroke="#a7f1ff" stroke-width="2" stroke-dasharray="3 5"/>
'''
l38=t(121,259,'Population','#a7f1ff')+t(235,259,'Dépistage','#ffe39a')+t(364,259,'Évaluation','#d4c6ff')
# 039 new incident cases flow into the stock of current prevalent cases.
a39=iso(133,193,89)+iso(355,193,89)
a39+='''<!-- timeline with discrete new-case markers entering the present pool -->
<path d="M73 153 L239 153 M73 153 L73 145 M239 153 L239 145" stroke="#b6d2ff" stroke-width="3"/><path d="M88 153 L88 133 M127 153 L127 126 M166 153 L166 138 M205 153 L205 119" stroke="#ff9b91" stroke-width="5" stroke-linecap="round"/><circle cx="88" cy="128" r="6" fill="#ffb7a8"/><circle cx="127" cy="121" r="6" fill="#ffb7a8"/><circle cx="166" cy="133" r="6" fill="#ffb7a8"/><circle cx="205" cy="114" r="6" fill="#ffb7a8"/>
<path d="M246 143 C269 126 288 120 307 122" fill="none" stroke="#ffe39a" stroke-width="2.5" stroke-dasharray="4 6" class="atlas-motion"/><path d="M292 114 L307 122 L293 129" fill="none" stroke="#ffe39a" stroke-width="2"/>
<!-- prevalence reservoir includes old and new cases that remain present -->
<path d="M313 91 L407 91 L397 168 L323 168Z" fill="#27445f" stroke="#b6eaff" stroke-width="1.6"/><path d="M318 130 C338 125 376 135 402 127 L397 168 L323 168Z" fill="#477fa0" opacity=".8"/><g fill="#ffb7a8" stroke="#fff0e7"><circle cx="337" cy="119" r="7"/><circle cx="363" cy="108" r="7"/><circle cx="386" cy="119" r="7"/><circle cx="345" cy="145" r="7"/><circle cx="376" cy="148" r="7"/></g>
<path d="M88 181 L223 181" stroke="#a7f1ff" stroke-width="2" stroke-dasharray="3 5"/><path d="M77 176 L77 186 M231 176 L231 186" stroke="#a7f1ff" stroke-width="2"/>
'''
l39=t(133,259,'Nouveaux cas','#ffb7a8')+t(355,259,'Cas présents','#a7f1ff')
# 040 two icon arrays encode hypothetical 2/100 versus 3/100.
a40=iso(143,197,98)+iso(337,197,98)
a40+='''<text x="143" y="88" text-anchor="middle" fill="#effcff" font-family="Arial, Helvetica, sans-serif" font-size="18" font-weight="700">2 sur 100</text><text x="337" y="88" text-anchor="middle" fill="#effcff" font-family="Arial, Helvetica, sans-serif" font-size="18" font-weight="700">3 sur 100</text>
<!-- 10x10 icon arrays; only event icons are highlighted -->
'''
for cx,events in ((143,2),(337,3)):
 for i in range(100):
  row,col=divmod(i,10); x=cx-39+col*8.6; y=107+row*7.7; fill='#ff8c91' if i<events else '#8cc4d7'; a40+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.3" fill="{fill}" stroke="#efffff" stroke-width=".35"/>'
a40+='''<path d="M190 133 L285 133" stroke="#ffe39a" stroke-width="2.2" stroke-dasharray="4 6" class="atlas-motion"/><circle cx="238" cy="133" r="24" fill="#263e5c" stroke="#ffe39a" stroke-width="1.7"/><path d="M223 133 L253 133 M238 118 L238 148" stroke="#fff1c8" stroke-width="2"/><path d="M184 188 C228 181 275 181 299 188" fill="none" stroke="#b6d2ff" stroke-width="2" stroke-dasharray="3 5"/>
'''
l40=t(143,259,'Risque absolu','#b6eaff')+t(337,259,'Comparaison','#ffe39a')
RECORDS={37:("san-037-prevention-niveaux","SAN-037 — Prévention primaire, secondaire et tertiaire","Niveaux de prévention","La prévention primaire précède la maladie, la secondaire la repère tôt, et la tertiaire vise à limiter complications ou handicap.",["prevention primaire secondaire tertiaire","prevention depistage complications","niveaux prevention sante"],"Trois paliers représentent prévention avant maladie, dépistage et limitation des complications."),38:("san-038-depistage-diagnostic","SAN-038 — Dépistage et diagnostic","Dépistage ≠ diagnostic","Le dépistage repère des personnes qui pourraient nécessiter une évaluation; un résultat de dépistage ne constitue pas toujours un diagnostic.",["depistage et diagnostic","test depistage evaluation","resultat faux positif diagnostic"],"Une cohorte passe un test de dépistage et seule une branche mène à une évaluation complémentaire."),39:("san-039-incidence-prevalence","SAN-039 — Incidence et prévalence","Incidence et prévalence","L'incidence concerne les nouveaux cas pendant une période; la prévalence compte les cas présents à un moment ou durant une période définie.",["incidence prevalence","nouveaux cas cas presents","mesure frequence maladie"],"Un flux de nouveaux cas sur une frise rejoint un stock distinct de cas présents."),40:("san-040-risque-relatif-absolu","SAN-040 — Risque relatif et risque absolu","Risques absolu et relatif","Dans un exemple hypothétique, 2 cas sur 100 versus 3 sur 100 représentent une différence absolue d'un point et une hausse relative de 50 %.",["risque relatif risque absolu","2 sur 100 3 sur 100","difference absolue comparaison risque"],"Deux tableaux de 100 icônes mettent en évidence deux puis trois cas; exemple fictif, non donnée clinique.")}
SCENES={37:(a37,l37),38:(a38,l38),39:(a39,l39),40:(a40,l40)}
def main():
 p=DOMAIN/'manifest.json';m=json.loads(p.read_text(encoding='utf-8'))
 for n,(slug,title,head,desc,triggers,anim) in RECORDS.items():
  svg=f'holograms/{slug}.svg';meta=f'holograms/{slug}.json';art,lab=SCENES[n];(DOMAIN/svg).write_text(frame(title,head,desc,art,lab),encoding='utf-8');o={"id":slug,"title_fr":title,"domain_id":"health","description_fr":desc,"triggers":triggers,"svg":svg,"research_report":REPORT,"animation_description_fr":anim};(DOMAIN/meta).write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');e={"metadata":meta,"svg":svg}
  if e not in m['holograms']:m['holograms'].append(e)
 m['research_report']=REPORT;p.write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print('Generated SAN-037–040: 4 original SVG assets')
if __name__=='__main__':main()
