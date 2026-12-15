#!/usr/bin/env python3
"""Generate the researched, individually art-directed SAN-002–006 pilot batch."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOMAIN = ROOT / "domains/006-sante"
OUT = DOMAIN / "holograms"
REPORT = "../../docs/reports/DOMAIN-6-RESEARCH-BATCH-02.md"


def iso_block(cx: float, y: float, w: float, d: float, h: float, top: str = "url(#teal)", front: str = "url(#blue)", side: str = "url(#purple)") -> str:
    """An original shallow isometric specimen mount, with audited connected faces."""
    d = w * 0.57735026919  # equal projected axes: exact plus/minus 30-degree isometry
    a, b, c, z = (cx-w/2, y), (cx, y-d/2), (cx+w/2, y), (cx, y+d/2)
    down = lambda point: (point[0], point[1]+h)
    ad, zd, cd = down(a), down(z), down(c)
    pts = lambda values: " ".join(f"{x:.1f},{yy:.1f}" for x, yy in values)
    attrs = 'stroke="#d9fbff" stroke-width="1.1" stroke-linejoin="round" data-iso-face="true"'
    return (
        f'<polygon points="{pts((a,b,c,z))}" fill="{top}" {attrs} data-iso-orientation="top"/>'
        f'<polygon points="{pts((a,z,zd,ad))}" fill="{front}" {attrs} data-iso-orientation="front"/>'
        f'<polygon points="{pts((z,c,cd,zd))}" fill="{side}" {attrs} data-iso-orientation="side"/>'
    )


DEFS = '''<defs>
 <linearGradient id="teal" x1="0" y1="0" x2="1" y2="1" data-volume-tone-count="3"><stop stop-color="#d9ffff"/><stop offset=".48" stop-color="#55c9cf"/><stop offset="1" stop-color="#14566f"/></linearGradient>
 <linearGradient id="blue" x1="0" y1="0" x2="0" y2="1" data-volume-tone-count="3"><stop stop-color="#72d9e1"/><stop offset=".48" stop-color="#286f8c"/><stop offset="1" stop-color="#10273d"/></linearGradient>
 <linearGradient id="purple" x1="0" y1="0" x2="0" y2="1" data-volume-tone-count="3"><stop stop-color="#a8c9ff"/><stop offset=".48" stop-color="#4a6695"/><stop offset="1" stop-color="#202945"/></linearGradient>
 <linearGradient id="coral" x1="0" y1="0" x2="1" y2="1" data-volume-tone-count="3"><stop stop-color="#fff0d2"/><stop offset=".5" stop-color="#ff927e"/><stop offset="1" stop-color="#783b5e"/></linearGradient>
 <linearGradient id="gold" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#fff4c2"/><stop offset="1" stop-color="#e69b45"/></linearGradient>
 <linearGradient id="skin" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#ffe3c3"/><stop offset=".3" stop-color="#e7a18a"/><stop offset=".31" stop-color="#f3c3a4"/><stop offset=".63" stop-color="#c97678"/><stop offset=".64" stop-color="#edb5a1"/><stop offset="1" stop-color="#86506c"/></linearGradient>
 <radialGradient id="brain"><stop stop-color="#ffd7e5"/><stop offset="1" stop-color="#d77691"/></radialGradient>
</defs>'''
STYLE = '''<style>@keyframes travel{to{stroke-dashoffset:-22}}.atlas-motion{animation:travel 5.6s linear infinite}.atlas-motion-off .atlas-motion{animation:none !important}</style>'''


def frame(code: str, title: str, description: str, artwork: str, labels: str, shadow_y: int = 238) -> str:
    return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 300" preserveAspectRatio="xMidYMid meet" data-safe-margin="8%" data-depth-pass="1" data-depth-gradient-count="4" data-isometric-scene="true">
<title>{title}</title><desc>{description}</desc>{STYLE}{DEFS}
<g class="depth-scene" data-safe-bounds="40 24 400 252">
<text x="240" y="43" text-anchor="middle" fill="#effcff" font-family="Arial, Helvetica, sans-serif" font-size="18" font-weight="700">{title}</text>
<ellipse class="depth-ground-shadow" cx="240" cy="{shadow_y}" rx="190" ry="2.4" fill="#01070c" opacity=".9"/>
{artwork}
</g>
{labels}
</svg>'''


ART = {}

# SAN-002: three genuinely differently oriented anatomical cut planes around a reference body.
art = iso_block(240, 194, 120, 69, 10)
# Broad frontal sheet, narrow sagittal sheet, and transverse section plane; each has a visible edge.
art += '''<polygon points="174,87 302,78 302,182 174,191" fill="#ffbf68" fill-opacity=".12" stroke="#ffd58c" stroke-width="1.4"/>
<path d="M302 78 L310 83 L310 187" fill="none" stroke="#ffd58c" stroke-width="1.3" opacity=".8"/>
<polygon points="232,72 243,68 243,190 232,194" fill="#73dcff" fill-opacity=".3" stroke="#b4f3ff" stroke-width="1.5"/>
<polygon points="181,137 240,103 299,137 240,171" fill="#ff837a" fill-opacity=".42" stroke="#ffd4c6" stroke-width="1.4" data-iso-face="true" data-iso-orientation="top"/>
<polygon points="181,137 240,171 240,177 181,143" fill="#c85e68" fill-opacity=".58" stroke="#ffd4c6" stroke-width="1" data-iso-face="true" data-iso-orientation="front"/>
<polygon points="240,171 299,137 299,143 240,177" fill="#a84c62" fill-opacity=".62" stroke="#ffd4c6" stroke-width="1" data-iso-face="true" data-iso-orientation="side"/>
<!-- anatomical position, subject facing viewer; the palms and stance follow the standard convention -->
<circle cx="239" cy="89" r="10" fill="url(#coral)" stroke="#fff0dc" stroke-width="1.2"/>
<path d="M229 101 C218 102 209 107 206 118 L197 146 L204 149 L215 126 L217 153 L211 190 L222 193 L236 158 L240 193 L251 193 L246 153 L249 126 L260 149 L267 146 L258 118 C255 107 248 102 239 101 Z" fill="url(#coral)" stroke="#fff0dc" stroke-width="1.3" stroke-linejoin="round"/>
<path d="M206 116 L188 143 L181 156 L187 159 L197 147 L215 127 M258 116 L276 143 L283 156 L277 159 L267 147 L249 127" fill="none" stroke="#ffd6bf" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M187 157 L184 161 M277 157 L280 161" stroke="#ffe8d7" stroke-width="3" stroke-linecap="round"/>
<path d="M230 107 L239 110 L248 107 M239 111 L239 151" fill="none" stroke="#fff2df" stroke-width="1.1" opacity=".85"/>
<path d="M72 211 L138 211" fill="none" stroke="#75dfff" stroke-width="2" stroke-dasharray="5 6" class="atlas-motion"/>
<polygon points="138,207 146,211 138,215" fill="#b4f3ff"/>
'''
labels = ''.join([
 '<text x="105" y="260" text-anchor="middle" fill="#ffd58c" font-family="Arial, Helvetica, sans-serif" font-size="18" font-weight="700">Frontal</text>',
 '<text x="240" y="260" text-anchor="middle" fill="#b4f3ff" font-family="Arial, Helvetica, sans-serif" font-size="18" font-weight="700">Sagittal</text>',
 '<text x="375" y="260" text-anchor="middle" fill="#ffc0b2" font-family="Arial, Helvetica, sans-serif" font-size="18" font-weight="700">Transverse</text>',
])
ART[2] = frame('SAN-002','SAN-002 · PLANS ANATOMIQUES','Une personne en position anatomique se trouve dans trois surfaces translucides orientées différemment : sagittale droite-gauche, frontale avant-arrière et transverse haut-bas.',art,labels)

# SAN-003: four distinct tissue architectures rather than four generic swatches.
art = ''
for cx, y in ((143,112),(337,112),(143,205),(337,205)):
    art += iso_block(cx,y,90,52,8)
# epithelium: tightly packed cells in a continuous layered sheet.
for row in range(2):
    for col in range(6):
        x=108+col*12+(row%2)*3; yy=95+row*10
        art += f'<polygon points="{x},{yy+5} {x+4},{yy} {x+10},{yy+1} {x+11},{yy+7} {x+6},{yy+10}" fill="#ed927f" stroke="#ffe4d4" stroke-width=".8"/><ellipse cx="{x+6}" cy="{yy+5}" rx="1.5" ry="2.1" fill="#673657"/>'
art += '<path d="M103 116 L177 116 L177 124 L103 124 Z" fill="#e8a88b" stroke="#fff0db" stroke-width="1"/><path d="M103 124 L177 124 L177 128 L103 128 Z" fill="#6bc8cf" stroke="#d7ffff" stroke-width=".8"/>'
# connective tissue: open extracellular matrix with collagen bundles and separated fibroblasts.
for i in range(5):
    y=97+i*6
    art += f'<path d="M294 {y+9} C315 {y-1} 344 {y+13} 380 {y}" fill="none" stroke="#8fd9e1" stroke-width="1.7" opacity=".9"/>'
for x,y in ((310,104),(348,114),(369,98),(326,122)):
    art += f'<ellipse cx="{x}" cy="{y}" rx="4.4" ry="2.3" fill="#ffbd78" stroke="#fff0d0" stroke-width=".8"/><ellipse cx="{x}" cy="{y}" rx="1.6" ry=".9" fill="#674063"/>'
# muscle: aligned, tapered contractile bundles with repeat striation detail.
for row in range(5):
    y=164+row*7
    art += f'<path d="M293 {y+4} C300 {y-1} 366 {y-1} 382 {y+4} C366 {y+9} 300 {y+9} 293 {y+4} Z" fill="url(#coral)" stroke="#ffe6d5" stroke-width=".8"/>'
    for x in range(304,376,9):
        art += f'<path d="M{x} {y+1} L{x+3} {y+7}" stroke="#ffe3d0" stroke-width=".8" opacity=".8"/>'
    art += f'<ellipse cx="338" cy="{y+4}" rx="4" ry="1.4" fill="#633354"/>'
# nervous tissue: neuron soma, branching dendrites and a long axon with myelin segments.
art += '''<path d="M130 168 C124 163 119 157 115 152 M132 166 C130 158 131 153 129 147 M135 166 C142 160 146 154 149 149 M132 177 C126 183 121 188 116 195 M138 178 C145 183 151 187 158 190" fill="none" stroke="#92ddff" stroke-width="2" stroke-linecap="round"/>
<ellipse cx="135" cy="173" rx="12" ry="10" fill="url(#brain)" stroke="#fff0e5" stroke-width="1.2"/><circle cx="136" cy="173" r="3" fill="#673657"/>
<path d="M145 174 C159 176 173 176 188 174" fill="none" stroke="#92ddff" stroke-width="2.4" stroke-linecap="round" stroke-dasharray="4 5" class="atlas-motion"/>
<path d="M151 170 L156 178 M160 171 L165 179 M169 171 L174 178 M178 171 L183 177" stroke="#e2f8ff" stroke-width="3" stroke-linecap="round"/>'''
labels = ''.join([
 '<text x="143" y="74" text-anchor="middle" fill="#ffd3bf" font-family="Arial, Helvetica, sans-serif" font-size="18" font-weight="700">Épithélium</text>',
 '<text x="337" y="74" text-anchor="middle" fill="#bceaff" font-family="Arial, Helvetica, sans-serif" font-size="18" font-weight="700">Conjonctif</text>',
 '<text x="143" y="260" text-anchor="middle" fill="#d6c8ff" font-family="Arial, Helvetica, sans-serif" font-size="18" font-weight="700">Nerveux</text>',
 '<text x="337" y="260" text-anchor="middle" fill="#ffb6a3" font-family="Arial, Helvetica, sans-serif" font-size="18" font-weight="700">Musculaire</text>',
])
ART[3] = frame('SAN-003','SAN-003 · CELLULES ET TISSUS','Quatre modèles en relief distinguent une nappe épithéliale serrée, une matrice conjonctive fibreuse, des fibres musculaires parallèles et un neurone ramifié.',art,labels,shadow_y=234)

# SAN-004: heat-regulation feedback is anchored to anatomy, not abstract nodes alone.
art = iso_block(321,198,90,52,10)
# torso and head; hypothalamus highlighted in the brain, not in an arbitrary control box.
art += '''<circle cx="170" cy="91" r="14" fill="url(#skin)" stroke="#fff0df" stroke-width="1.4"/>
<path d="M158 107 C143 109 135 119 134 135 L130 176 L143 180 L151 151 L152 200 L187 200 L188 151 L197 180 L210 176 L205 135 C204 119 194 109 181 107 Z" fill="url(#coral)" stroke="#fff0df" stroke-width="1.4" stroke-linejoin="round"/>
<path d="M164 84 C166 78 175 77 179 83 L176 91 L168 92 Z" fill="#7d4968" stroke="#ffe8d7" stroke-width="1"/><circle cx="172" cy="86" r="3" fill="#ffe36e" stroke="#fff7d2" stroke-width=".8"/>
<path d="M142 130 C151 125 188 125 198 130" fill="none" stroke="#f4b99d" stroke-width="1.4"/>
<!-- explicit rising-temperature cue, kept outside the body to distinguish stimulus from response -->
<rect x="76" y="117" width="12" height="31" rx="6" fill="#fff0c0" stroke="#fff9e6" stroke-width="1.2"/><circle cx="82" cy="148" r="8" fill="url(#gold)" stroke="#fff5d5" stroke-width="1.2"/><path d="M82 126 L82 145" stroke="#ff837a" stroke-width="3.2" stroke-linecap="round"/>
<!-- cutaneous thermoreceptors and sweat drop -->
<circle cx="137" cy="137" r="2.6" fill="#fff17e" stroke="#fff9d9" stroke-width=".8"/><circle cx="193" cy="143" r="2.6" fill="#fff17e" stroke="#fff9d9" stroke-width=".8"/>
<path d="M202 113 C197 120 196 122 196 125 C196 131 205 132 207 126 C208 123 206 119 202 113 Z" fill="#84e8ff" stroke="#e0fbff" stroke-width="1"/>
<!-- skin cross-section with a sweat duct and a widened superficial vessel -->
<polygon points="286,113 327,89 368,113 327,137" fill="#ffdfb5" stroke="#fff0dc" stroke-width="1.2" data-iso-face="true" data-iso-orientation="top"/>
<polygon points="286,113 327,137 327,192 286,168" fill="url(#skin)" stroke="#fff0dc" stroke-width="1.2" data-iso-face="true" data-iso-orientation="front"/>
<polygon points="327,137 368,113 368,168 327,192" fill="#9b5c6c" stroke="#ffe4d0" stroke-width="1.2" data-iso-face="true" data-iso-orientation="side"/>
<path d="M307 120 C307 139 306 145 311 149 C317 154 323 148 319 143 C316 139 312 141 311 145" fill="none" stroke="#8adfff" stroke-width="2.4" stroke-linecap="round"/>
<circle cx="307" cy="117" r="4" fill="#83e6ff" stroke="#eaffff" stroke-width="1"/>
<path d="M292 159 C304 151 322 151 345 158 M292 165 C309 156 329 158 352 164" fill="none" stroke="#ef6b78" stroke-width="3" stroke-linecap="round"/>
<circle cx="303" cy="159" r="2.2" fill="#ffd6cc"/><circle cx="329" cy="158" r="2.2" fill="#ffd6cc"/>
<!-- heat moves outward; response path opposes the original rise -->
<path d="M126 113 C112 106 107 98 118 89" fill="none" stroke="#ffb563" stroke-width="2.4" stroke-dasharray="5 5" stroke-linecap="round" class="atlas-motion"/>
<path d="M204 119 C231 103 247 101 266 111" fill="none" stroke="#ffb563" stroke-width="2.4" stroke-dasharray="5 5" stroke-linecap="round"/>
<path d="M345 104 C368 86 382 80 397 83" fill="none" stroke="#ffb563" stroke-width="2.4" stroke-dasharray="5 5" stroke-linecap="round"/>
<path d="M392 77 L401 82 L392 86" fill="none" stroke="#ffe4a3" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M359 190 C306 220 228 221 181 204 C157 195 142 182 137 165" fill="none" stroke="#75e5d5" stroke-width="2.2" stroke-dasharray="5 6" stroke-linecap="round"/>
<polygon points="134,163 140,168 132,170" fill="#b9fff0"/>
<path d="M68 211 L112 211" fill="none" stroke="#ffbd70" stroke-width="1.8" stroke-dasharray="4 5" class="atlas-motion"/>
'''
labels = ''.join([
 '<text x="70" y="102" text-anchor="middle" fill="#ffe39a" font-family="Arial, Helvetica, sans-serif" font-size="18" font-weight="700">Chaud</text>',
 '<text x="170" y="70" text-anchor="middle" fill="#ffe36e" font-family="Arial, Helvetica, sans-serif" font-size="18" font-weight="700">Hypothalamus</text>',
 '<text x="185" y="260" text-anchor="middle" fill="#fff0d7" font-family="Arial, Helvetica, sans-serif" font-size="18" font-weight="700">Récepteurs</text>',
 '<text x="360" y="260" text-anchor="middle" fill="#aaffef" font-family="Arial, Helvetica, sans-serif" font-size="18" font-weight="700">Refroidissement</text>',
])
ART[4] = frame('SAN-004','SAN-004 · HOMÉOSTASIE','Une hausse de chaleur est détectée, intégrée par l’hypothalamus, puis contrée par sueur et vasodilatation cutanée; la perte de chaleur réduit le signal initial.',art,labels)

# SAN-005: human silhouette with central protected structures and peripheral branches.
art = iso_block(240,195,110,63,10)
# body volume and limb silhouettes.
art += '''<circle cx="240" cy="82" r="17" fill="url(#skin)" stroke="#fff1de" stroke-width="1.4"/>
<path d="M224 101 C208 103 196 111 193 128 L182 171 L194 176 L208 143 L211 173 L204 199 L219 202 L239 162 L260 202 L275 199 L268 173 L271 143 L286 176 L298 171 L287 128 C284 111 272 103 256 101 Z" fill="url(#blue)" stroke="#e8fbff" stroke-width="1.3" stroke-linejoin="round"/>
<path d="M216 112 L191 141 L173 174 L180 179 L205 154 L221 133 M264 112 L289 141 L307 174 L300 179 L275 154 L259 133" fill="none" stroke="#b4d5ff" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>
<!-- protective skull/vertebral column around the bright central nervous axis -->
<path d="M227 80 C228 69 237 64 246 67 C255 70 258 79 254 88 C249 98 234 98 229 90 Z" fill="none" stroke="#ffe7ce" stroke-width="2.1"/>
<path d="M240 94 C236 108 239 122 240 138 L240 183" fill="none" stroke="#ff837a" stroke-width="5" stroke-linecap="round"/>
<path d="M235 105 L245 105 M235 115 L245 115 M235 125 L245 125 M235 135 L245 135 M235 145 L245 145 M235 155 L245 155 M235 165 L245 165 M235 175 L245 175" stroke="#ffe4cd" stroke-width="1.5" stroke-linecap="round"/>
<path d="M229 78 C231 69 240 66 247 71 C253 74 253 82 248 87 C243 91 237 90 232 86 Z" fill="url(#brain)" stroke="#fff0e2" stroke-width="1.1"/>
<path d="M239 78 C243 75 246 77 248 80 M237 84 C241 81 245 83 247 86" fill="none" stroke="#ffe0ed" stroke-width="1.2"/>
<!-- peripheral sensory and motor bundles branch beyond the protected CNS -->
<path d="M239 112 C223 119 217 132 209 145 L185 171 M241 113 C257 119 264 134 272 146 L295 171 M239 137 C224 148 222 164 218 187 L216 197 M241 138 C255 150 258 166 264 188 L269 198" fill="none" stroke="#7fe4ff" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M213 143 L204 135 M270 145 L279 137 M220 183 L210 180 M263 183 L273 180" fill="none" stroke="#b9f5ff" stroke-width="1.4"/>
<!-- small isometric cranial/vertebral guard accent, visibly enclosing rather than replacing the CNS -->
<polygon points="214,93 228,85 242,93 228,101" fill="#a9ddff" stroke="#edfbff" stroke-width="1" opacity=".78" data-iso-face="true" data-iso-orientation="top"/>
<polygon points="214,93 228,101 228,106 214,98" fill="#457da0" stroke="#edfbff" stroke-width=".8" opacity=".84" data-iso-face="true" data-iso-orientation="front"/>
<polygon points="228,101 242,93 242,98 228,106" fill="#315a81" stroke="#edfbff" stroke-width=".8" opacity=".9" data-iso-face="true" data-iso-orientation="side"/>
<path d="M74 215 L111 215" fill="none" stroke="#7fe4ff" stroke-width="2" stroke-dasharray="4 5" class="atlas-motion"/>
'''
labels = ''.join([
 '<text x="156" y="260" text-anchor="middle" fill="#ffb1a6" font-family="Arial, Helvetica, sans-serif" font-size="18" font-weight="700">SNC</text>',
 '<text x="325" y="260" text-anchor="middle" fill="#a7efff" font-family="Arial, Helvetica, sans-serif" font-size="18" font-weight="700">SNP</text>',
])
ART[5] = frame('SAN-005','SAN-005 · SNC ET SNP','Le cerveau et la moelle épinière forment le système nerveux central protégé; les nerfs périphériques relient ce noyau au tronc et aux membres.',art,labels)

# SAN-006: a polysynaptic withdrawal arc, showing the spinal integration and flexor effector.
art = iso_block(240,200,100,58,9)
# patient context: upper trunk and reaching arm continue behind the exposed spinal cross-section.
art += '''<path d="M125 112 C139 104 160 107 172 117 L190 133 L184 193 L122 193 L118 146 Z" fill="url(#blue)" stroke="#e8fbff" stroke-width="1.3" stroke-linejoin="round"/>
<path d="M160 119 C202 109 238 115 278 124 C303 130 321 128 337 116" fill="none" stroke="url(#skin)" stroke-width="15" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M160 114 C202 104 238 110 278 119" fill="none" stroke="#fff0dc" stroke-width="1.2" stroke-linecap="round" opacity=".8"/>
'''
# three-dimensional spinal cross-section with dorsal/ventral side and gray-matter horns.
art += '''<polygon points="202,121 240,101 278,121 240,141" fill="#b9dcff" stroke="#f0fbff" stroke-width="1.3" data-iso-face="true" data-iso-orientation="top"/>
<polygon points="202,121 240,141 240,184 202,164" fill="url(#blue)" stroke="#e8fbff" stroke-width="1.2" data-iso-face="true" data-iso-orientation="front"/>
<polygon points="240,141 278,121 278,164 240,184" fill="#2b5177" stroke="#e8fbff" stroke-width="1.2" data-iso-face="true" data-iso-orientation="side"/>
<path d="M221 130 C224 121 234 119 240 126 C246 119 256 121 259 130 C255 136 252 140 248 143 C252 150 248 158 240 161 C232 158 228 150 232 143 C227 140 224 136 221 130 Z" fill="url(#brain)" stroke="#ffeef1" stroke-width="1.3"/>
<circle cx="229" cy="134" r="2.3" fill="#fff4c2"/><circle cx="251" cy="134" r="2.3" fill="#fff4c2"/>
<!-- spinal dorsal root ganglion, sensory entry, interneuron, motor exit -->
<path d="M202 137 C195 143 190 149 184 155" fill="none" stroke="#78e8ff" stroke-width="3" stroke-linecap="round"/>
<ellipse cx="184" cy="155" rx="7" ry="5" fill="url(#gold)" stroke="#fff5d5" stroke-width="1"/>
<path d="M212 136 C224 136 228 141 233 145" fill="none" stroke="#76eaff" stroke-width="2.2"/>
<circle cx="234" cy="145" r="3.2" fill="#ffe777" stroke="#fff8da" stroke-width="1"/>
<path d="M242 146 C249 150 254 155 263 159" fill="none" stroke="#ff9b8b" stroke-width="2.5"/>
<path d="M263 159 C294 166 320 164 349 148" fill="none" stroke="#ff9587" stroke-width="3" stroke-linecap="round"/>
<!-- lateral bent arm, warm contact stimulus, withdrawal direction, and flexor muscle -->
<path d="M333 116 C351 107 369 111 379 125 L392 140" fill="none" stroke="url(#skin)" stroke-width="13" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M333 116 C351 107 369 111 379 125" fill="none" stroke="#ffc49e" stroke-width="2.5" stroke-linecap="round"/>
<path d="M386 137 L395 135 L400 127 L403 128 L401 137 L406 130 L409 132 L406 140 L411 136 L414 139 L408 147 L400 150 L391 146 Z" fill="url(#skin)" stroke="#fff0dc" stroke-width="1.1" stroke-linejoin="round"/>
<path d="M402 132 L402 137 M407 134 L406 139 M411 139 L408 143" stroke="#ffe7d5" stroke-width=".8" stroke-linecap="round"/>
<path d="M414 134 L437 134 L437 152 L414 152 Z" fill="url(#gold)" stroke="#fff0c2" stroke-width="1.3"/>
<path d="M417 130 L421 123 M425 130 L429 121 M433 130 L437 123" stroke="#ffc46a" stroke-width="2" stroke-linecap="round"/>
<circle cx="409" cy="143" r="5" fill="#fff274" stroke="#fffbe0" stroke-width="1.1"/>
<path d="M353 112 C362 120 367 132 362 143 C359 151 351 155 342 156" fill="none" stroke="url(#coral)" stroke-width="8" stroke-linecap="round"/>
<path d="M369 160 C353 174 331 176 310 167" fill="none" stroke="#ffb399" stroke-width="1.7" stroke-dasharray="4 5" class="atlas-motion"/>
<polygon points="310,163 303,166 310,171" fill="#ffe4d1"/>
<!-- sensory and motor arc arrows are routed differently and never imply direct peripheral bypass -->
<path d="M409 143 C372 175 321 183 277 161" fill="none" stroke="#76eaff" stroke-width="2.2" stroke-dasharray="5 5" stroke-linecap="round" class="atlas-motion"/>
<path d="M277 154 C306 137 325 128 345 132" fill="none" stroke="#ff9789" stroke-width="2.3" stroke-dasharray="5 5" stroke-linecap="round"/>
<path d="M339 127 L348 131 L340 136" fill="none" stroke="#ffe1d8" stroke-width="1.4" stroke-linejoin="round"/>
<path d="M70 211 L101 211" fill="none" stroke="#76eaff" stroke-width="1.8" stroke-dasharray="4 5" class="atlas-motion"/>
'''
labels = ''.join([
 '<text x="441" y="99" text-anchor="end" fill="#fff1a5" font-family="Arial, Helvetica, sans-serif" font-size="18" font-weight="700">Récepteur</text>',
 '<text x="130" y="260" text-anchor="middle" fill="#a7f0ff" font-family="Arial, Helvetica, sans-serif" font-size="18" font-weight="700">Sensitif</text>',
 '<text x="230" y="260" text-anchor="middle" fill="#e0d0ff" font-family="Arial, Helvetica, sans-serif" font-size="18" font-weight="700">Intégration</text>',
 '<text x="330" y="260" text-anchor="middle" fill="#ffc0b2" font-family="Arial, Helvetica, sans-serif" font-size="18" font-weight="700">Moteur</text>',
 '<text x="408" y="260" text-anchor="middle" fill="#ffe1b3" font-family="Arial, Helvetica, sans-serif" font-size="18" font-weight="700">Muscle</text>',
])
ART[6] = frame('SAN-006','SAN-006 · RÉFLEXE SPINAL','Un stimulus cutané active un neurone sensitif, un relais dans la moelle, puis un neurone moteur qui contracte un muscle fléchisseur et retire le membre.',art,labels)

META = {
2: ("san-002-plans-anatomiques", "SAN-002 — Plans anatomiques et orientation", "Les plans sagittal, frontal et transverse sont des surfaces imaginaires qui définissent des coupes et des directions anatomiques.", ["plans anatomiques", "plans sagittal frontal transverse"], "Trois lames translucides s’orientent différemment autour d’une silhouette en position anatomique standard."),
3: ("san-003-cellules-humaines-et-tissus", "SAN-003 — Cellules humaines et tissus", "Les tissus épithélial, conjonctif, musculaire et nerveux se distinguent par l’organisation de leurs cellules et de leur matrice.", ["cellules humaines et tissus", "quatre types tissus"], "Quatre architectures tissulaires en relief montrent cellules serrées, matrice fibreuse, fibres contractiles et neurone ramifié."),
4: ("san-004-homeostasie", "SAN-004 — Homéostasie", "La rétroaction négative oppose une réponse à une variation physiologique afin de rapprocher une variable de sa plage de régulation.", ["homeostasie", "retroaction negative temperature"], "Une boucle thermique relie thermorécepteurs, hypothalamus, sueur et vasodilatation cutanée pour dissiper l’excès de chaleur."),
5: ("san-005-systeme-nerveux-central-peripherique", "SAN-005 — Système nerveux central et périphérique", "Le cerveau et la moelle épinière forment le système nerveux central; les nerfs périphériques assurent les échanges avec le reste du corps.", ["systeme nerveux central et peripherique", "SNC SNP cerveau moelle nerfs"], "Le cerveau et la moelle protégés sont reliés par des nerfs périphériques qui se ramifient vers le tronc et les membres."),
6: ("san-006-reflexe-reponse-nerveuse", "SAN-006 — Réflexe et réponse nerveuse", "Un réflexe spinal somatique relie un récepteur sensoriel, une intégration médullaire, un neurone moteur et un muscle effecteur.", ["reflexe arc nerveux", "arc reflexe spinal retrait"], "Un trajet sensitif gagne la moelle, y est intégré puis revient par une voie motrice vers le muscle fléchisseur."),
}


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    manifest_path = DOMAIN / "manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    for number, svg in ART.items():
        item_id, title, description, triggers, animation = META[number]
        svg_rel = f"holograms/{item_id}.svg"
        meta_rel = f"holograms/{item_id}.json"
        (DOMAIN / svg_rel).write_text(svg, encoding="utf-8")
        metadata = {
            "id": item_id,
            "title_fr": title,
            "domain_id": "health",
            "description_fr": description,
            "triggers": triggers,
            "svg": svg_rel,
            "research_report": REPORT,
            "animation_description_fr": animation,
        }
        (DOMAIN / meta_rel).write_text(json.dumps(metadata, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        entry = {"metadata": meta_rel, "svg": svg_rel}
        if entry not in manifest["holograms"]:
            manifest["holograms"].append(entry)
    manifest["research_report"] = REPORT
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Generated SAN-002–006: {len(ART)} original SVG assets")


if __name__ == "__main__":
    main()
