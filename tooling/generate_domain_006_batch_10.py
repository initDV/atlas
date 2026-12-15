#!/usr/bin/env python3
"""Generate researched SAN-041–045 community health SVG scenes."""
from __future__ import annotations
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];DOMAIN=ROOT/'domains/006-sante';REPORT='../../docs/reports/DOMAIN-6-RESEARCH-BATCH-10.md'
DEFS='''<defs><linearGradient id="teal" x1="0" y1="0" x2="1" y2="1" data-volume-tone-count="3"><stop stop-color="#e1ffff"/><stop offset=".48" stop-color="#55c9cf"/><stop offset="1" stop-color="#14566f"/></linearGradient><linearGradient id="blue" x1="0" y1="0" x2="0" y2="1" data-volume-tone-count="3"><stop stop-color="#72d9e1"/><stop offset=".48" stop-color="#286f8c"/><stop offset="1" stop-color="#10273d"/></linearGradient><linearGradient id="purple" x1="0" y1="0" x2="0" y2="1" data-volume-tone-count="3"><stop stop-color="#b6d2ff"/><stop offset=".48" stop-color="#4a6695"/><stop offset="1" stop-color="#202945"/></linearGradient><linearGradient id="coral" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#fff0d2"/><stop offset=".5" stop-color="#ff927e"/><stop offset="1" stop-color="#783b5e"/></linearGradient><linearGradient id="gold" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#fff4c2"/><stop offset="1" stop-color="#e69b45"/></linearGradient><linearGradient id="skin" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#ffe3c3"/><stop offset=".5" stop-color="#e7a18a"/><stop offset="1" stop-color="#86506c"/></linearGradient></defs>'''
STYLE='<style>@keyframes flow{to{stroke-dashoffset:-24}}.atlas-motion{animation:flow 6s linear infinite}.atlas-motion-off .atlas-motion{animation:none!important}</style>';FONT='font-family="Arial, Helvetica, sans-serif"'
def iso(cx,y,w,h=9):
 d=w*.57735;a=(cx-w/2,y);b=(cx,y-d/2);c=(cx+w/2,y);z=(cx,y+d/2);ad=(a[0],y+h);zd=(z[0],z[1]+h);cd=(c[0],y+h);p=lambda v:' '.join(f'{x:.1f},{yy:.1f}' for x,yy in v);q='stroke="#e1ffff" stroke-width="1.1" data-iso-face="true" data-volume-tone-count="3"';return f'<polygon points="{p((a,b,c,z))}" fill="url(#teal)" {q}/><polygon points="{p((a,z,zd,ad))}" fill="url(#blue)" {q}/><polygon points="{p((z,c,cd,zd))}" fill="url(#purple)" {q}/>'
