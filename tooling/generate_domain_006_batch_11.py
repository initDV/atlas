#!/usr/bin/env python3
"""Generate researched SAN-046–050 educational SVG scenes."""
from __future__ import annotations
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];DOMAIN=ROOT/'domains/006-sante';REPORT='../../docs/reports/DOMAIN-6-RESEARCH-BATCH-11.md'
DEFS='''<defs><linearGradient id="teal" x1="0" y1="0" x2="1" y2="1" data-volume-tone-count="3"><stop stop-color="#e1ffff"/><stop offset=".48" stop-color="#55c9cf"/><stop offset="1" stop-color="#14566f"/></linearGradient><linearGradient id="blue" x1="0" y1="0" x2="0" y2="1" data-volume-tone-count="3"><stop stop-color="#72d9e1"/><stop offset=".48" stop-color="#286f8c"/><stop offset="1" stop-color="#10273d"/></linearGradient><linearGradient id="purple" x1="0" y1="0" x2="0" y2="1" data-volume-tone-count="3"><stop stop-color="#b6d2ff"/><stop offset=".48" stop-color="#4a6695"/><stop offset="1" stop-color="#202945"/></linearGradient><linearGradient id="coral" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#fff0d2"/><stop offset=".5" stop-color="#ff927e"/><stop offset="1" stop-color="#783b5e"/></linearGradient><linearGradient id="gold" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#fff4c2"/><stop offset="1" stop-color="#e69b45"/></linearGradient><linearGradient id="skin" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#ffe3c3"/><stop offset=".5" stop-color="#e7a18a"/><stop offset="1" stop-color="#86506c"/></linearGradient></defs>'''
STYLE='<style>@keyframes flow{to{stroke-dashoffset:-24}}.atlas-motion{animation:flow 6s linear infinite}.atlas-motion-off .atlas-motion{animation:none!important}</style>';FONT='font-family="Arial, Helvetica, sans-serif"'
def iso(cx,y,w,h=9):
 d=w*.57735;a=(cx-w/2,y);b=(cx,y-d/2);c=(cx+w/2,y);z=(cx,y+d/2);ad=(a[0],y+h);zd=(z[0],z[1]+h);cd=(c[0],y+h);p=lambda v:' '.join(f'{x:.1f},{yy:.1f}' for x,yy in v);q='stroke="#e1ffff" stroke-width="1.1" data-iso-face="true" data-volume-tone-count="3"';return f'<polygon points="{p((a,b,c,z))}" fill="url(#teal)" {q}/><polygon points="{p((a,z,zd,ad))}" fill="url(#blue)" {q}/><polygon points="{p((z,c,cd,zd))}" fill="url(#purple)" {q}/>'
