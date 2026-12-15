#!/usr/bin/env python3
"""Generate the researched SAN-027–031 educational SVG batch."""
from __future__ import annotations
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; DOMAIN=ROOT/'domains/006-sante'; REPORT='../../docs/reports/DOMAIN-6-RESEARCH-BATCH-07.md'
DEFS='''<defs><linearGradient id="teal" x1="0" y1="0" x2="1" y2="1" data-volume-tone-count="3"><stop stop-color="#e1ffff"/><stop offset=".48" stop-color="#55c9cf"/><stop offset="1" stop-color="#14566f"/></linearGradient><linearGradient id="blue" x1="0" y1="0" x2="0" y2="1" data-volume-tone-count="3"><stop stop-color="#72d9e1"/><stop offset=".48" stop-color="#286f8c"/><stop offset="1" stop-color="#10273d"/></linearGradient><linearGradient id="purple" x1="0" y1="0" x2="0" y2="1" data-volume-tone-count="3"><stop stop-color="#b6d2ff"/><stop offset=".48" stop-color="#4a6695"/><stop offset="1" stop-color="#202945"/></linearGradient><linearGradient id="coral" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#fff0d2"/><stop offset=".5" stop-color="#ff927e"/><stop offset="1" stop-color="#783b5e"/></linearGradient><linearGradient id="gold" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#fff4c2"/><stop offset="1" stop-color="#e69b45"/></linearGradient><linearGradient id="skin" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#ffe3c3"/><stop offset=".5" stop-color="#e7a18a"/><stop offset="1" stop-color="#86506c"/></linearGradient><radialGradient id="microbe"><stop stop-color="#f1d4ff"/><stop offset="1" stop-color="#8666b7"/></radialGradient></defs>'''
STYLE='<style>@keyframes flow{to{stroke-dashoffset:-24}}.atlas-motion{animation:flow 6s linear infinite}.atlas-motion-off .atlas-motion{animation:none!important}</style>';FONT='font-family="Arial, Helvetica, sans-serif"'
def iso(cx,y,w,h=9):
 d=w*.57735;a=(cx-w/2,y);b=(cx,y-d/2);c=(cx+w/2,y);z=(cx,y+d/2);ad=(a[0],y+h);zd=(z[0],z[1]+h);cd=(c[0],y+h);pts=lambda ar:' '.join(f'{x:.1f},{yy:.1f}' for x,yy in ar);q='stroke="#e1ffff" stroke-width="1.1" stroke-linejoin="round" data-iso-face="true" data-volume-tone-count="3"';return f'<polygon points="{pts((a,b,c,z))}" fill="url(#teal)" {q}/><polygon points="{pts((a,z,zd,ad))}" fill="url(#blue)" {q}/><polygon points="{pts((z,c,cd,zd))}" fill="url(#purple)" {q}/>'