def t(x,y,s,c,size=18):return f'<text x="{x}" y="{y}" text-anchor="middle" fill="{c}" {FONT} font-size="{size}" font-weight="700">{s}</text>'
def frame(title,head,desc,art,lab):return f'''<?xml version="1.0" encoding="UTF-8"?><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 300" preserveAspectRatio="xMidYMid meet" data-safe-margin="8%" data-depth-pass="1" data-depth-gradient-count="8" data-isometric-scene="true"><title>{title}</title><desc>{desc}</desc>{STYLE}{DEFS}<g class="depth-scene" data-safe-bounds="40 24 400 252"><text x="240" y="52" text-anchor="middle" fill="#effcff" {FONT} font-size="18" font-weight="700">{head}</text><ellipse class="depth-ground-shadow" cx="240" cy="236" rx="190" ry="2.4" fill="#01070c" opacity=".9"/>{art}</g>{lab}</svg>'''
# 041 neighborhood resources connected across blocks.
a41=iso(240,194,122)+iso(369,194,72)
a41+='''<!-- homes -->
<path d="M68 127 L104 99 L140 127 L140 167 L68 167Z" fill="url(#coral)" stroke="#ffe7da" stroke-width="1.2"/><path d="M61 128 L104 93 L147 128" fill="none" stroke="#ffeeda" stroke-width="4"/><rect x="83" y="139" width="15" height="28" fill="#35516d" stroke="#d9f4ff"/><rect x="110" y="137" width="18" height="14" fill="#a9e4ed" stroke="#f4ffff"/>
<!-- school and clinic -->
<path d="M164 126 L195 101 L226 126 L226 158 L164 158Z" fill="#cfb5dc" stroke="#f6eaff"/><path d="M158 126 L195 95 L232 126" stroke="#fff2ff" stroke-width="4"/><rect x="185" y="132" width="17" height="26" fill="#625487"/>
<path d="M293 129 L325 102 L357 129 L357 164 L293 164Z" fill="#518ba0" stroke="#e5fcff"/><path d="M287 129 L325 96 L363 129" stroke="#e4ffff" stroke-width="4"/><path d="M325 121 L325 147 M313 134 L337 134" stroke="#ffefff" stroke-width="4"/>
<!-- transit, green space and community links -->
<path d="M71 182 C134 175 206 179 283 177 C323 176 357 181 401 178" fill="none" stroke="#ffe39a" stroke-width="6"/><rect x="224" y="168" width="38" height="18" rx="5" fill="#e4b45e" stroke="#fff1c8"/><circle cx="233" cy="187" r="5" fill="#24384e"/><circle cx="253" cy="187" r="5" fill="#24384e"/>
<circle cx="389" cy="119" r="17" fill="#67bd88" stroke="#e5ffed"/><path d="M389 136 L389 174 M379 155 L389 145 L399 155" stroke="#92d4a4" stroke-width="5" stroke-linecap="round"/>
<circle cx="113" cy="183" r="7" fill="url(#skin)"/><path d="M113 190 L113 204 M113 194 L104 200 M113 194 L121 200" stroke="#fff0dc" stroke-width="3" stroke-linecap="round"/>
<path d="M127 176 C145 165 155 157 170 148 M231 145 C251 142 269 142 293 143 M356 148 C371 153 380 160 386 172" fill="none" stroke="#a7f1ff" stroke-width="2" stroke-dasharray="4 6" class="atlas-motion"/>
'''
l41=t(103,259,'Logement','#ffb7a8')+t(195,259,'École','#e4c8ee')+t(325,259,'Soins','#a7f1ff')
# 042 multi-barrier route to clinic, with ramps/signage opening access.
a42=iso(240,193,122)+iso(370,193,72)
a42+='''<path d="M342 93 L410 93 L410 159 L342 159Z" fill="#4f8198" stroke="#e7fbff" stroke-width="1.4"/><path d="M333 94 L376 68 L419 94" fill="none" stroke="#efffff" stroke-width="4"/><path d="M371 119 L381 109 L391 119 L391 138 L371 138Z" fill="#ffefff"/><path d="M381 112 L381 132 M373 122 L389 122" stroke="#b16079" stroke-width="2"/>
<!-- distance gap -->
<path d="M80 178 L160 178" stroke="#c5e8f0" stroke-width="3" stroke-dasharray="5 6"/><circle cx="91" cy="151" r="10" fill="url(#skin)"/><path d="M91 161 L91 182 M91 166 L80 174 M91 166 L102 174" stroke="#ffe5d5" stroke-width="4" stroke-linecap="round"/>
<!-- cost toll-gate lowered by support, language bridge, ramp to accessible door -->
<path d="M160 157 L173 157 L173 177 L160 177Z" fill="#b27d59" stroke="#ffe9d9"/><path d="M166 157 L184 144" stroke="#ffe39a" stroke-width="4"/><circle cx="167" cy="148" r="9" fill="#ffe39a"/><path d="M201 171 L245 171 L245 160 L272 160" fill="none" stroke="#d5c8f0" stroke-width="4"/><rect x="213" y="138" width="27" height="22" rx="3" fill="#5e5487" stroke="#eee6ff"/><path d="M218 145 L235 145 M218 152 L232 152" stroke="#f5f0ff" stroke-width="2"/>
<!-- accessible ramp, handrail and wheelchair user -->
<path d="M270 181 L323 142 L330 147 L278 187Z" fill="#67b8c9" stroke="#e7ffff"/><path d="M269 175 L322 136" stroke="#e9ffff" stroke-width="3"/><circle cx="292" cy="150" r="10" fill="url(#skin)"/><path d="M292 160 L301 174 L311 170" fill="none" stroke="#ffe5d5" stroke-width="4" stroke-linecap="round"/><circle cx="296" cy="184" r="12" fill="none" stroke="#b6d2ff" stroke-width="3"/><path d="M305 173 L315 183" stroke="#b6d2ff" stroke-width="2.5"/>
<path d="M110 181 C157 190 205 188 257 178 M315 161 C326 153 335 146 345 140" fill="none" stroke="#a7f1ff" stroke-width="2" stroke-dasharray="3 5" class="atlas-motion"/>
'''
l42=t(91,259,'Distance','#a7f1ff')+t(167,259,'Coût','#ffe39a')+t(235,259,'Langue','#d4c6ff')+t(327,259,'Accès','#b9e7c8')
# 043 person and supportive social network; no diagnostic label or mood score.
a43=iso(239,192,118)+iso(366,192,74)
a43+='''<circle cx="237" cy="108" r="19" fill="url(#skin)" stroke="#fff0dc"/><path d="M218 106 C220 84 252 83 257 105 C246 95 231 96 218 106Z" fill="#504153"/><path d="M207 132 Q237 119 268 132 L279 178 L195 178Z" fill="url(#purple)" stroke="#e1e9ff" stroke-width="1.4"/><path d="M209 142 L184 164 M264 142 L286 163" stroke="#ffe4d6" stroke-width="5" stroke-linecap="round"/>
<!-- support nodes: friend, rest, activity, care -->
<circle cx="108" cy="119" r="15" fill="url(#skin)" stroke="#fff0dc"/><path d="M91 146 Q108 135 125 146 L130 170 L87 170Z" fill="#548c9e" stroke="#e2faff"/>
<circle cx="355" cy="111" r="15" fill="url(#skin)" stroke="#fff0dc"/><path d="M338 139 Q355 128 372 139 L377 165 L333 165Z" fill="#b67faa" stroke="#ffeaff"/>
<path d="M180 106 C162 92 149 95 140 110 M285 106 C305 91 322 94 338 109 M155 177 C177 190 193 191 211 183 M277 182 C304 192 331 183 343 166" fill="none" stroke="#a7f1ff" stroke-width="2" stroke-dasharray="4 5" class="atlas-motion"/>
<path d="M147 142 C156 132 167 132 177 142 C167 154 156 154 147 142Z" fill="#e8bb70" stroke="#fff0cc"/><path d="M318 138 C308 147 310 157 319 163 C329 156 329 147 318 138Z" fill="#6bc4d5" stroke="#e6ffff"/>
<circle cx="237" cy="191" r="5" fill="#ffe39a"/><path d="M226 195 C231 204 243 204 248 195" fill="none" stroke="#ffe39a" stroke-width="2"/>
'''
l43=t(108,259,'Lien social','#a7f1ff')+t(239,259,'Personne','#e0d3ff')+t(355,259,'Soutien','#ffb7a8')
# 044 same public place with stair barrier and accessible ramp, active wheelchair participant.
a44=iso(240,194,120)+iso(368,194,72)
a44+='''<!-- public building and gathering table -->
<path d="M290 91 L407 91 L407 153 L290 153Z" fill="#4d7e91" stroke="#dffaff"/><path d="M282 92 L348 64 L415 92" fill="none" stroke="#e9ffff" stroke-width="4"/><rect x="327" y="112" width="25" height="41" fill="#263b5b" stroke="#d8f5ff"/>
<path d="M276 153 L321 153 L321 161 L331 161 L331 169 L341 169 L341 177 L351 177 L351 185 L267 185Z" fill="#e29c75" stroke="#ffe8dc" stroke-width="1.2"/>
<!-- accessible ramp and rail on adjacent side -->
<path d="M204 185 L276 148 L282 153 L216 188Z" fill="#70bfca" stroke="#e5ffff"/><path d="M201 176 L271 140" stroke="#efffff" stroke-width="3"/>
<!-- wheelchair user engaged at a shared round table -->
<circle cx="149" cy="119" r="12" fill="url(#skin)" stroke="#fff0dc"/><path d="M140 132 L160 132 L170 150 L146 155Z" fill="#73a2b8" stroke="#e3f8ff"/><circle cx="150" cy="170" r="20" fill="none" stroke="#d4e5ff" stroke-width="3"/><path d="M161 154 L177 167 M152 151 L164 165" stroke="#d4e5ff" stroke-width="2.5"/><path d="M167 143 L198 143" stroke="#ffe39a" stroke-width="3"/>
<circle cx="217" cy="131" r="10" fill="url(#skin)"/><path d="M206 145 L228 145 L232 169 L202 169Z" fill="#cf85a7"/><path d="M196 165 L239 165" stroke="#ffe39a" stroke-width="3"/><circle cx="198" cy="159" r="4" fill="#ffe39a"/><circle cx="238" cy="159" r="4" fill="#ffe39a"/>
<path d="M100 186 L180 186 M290 193 L400 193" stroke="#b6d2ff" stroke-width="2" stroke-dasharray="4 6" class="atlas-motion"/>
'''
l44=t(126,259,'Obstacle','#ffb7a8')+t(238,259,'Aménagement','#a7f1ff')+t(370,259,'Participation','#ffe39a')
# 045 uterine cutaway, placenta interface and separate fetal/maternal vessel loops.
a45=iso(241,193,121)+iso(370,193,72)
a45+='''<!-- uterine wall cutaway surrounds fetus and amniotic space -->
<path d="M114 93 C84 106 80 139 101 160 C118 178 150 180 171 165 C183 157 184 139 178 121 C172 99 143 84 114 93Z" fill="url(#coral)" stroke="#ffe9dd" stroke-width="1.7"/><path d="M116 103 C97 114 96 137 110 151 C125 165 149 166 163 153 C173 143 168 121 157 110 C145 99 128 98 116 103Z" fill="#2f6381" stroke="#d9f8ff" stroke-width="1.2"/>
<!-- placenta with villous branching and fetal circulation -->
<path d="M151 102 C165 97 175 107 175 121 L174 148 C165 156 154 151 151 140Z" fill="#e8a365" stroke="#fff0cc" stroke-width="1.4"/><path d="M158 110 L168 118 L158 127 L168 137 L158 145 M170 111 L162 118 M171 131 L162 136" fill="none" stroke="#ad4e68" stroke-width="2"/>
<!-- curled fetus; umbilical cord joins placenta -->
<circle cx="126" cy="119" r="11" fill="url(#skin)" stroke="#ffe7db"/><path d="M126 131 C137 132 145 141 141 151 C137 160 122 159 118 150 C114 142 120 136 128 138 C135 140 134 147 128 148" fill="none" stroke="#f1c9b7" stroke-width="7" stroke-linecap="round"/><path d="M139 137 C147 132 152 128 156 126" fill="none" stroke="#ffe39a" stroke-width="3"/>
<!-- maternal and fetal vessels remain separate on opposite sides of the interface -->
<path d="M182 103 C198 91 211 98 216 110 C221 122 211 131 197 127 C186 124 182 116 182 103Z" fill="none" stroke="#b74762" stroke-width="4"/><path d="M181 148 C198 160 211 153 216 142 C221 131 211 125 197 130" fill="none" stroke="#4e94bb" stroke-width="4"/><path d="M173 114 L186 108 M173 139 L188 145" stroke="#ffe39a" stroke-width="2" stroke-dasharray="3 5" class="atlas-motion"/>
<circle cx="205" cy="105" r="3" fill="#a7f1ff"/><circle cx="203" cy="146" r="3" fill="#ffe39a"/>
'''
l45=t(120,259,'Utérus','#ffb7a8')+t(240,259,'Placenta','#ffe39a')+t(370,259,'Circuits','#d4c6ff')
RECORDS={41:("san-041-determinants-sociaux-sante","SAN-041 — Déterminants sociaux de la santé","Déterminants sociaux","Les conditions de vie, de travail et d'environnement interagissent et influencent les possibilités de santé au-delà des seuls choix individuels.",["determinants sociaux sante","logement ecole transport ressources","conditions de vie sante"],"Des ressources de quartier sont reliées à des personnes par des chemins multiples."),42:("san-042-acces-aux-soins","SAN-042 — Accès aux soins","Accès aux soins","Distance, coût, langue et accessibilité physique peuvent former des barrières simultanées vers les services de santé.",["acces aux soins","barrieres distance cout langue","accessibilite clinique services"],"Une personne suit un trajet vers une clinique; plusieurs ponts et adaptations ouvrent des passages."),43:("san-043-sante-mentale-bien-etre","SAN-043 — Santé mentale et bien-être","Bien-être mental","La santé mentale comprend le bien-être et varie avec des facteurs biologiques, psychologiques et sociaux; une émotion isolée n'établit pas un diagnostic.",["sante mentale bien etre","soutien social repos activite","facteurs bien etre mental"],"Une personne est reliée à des soutiens et activités sans score ni étiquette diagnostique."),44:("san-044-handicap-environnement","SAN-044 — Handicap et environnement","Handicap et environnement","L'interaction entre personnes et obstacles environnementaux peut limiter la participation; l'accessibilité et les aménagements peuvent réduire des obstacles.",["handicap environnement","accessibilite participation rampe","obstacles amenagement"],"Un espace public montre un obstacle et un aménagement tandis qu'une personne participe à une activité commune."),45:("san-045-sante-maternelle-developpement-prenatal","SAN-045 — Santé maternelle et développement prénatal","Développement prénatal","Le placenta permet des échanges entre circulations maternelle et fœtale distinctes; le développement prénatal est illustré schématiquement.",["sante maternelle developpement prenatal","placenta circulation maternelle foetale","grossesse developpement"],"Une coupe utérine en relief montre un fœtus stylisé, le placenta et des réseaux d'échange distincts sans prescription clinique.")}
SCENES={41:(a41,l41),42:(a42,l42),43:(a43,l43),44:(a44,l44),45:(a45,l45)}
def main():
 p=DOMAIN/'manifest.json';m=json.loads(p.read_text(encoding='utf-8'))
 for n,(slug,title,head,desc,triggers,anim) in RECORDS.items():
  svg=f'holograms/{slug}.svg';meta=f'holograms/{slug}.json';art,lab=SCENES[n];(DOMAIN/svg).write_text(frame(title,head,desc,art,lab),encoding='utf-8');o={"id":slug,"title_fr":title,"domain_id":"health","description_fr":desc,"triggers":triggers,"svg":svg,"research_report":REPORT,"animation_description_fr":anim};(DOMAIN/meta).write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');e={"metadata":meta,"svg":svg}
  if e not in m['holograms']:m['holograms'].append(e)
 m['research_report']=REPORT;p.write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print('Generated SAN-041–045: 5 original SVG assets')
if __name__=='__main__':main()