def t(x,y,s,c,size=18):return f'<text x="{x}" y="{y}" text-anchor="middle" fill="{c}" {FONT} font-size="{size}" font-weight="700">{s}</text>'
def frame(title,head,desc,art,lab):return f'''<?xml version="1.0" encoding="UTF-8"?><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 300" preserveAspectRatio="xMidYMid meet" data-safe-margin="8%" data-depth-pass="1" data-depth-gradient-count="8" data-isometric-scene="true"><title>{title}</title><desc>{desc}</desc>{STYLE}{DEFS}<g class="depth-scene" data-safe-bounds="40 24 400 252"><text x="240" y="52" text-anchor="middle" fill="#effcff" {FONT} font-size="18" font-weight="700">{head}</text><ellipse class="depth-ground-shadow" cx="240" cy="236" rx="190" ry="2.4" fill="#01070c" opacity=".9"/>{art}</g>{lab}</svg>'''
# 046 child explores motor, cognitive, language and social domains together.
a46=iso(240,194,120)+iso(369,194,72)
a46+='''<circle cx="238" cy="119" r="17" fill="url(#skin)" stroke="#fff0dc"/><path d="M220 115 C221 94 253 94 257 116 C245 105 232 105 220 115Z" fill="#544255"/><path d="M215 143 Q238 130 262 143 L270 178 L205 178Z" fill="#62a7bb" stroke="#e2faff"/><path d="M217 148 L197 162 M260 148 L280 161" stroke="#ffe4d6" stroke-width="5" stroke-linecap="round"/><path d="M222 177 L218 191 M253 177 L260 191" stroke="#ffe4d6" stroke-width="5" stroke-linecap="round"/>
<!-- motor stacking toy -->
<path d="M80 173 L109 173 L109 183 L80 183Z" fill="#e6a85a" stroke="#fff0c8"/><path d="M85 161 L104 161 L104 171 L85 171Z" fill="#cf7fa6" stroke="#ffecf5"/><path d="M90 150 L99 150 L99 160 L90 160Z" fill="#6dbfd0" stroke="#e4ffff"/><path d="M104 149 L106 142 M106 142 L110 138" stroke="#ffe39a" stroke-width="2"/>
<!-- picture book, speech bubbles and two people sharing attention -->
<path d="M304 147 L329 137 L329 165 L304 175Z M329 137 L353 147 L353 175 L329 165Z" fill="#805f9b" stroke="#f3eaff"/><path d="M309 153 L324 147 M309 160 L324 154 M334 148 L348 154 M334 155 L348 161" stroke="#fff2d4" stroke-width="1.4"/>
<circle cx="387" cy="124" r="13" fill="url(#skin)"/><path d="M373 145 Q387 137 401 145 L405 174 L369 174Z" fill="#d684a7" stroke="#ffeafa"/><path d="M365 101 C374 91 389 91 398 101 C391 108 375 109 365 101Z" fill="#213d55" stroke="#c9f7ff"/><circle cx="375" cy="100" r="2.5" fill="#efffff"/><circle cx="387" cy="100" r="2.5" fill="#efffff"/>
<path d="M163 142 C180 138 193 139 207 146 M271 144 C285 144 295 149 305 155 M354 145 C365 141 371 140 377 142" fill="none" stroke="#a7f1ff" stroke-width="2" stroke-dasharray="3 5" class="atlas-motion"/>
'''
l46=t(80,259,'Moteur','#ffe39a')+t(185,259,'Pensée','#d4c6ff')+t(295,259,'Parole','#a7f1ff')+t(400,259,'Social','#ffb7a8')
# 047 network of diverse factors converges but does not determine an individual's outcome.
a47=iso(240,193,120)+iso(369,193,72)
a47+='''<circle cx="239" cy="133" r="34" fill="#33516b" stroke="#d9f4ff" stroke-width="1.7"/><circle cx="239" cy="116" r="11" fill="url(#skin)"/><path d="M221 132 Q239 121 257 132 L264 158 L214 158Z" fill="#69a5b8" stroke="#e2faff"/><path d="M221 141 L215 157 M257 141 L263 157" stroke="#ffe4d6" stroke-width="4"/>
<!-- environment, biology, resources and habits as separate ribbons -->
<path d="M82 92 L116 75 L151 92 L151 126 L82 126Z" fill="url(#coral)" stroke="#ffe8dc"/><path d="M75 92 L116 67 L158 92" fill="none" stroke="#fff0e0" stroke-width="4"/><rect x="98" y="103" width="14" height="23" fill="#405b77"/>
<path d="M327 80 C343 69 362 76 366 91 C368 104 357 111 343 108 C328 105 320 91 327 80Z" fill="#a281ba" stroke="#eee4ff"/><circle cx="344" cy="91" r="8" fill="#634e8d" stroke="#f4edff"/>
<circle cx="112" cy="163" r="14" fill="#70bb85" stroke="#e5ffec"/><path d="M112 176 L112 196 M102 185 L112 178 L121 185" stroke="#b8ecc2" stroke-width="4"/><path d="M352 145 L369 145 L369 173 L352 173Z" fill="#d4b7e2" stroke="#f5eaff"/><path d="M360 150 L360 168 M355 159 L365 159" stroke="#fff" stroke-width="2"/>
<path d="M150 106 C177 104 193 112 207 122 M328 101 C298 108 278 116 270 124 M129 162 C166 157 188 149 207 142 M352 160 C318 161 293 154 267 144" fill="none" stroke="#a7f1ff" stroke-width="2" stroke-dasharray="4 6" class="atlas-motion"/>
'''
l47=t(95,259,'Milieu','#ffb7a8')+t(200,259,'Ressources','#a7f1ff')+t(300,259,'Biologie','#d4c6ff')+t(390,259,'Habitudes','#ffe39a')
# 048 surveillance pipeline with an under-observed dashed sector.
a48=iso(240,194,120)+iso(369,194,72)
a48+='''<!-- local reports and reporting network -->
<path d="M70 139 L117 139 L117 167 L70 167Z" fill="#396c83" stroke="#d9f8ff"/><path d="M79 148 L108 148 M79 156 L101 156" stroke="#e7fbff" stroke-width="2"/><circle cx="85" cy="127" r="7" fill="#ff9b91"/><circle cx="106" cy="125" r="7" fill="#ff9b91"/><path d="M119 150 C146 143 161 137 180 130" stroke="#a7f1ff" stroke-width="2" stroke-dasharray="3 5" class="atlas-motion"/>
<!-- surveillance station and magnifying analyst -->
<path d="M184 104 L257 104 L257 160 L184 160Z" fill="#223d57" stroke="#cdeeff" stroke-width="1.5"/><path d="M194 147 L194 134 L207 134 L207 147 M215 147 L215 122 L228 122 L228 147 M236 147 L236 114 L249 114 L249 147" fill="#67bfcc" stroke="#eaffff"/><path d="M191 116 L216 112 L238 117 L251 107" fill="none" stroke="#ffe39a" stroke-width="2"/>
<circle cx="288" cy="119" r="20" fill="#3d5279" stroke="#e8e1ff"/><circle cx="288" cy="119" r="11" fill="none" stroke="#ffe39a" stroke-width="2"/><path d="M303 134 L314 145" stroke="#ffe39a" stroke-width="4" stroke-linecap="round"/>
<!-- response team plus dashed unseen cases cloud -->
<path d="M329 131 L389 131 L389 161 L329 161Z" fill="#537f68" stroke="#e4ffe8"/><circle cx="346" cy="120" r="8" fill="url(#skin)"/><circle cx="371" cy="120" r="8" fill="url(#skin)"/><path d="M339 136 L353 136 L355 153 L337 153Z M364 136 L378 136 L381 153 L362 153Z" fill="#b6d2ff"/>
<path d="M88 93 C105 85 122 86 134 95 M91 98 C105 91 117 92 128 99" fill="none" stroke="#b6d2ff" stroke-width="2" stroke-dasharray="3 5"/>
<path d="M317 118 C326 113 332 112 340 115" fill="none" stroke="#ffe39a" stroke-width="2" stroke-dasharray="4 5"/>
'''
l48=t(95,259,'Données','#a7f1ff')+t(220,259,'Analyse','#ffe39a')+t(360,259,'Action','#b9e7c8')
# 049 hazard separated from a person by barrier; exposure and uncertainty have different symbols.
a49=iso(170,193,98)+iso(359,193,84)
a49+='''<!-- hazardous object in a guarded enclosure -->
<path d="M88 130 L111 89 L134 130Z" fill="#df9e53" stroke="#fff0c7" stroke-width="1.5"/><path d="M78 140 L143 140 L143 159 L78 159Z" fill="#354c67" stroke="#d9efff"/><path d="M84 138 L84 160 M98 138 L98 160 M112 138 L112 160 M126 138 L126 160 M140 138 L140 160" stroke="#b6d2ff" stroke-width="2"/>
<!-- person and small context meter -->
<circle cx="206" cy="113" r="13" fill="url(#skin)"/><path d="M192 131 L220 131 L225 169 L187 169Z" fill="#5b8da5" stroke="#dcf8ff"/><path d="M194 140 L181 155 M218 140 L232 153" stroke="#ffe4d6" stroke-width="4" stroke-linecap="round"/>
<path d="M145 145 C160 145 173 145 186 145" fill="none" stroke="#ffe39a" stroke-width="2" stroke-dasharray="4 5" class="atlas-motion"/>
<!-- probability instrument is separate from uncertainty cloud -->
<circle cx="300" cy="126" r="25" fill="#203c56" stroke="#b6eaff" stroke-width="1.5"/><path d="M281 134 C285 117 315 117 319 134" fill="none" stroke="#83d7e1" stroke-width="4"/><path d="M300 131 L310 116" stroke="#ffe39a" stroke-width="3"/><circle cx="300" cy="131" r="3" fill="#fff"/>
<path d="M342 92 C335 98 340 104 334 109 C328 114 337 119 332 124 C327 129 336 134 332 141 M355 92 C348 99 354 104 348 110 C342 116 351 121 346 127 C341 133 351 137 347 142 M369 94 C363 100 369 106 363 112 C358 118 367 123 362 129 C357 135 367 139 363 145" fill="none" stroke="#d5c7f4" stroke-width="2" stroke-dasharray="3 5"/>
'''
l49=t(90,259,'Danger','#ffe39a')+t(190,259,'Contact','#a7f1ff')+t(290,259,'Chance','#b6eaff')+t(390,259,'Contexte','#d4c6ff')
# 050 shared decision table, person and clinician compare options together.
a50=iso(110,201,62)+iso(370,201,62)
a50+='''<!-- central decision board dominates the scene; two participants flank it -->
<path d="M115 102 L242 72 L366 103 L238 137Z" fill="#385e78" stroke="#dffaff" stroke-width="1.8"/><path d="M115 102 L115 145 L238 180 L238 137Z" fill="#244764" stroke="#dffaff" stroke-width="1.4"/><path d="M238 137 L366 103 L366 145 L238 180Z" fill="#18354e" stroke="#dffaff" stroke-width="1.4"/>
<!-- three option cards sit on the angled board -->
<path d="M151 103 L185 95 L185 125 L151 134Z" fill="#e5bd75" stroke="#fff3d6"/><path d="M201 91 L235 83 L235 115 L201 124Z" fill="#9c86bd" stroke="#f3edff"/><path d="M252 103 L286 94 L286 124 L252 134Z" fill="#73bac8" stroke="#eaffff"/>
<circle cx="219" cy="83" r="17" fill="#263f5b" stroke="#ffe39a" stroke-width="2"/><circle cx="219" cy="83" r="8" fill="none" stroke="#efffff" stroke-width="1.8"/><path d="M231 96 L243 105" stroke="#ffe39a" stroke-width="4" stroke-linecap="round"/>
<!-- two small profiles orient toward shared information rather than toward one another -->
<circle cx="89" cy="132" r="12" fill="url(#skin)"/><path d="M76 148 Q89 140 102 148 L105 175 L73 175Z" fill="#4f91aa" stroke="#dffaff"/><path d="M101 154 L121 148" stroke="#ffe4d6" stroke-width="4" stroke-linecap="round"/>
<circle cx="393" cy="132" r="12" fill="url(#skin)"/><path d="M380 148 Q393 140 406 148 L409 175 L377 175Z" fill="#987cab" stroke="#f2e8ff"/><path d="M380 154 L361 148" stroke="#ffe4d6" stroke-width="4" stroke-linecap="round"/>
<path d="M108 132 C127 116 137 113 150 113 M286 114 C321 113 342 119 373 133" fill="none" stroke="#a7f1ff" stroke-width="2" stroke-dasharray="4 5" class="atlas-motion"/>
<path d="M210 186 C218 176 231 176 239 186 C231 196 218 196 210 186Z" fill="#ffe39a" stroke="#fff4d1"/>
'''
l50=t(88,259,'Personne','#a7f1ff')+t(239,259,'Options','#ffe39a')+t(392,259,'Soignant','#e5c4df')
RECORDS={46:("san-046-developpement-enfant","SAN-046 — Développement de l'enfant","Développement de l'enfant","Les domaines moteur, cognitif, langagier et socio-émotionnel interagissent; les rythmes individuels varient et un jalon isolé n'est pas un diagnostic.",["developpement enfant","motricite cognition langage relations","domaines developpement"],"Un enfant explore des objets moteurs, cognitifs, langagiers et sociaux reliés par des trajectoires souples."),47:("san-047-maladies-chroniques-facteurs-risque","SAN-047 — Maladies chroniques et facteurs de risque","Facteurs de risque","Les facteurs biologiques, environnementaux, sociaux et comportementaux interagissent; un facteur modifie un risque sans prédire seul le devenir individuel.",["maladies chroniques facteurs risque","facteurs biologiques sociaux environnement","risque multifactoriel"],"Des rubans de facteurs convergent vers une silhouette sans score de risque individuel."),48:("san-048-epidemies-surveillance","SAN-048 — Épidémies et surveillance","Surveillance sanitaire","La surveillance collecte et interprète régulièrement des données; définitions, délais et sous-détection limitent l'interprétation des nombres observés.",["epidemies surveillance","collecte donnees tendances sante","surveillance sante publique"],"Des signaux locaux passent par une station d'analyse vers une équipe, avec les cas non observés distingués."),49:("san-049-communication-risque-sanitaire","SAN-049 — Communication du risque sanitaire","Communiquer le risque","La communication distingue danger, probabilité, contexte d'exposition et incertitude au lieu de réduire le risque à un seul chiffre.",["communication risque sanitaire","danger exposition probabilite incertitude","messages sante preuve"],"Un danger, une personne exposée, un instrument de probabilité et un nuage d'incertitude sont séparés visuellement."),50:("san-050-litteratie-sante-decision-partagee","SAN-050 — Littératie en santé et décision partagée","Décision partagée","La compréhension de l'information et le dialogue entre personne et professionnel permettent d'examiner des options en tenant compte des préférences.",["litteratie en sante","decision partagee options preferences","comprendre information discuter soins"],"Personne et professionnel échangent autour de cartes d'options et d'une loupe de compréhension, sans choix imposé.")}
SCENES={46:(a46,l46),47:(a47,l47),48:(a48,l48),49:(a49,l49),50:(a50,l50)}
def main():
 p=DOMAIN/'manifest.json';m=json.loads(p.read_text(encoding='utf-8'))
 for n,(slug,title,head,desc,triggers,anim) in RECORDS.items():
  svg=f'holograms/{slug}.svg';meta=f'holograms/{slug}.json';art,lab=SCENES[n];(DOMAIN/svg).write_text(frame(title,head,desc,art,lab),encoding='utf-8');o={"id":slug,"title_fr":title,"domain_id":"health","description_fr":desc,"triggers":triggers,"svg":svg,"research_report":REPORT,"animation_description_fr":anim};(DOMAIN/meta).write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');e={"metadata":meta,"svg":svg}
  if e not in m['holograms']:m['holograms'].append(e)
 m['research_report']=REPORT;p.write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print('Generated SAN-046–050: 5 original SVG assets')
if __name__=='__main__':main()