def t(x,y,s,c,size=18):return f'<text x="{x}" y="{y}" text-anchor="middle" fill="{c}" {FONT} font-size="{size}" font-weight="700">{s}</text>'
def frame(title,head,desc,art,labels):return f'''<?xml version="1.0" encoding="UTF-8"?><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 300" preserveAspectRatio="xMidYMid meet" data-safe-margin="8%" data-depth-pass="1" data-depth-gradient-count="8" data-isometric-scene="true"><title>{title}</title><desc>{desc}</desc>{STYLE}{DEFS}<g class="depth-scene" data-safe-bounds="40 24 400 252"><text x="240" y="52" text-anchor="middle" fill="#effcff" {FONT} font-size="18" font-weight="700">{head}</text><ellipse class="depth-ground-shadow" cx="240" cy="236" rx="190" ry="2.4" fill="#01070c" opacity=".9"/>{art}</g>{labels}</svg>'''
# 027 cycle dial with separated NREM depths and REM phase, variable arc sequence.
a27=iso(238,188,115)+iso(369,188,70)
a27+='''<circle cx="237" cy="130" r="54" fill="#182943" stroke="#d8eaff" stroke-width="2"/><path d="M237 77 C264 77 286 99 286 126 L262 126 C262 111 252 101 237 101Z" fill="#486894" stroke="#c8d9ff"/><path d="M286 126 C286 153 264 177 237 177 L237 151 C252 151 262 141 262 126Z" fill="#243d66" stroke="#b8d5ff"/><path d="M237 177 C210 177 188 155 188 128 L212 128 C212 143 222 153 237 153Z" fill="#354b80" stroke="#c7d2ff"/><path d="M188 128 C188 100 210 78 237 77 L237 101 C222 102 212 113 212 128Z" fill="#8567ae" stroke="#e7d8ff"/>
<circle cx="237" cy="127" r="17" fill="#d9c4e6" stroke="#fbf2ff"/>
<path d="M171 118 C173 89 198 68 226 65" fill="none" stroke="#a7f1ff" stroke-width="2" stroke-dasharray="4 5" class="atlas-motion"/><path d="M268 71 L281 79 L267 84" fill="none" stroke="#a7f1ff" stroke-width="2"/>
<path d="M326 130 C341 116 356 115 370 126 C381 137 378 151 366 156 C354 160 341 152 331 157 L314 165" fill="none" stroke="#b6d2ff" stroke-width="7" stroke-linecap="round"/><circle cx="351" cy="117" r="9" fill="url(#skin)" stroke="#fff0dc"/><path d="M326 163 L319 177 M367 157 L377 173" stroke="#8eb6d9" stroke-width="5" stroke-linecap="round"/><circle cx="381" cy="103" r="10" fill="#f0d788" stroke="#fff3cf"/><path d="M377 101 C382 95 388 100 386 106" fill="none" stroke="#fff" stroke-width="1.5"/>
'''
l27=t(180,259,'NREM','#b6d2ff')+t(290,259,'N3','#d8c3ff')+t(390,259,'REM','#ffe39a')
# 028 runner and linked breathing/circulation/muscle systems.
a28=iso(242,188,116)+iso(371,188,74)
a28+='''<!-- side-view runner in a long stride, musculature highlighted by layered limbs -->
<circle cx="193" cy="83" r="15" fill="url(#skin)" stroke="#ffe9d7"/><path d="M188 99 C205 94 219 103 222 118 L211 143 L185 137 L177 116Z" fill="url(#blue)" stroke="#d9faff" stroke-width="1.2"/>
<path d="M192 105 C175 113 163 126 151 139 L143 135 C149 118 166 101 181 98Z" fill="url(#coral)" stroke="#ffe1d7"/><path d="M211 107 C229 108 241 120 252 128 L260 123 C253 105 237 94 219 97Z" fill="url(#skin)" stroke="#fff0dc"/>
<path d="M188 136 C171 149 156 160 138 164 L131 158 C139 140 162 128 179 124Z" fill="url(#coral)" stroke="#ffe1d7"/><path d="M208 139 C222 151 233 161 249 168 L263 165 C257 151 239 137 220 129Z" fill="url(#skin)" stroke="#fff0dc"/><path d="M131 158 L112 161 L129 169 L143 165 M250 168 L270 172 L261 162" fill="#b6d2ff" stroke="#efffff" stroke-width="1.2"/>
<!-- heart and lungs are small but clear, attached to the moving body -->
<path d="M193 112 C188 105 178 109 182 118 C185 125 193 130 198 133 C203 128 210 120 209 114 C208 107 199 106 193 112Z" fill="#ef7182" stroke="#ffe1d6"/><path d="M197 109 C194 97 199 92 205 94 M198 110 C202 100 209 100 212 106" fill="none" stroke="#b9eaff" stroke-width="5" stroke-linecap="round"/>
<path d="M197 118 C186 121 177 128 170 135 M204 120 C217 126 225 133 230 140" fill="none" stroke="#ffb7a8" stroke-width="2.2" stroke-dasharray="3 5" class="atlas-motion"/>
<path d="M105 183 L153 183" stroke="#ffe39a" stroke-width="2" stroke-dasharray="4 5" class="atlas-motion"/><path d="M137 176 L153 183 L137 190" fill="none" stroke="#ffe39a" stroke-width="2"/>
'''
l28=t(140,259,'Muscles','#ffb7a8')+t(242,259,'Respiration','#b9eaff')+t(369,259,'Circulation','#ffe39a')
# 029 challenge signal links neural-fast route and endocrine relay.
a29=iso(163,190,93)+iso(351,190,93)
a29+='''<path d="M76 106 L92 80 L106 106 L98 106 L108 121 L82 121 L91 106Z" fill="#ffcf68" stroke="#fff0bc" stroke-width="1.3"/><circle cx="96" cy="103" r="40" fill="none" stroke="#ffcf68" stroke-width="1.5" stroke-dasharray="3 6"/>
<!-- brain silhouette, heart and adrenal glands inside torso -->
<path d="M217 96 C219 81 236 79 244 88 C255 80 270 89 268 102 C276 112 266 123 256 122 L229 122 C216 120 210 108 217 96Z" fill="#d2b4e0" stroke="#fff1ff" stroke-width="1.2"/><circle cx="245" cy="103" r="5" fill="#ffe39a" stroke="#fff3ce"/>
<path d="M218 131 C211 123 202 129 205 138 C208 146 216 151 222 154 C229 149 236 141 233 134 C231 128 223 127 218 131Z" fill="#ec7183" stroke="#ffe5dc"/>
<path d="M289 127 C302 139 302 157 291 171 L266 171 L267 140Z" fill="url(#skin)" stroke="#ffe4d6"/>
<path d="M276 148 L282 142 L288 148 L282 155Z M295 148 L301 142 L307 148 L301 155Z" fill="#e4a653" stroke="#fff0c4"/>
<!-- direct sympathetic pathway and slower endocrine path -->
<path d="M246 110 C235 119 229 127 224 134" fill="none" stroke="#ffb7a8" stroke-width="3" stroke-dasharray="4 5" class="atlas-motion"/>
<path d="M249 109 C266 119 278 132 285 144" fill="none" stroke="#ffe39a" stroke-width="2.4" stroke-dasharray="3 6"/>
<path d="M116 107 C151 105 180 102 208 101" fill="none" stroke="#b6d2ff" stroke-width="2" stroke-dasharray="3 5"/>
'''
l29=t(100,259,'Défi','#ffe39a')+t(230,259,'Nerveux','#ffb7a8')+t(370,259,'Hormones','#ffe39a')
# 030 three distinct adult profiles and diverging paths without a single required outcome.
a30=iso(239,190,115)+iso(372,190,72)
a30+='''<!-- three individuals differ in posture, hair, clothing and mobility cue -->
<circle cx="115" cy="115" r="16" fill="url(#skin)" stroke="#fff0dc"/><path d="M99 111 C100 92 126 91 132 108 C124 99 109 100 99 111Z" fill="#604759"/><path d="M91 139 Q114 125 137 139 L143 174 L86 174Z" fill="#5485a2" stroke="#dffaff" stroke-width="1.2"/><path d="M100 143 L130 169 M129 143 L98 169" stroke="#9eddeb" stroke-width="2"/>
<circle cx="239" cy="110" r="16" fill="url(#skin)" stroke="#fff0dc"/><path d="M222 105 C226 88 250 88 256 105" fill="#d1d9df" stroke="#f3f5f6"/><path d="M216 136 Q239 125 262 136 L269 174 L209 174Z" fill="#9a6ba1" stroke="#eedff2" stroke-width="1.2"/><path d="M215 166 L201 178 M263 166 L275 178" stroke="#ffe9dc" stroke-width="4" stroke-linecap="round"/>
<circle cx="359" cy="116" r="16" fill="url(#skin)" stroke="#fff0dc"/><path d="M345 108 C347 94 368 91 376 105" fill="#4b3f55"/><path d="M339 140 Q359 129 380 140 L386 170 L335 170Z" fill="#5e8d69" stroke="#e1ffe7" stroke-width="1.2"/><path d="M349 169 L347 186 M374 169 L378 186" stroke="#d8e9ee" stroke-width="4" stroke-linecap="round"/><path d="M330 187 L349 187 M376 187 L394 187" stroke="#d8e9ee" stroke-width="3"/>
<path d="M104 195 C142 180 173 181 207 194 M224 195 C263 177 295 181 328 194 M347 195 C365 190 382 191 403 194" fill="none" stroke="#b6d2ff" stroke-width="2" stroke-dasharray="4 6" class="atlas-motion"/>
<path d="M201 194 L209 194 M322 194 L330 194" stroke="#ffe39a" stroke-width="2"/>
'''
l30=t(115,259,'Profil A','#b6eaff')+t(239,259,'Profil B','#e4c8ee')+t(367,259,'Profil C','#b9e7c4')
# 031 four pathogen classes as separate tactile volumetric objects, not to scale.
a31=iso(240,192,118)+iso(371,192,70)
a31+='''<!-- virus: envelope and geometric capsid with surface spikes -->
<circle cx="101" cy="126" r="34" fill="#755eaa" stroke="#e8dcff" stroke-width="2"/><circle cx="101" cy="126" r="23" fill="#ae89d0" stroke="#f3eaff"/><path d="M89 126 L101 112 L114 126 L101 140Z M101 112 L101 140 M89 126 L114 126" stroke="#f7eaff" stroke-width="2" fill="none"/>
<path d="M101 85 L101 77 M101 175 L101 167 M59 126 L67 126 M135 126 L143 126 M72 97 L78 103 M124 149 L130 155 M130 97 L124 103 M78 149 L72 155" stroke="#d8c8fa" stroke-width="3" stroke-linecap="round"/>
<!-- bacterium: rod cell with interior ribosomes and flagellum -->
<rect x="174" y="103" width="67" height="43" rx="21" fill="#61b98c" stroke="#e0ffeb" stroke-width="1.6"/><rect x="180" y="109" width="55" height="31" rx="15" fill="#89d9aa" stroke="#e9fff0"/><path d="M190 123 C199 110 208 137 219 120 C225 112 230 119 233 126" fill="none" stroke="#3a846d" stroke-width="2.3"/><g fill="#f8f1c5"><circle cx="190" cy="132" r="2"/><circle cx="203" cy="117" r="2"/><circle cx="225" cy="134" r="2"/></g><path d="M239 125 C255 119 257 108 266 110 C273 112 266 122 276 124 C287 126 286 115 295 117" fill="none" stroke="#a7f1ff" stroke-width="2.4"/>
<!-- budding yeast/hypha branch -->
<circle cx="347" cy="121" r="23" fill="#dfa956" stroke="#fff0c4" stroke-width="1.5"/><circle cx="368" cy="105" r="13" fill="#f0c77a" stroke="#fff2d2"/><path d="M347 144 C343 154 346 163 355 167 C365 171 375 166 380 157 M372 146 C383 147 387 154 391 163" fill="none" stroke="#d4a765" stroke-width="5" stroke-linecap="round"/><circle cx="347" cy="121" r="8" fill="#f7d99c"/>
<!-- parasitic eukaryote: elongated cell with nucleus and cilia -->
<path d="M92 176 C108 157 130 163 137 181 C143 197 126 208 108 203 C95 199 89 188 92 176Z" fill="url(#microbe)" stroke="#f1e8ff" stroke-width="1.4"/><ellipse cx="116" cy="185" rx="7" ry="10" fill="#554d84" stroke="#e8ddff"/><path d="M94 172 L88 166 M102 166 L99 159 M132 171 L139 165 M138 181 L147 179 M134 197 L142 203 M100 201 L97 208" stroke="#d8c8fa" stroke-width="1.8"/>
<path d="M152 130 C159 125 165 124 174 124 M296 126 L321 126" fill="none" stroke="#ffe39a" stroke-width="2" stroke-dasharray="4 5" class="atlas-motion"/>
'''
l31=t(101,259,'Virus','#d8c8fa')+t(207,259,'Bactérie','#a8e4bd')+t(359,259,'Champignon','#ffe39a')
RECORDS={
27:("san-027-phases-du-sommeil","SAN-027 — Phases du sommeil","Phases du sommeil","Les phases non-REM et REM se succèdent en cycles dont la durée et la séquence varient au cours de la nuit et entre individus.",["phases du sommeil","NREM REM cycles","sommeil profond stades"],"Un cadran en relief distingue des phases de sommeil et un repère parcourt la séquence sans fixer de durée."),
28:("san-028-activite-physique-systemes","SAN-028 — Activité physique et systèmes corporels","Activité et systèmes","Le mouvement mobilise les muscles et s'accompagne d'ajustements respiratoires et circulatoires selon l'activité et la personne.",["activite physique systemes corporels","muscles respiration circulation","mouvement coeur poumons"],"Une personne en foulée relie muscles, poumons et cœur par des voies distinctes sans prescription d'intensité."),
29:("san-029-stress-reponse-physiologique","SAN-029 — Stress et réponse physiologique","Réponse au stress","Une réponse au stress peut mobiliser des voies nerveuses et endocrines; le stress prolongé et l'expérience individuelle sont plus complexes qu'une réaction unique.",["stress reponse physiologique","stress aigu systeme nerveux hormones","reponse endocrine sympathique"],"Un signal de défi se relie à des branches nerveuse et hormonale représentées séparément."),
30:("san-030-vieillissement-variabilite","SAN-030 — Vieillissement et variabilité individuelle","Vieillissement variable","Le vieillissement s'accompagne de changements variables selon les personnes; âge chronologique et état fonctionnel ne sont pas équivalents.",["vieillissement variabilite individuelle","trajectoires vieillissement","age changements differents"],"Trois personnes adultes sont associées à des trajectoires divergentes, sans ligne idéale ou unique."),
31:("san-031-agents-infectieux","SAN-031 — Agents infectieux","Agents infectieux","Virus, bactéries, champignons et parasites correspondent à des groupes biologiques distincts dont les formes et cycles de vie sont variés.",["agents infectieux","virus bacteries champignons parasites","types microbes"],"Quatre formes volumétriques différencient virus, bactérie, champignon et parasite sans échelle comparative."),
}
SCENES={27:(a27,l27),28:(a28,l28),29:(a29,l29),30:(a30,l30),31:(a31,l31)}
def main():
 p=DOMAIN/'manifest.json';m=json.loads(p.read_text(encoding='utf-8'))
 for n,(slug,title,head,desc,triggers,animation) in RECORDS.items():
  svg=f'holograms/{slug}.svg';meta=f'holograms/{slug}.json';art,labels=SCENES[n];(DOMAIN/svg).write_text(frame(title,head,desc,art,labels),encoding='utf-8')
  obj={"id":slug,"title_fr":title,"domain_id":"health","description_fr":desc,"triggers":triggers,"svg":svg,"research_report":REPORT,"animation_description_fr":animation};(DOMAIN/meta).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');entry={"metadata":meta,"svg":svg}
  if entry not in m['holograms']:m['holograms'].append(entry)
 m['research_report']=REPORT;p.write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print('Generated SAN-027–031: 5 original SVG assets')
if __name__=='__main__':main()
