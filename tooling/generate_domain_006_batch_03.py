#!/usr/bin/env python3
"""Generate the independently researched SAN-007–011 educational SVG batch."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOMAIN = ROOT / "domains/006-sante"
OUT = DOMAIN / "holograms"
REPORT = "../../docs/reports/DOMAIN-6-RESEARCH-BATCH-03.md"

DEFS = '''<defs>
 <linearGradient id="teal" x1="0" y1="0" x2="1" y2="1" data-volume-tone-count="3"><stop stop-color="#e1ffff"/><stop offset=".48" stop-color="#55c9cf"/><stop offset="1" stop-color="#14566f"/></linearGradient>
 <linearGradient id="blue" x1="0" y1="0" x2="0" y2="1" data-volume-tone-count="3"><stop stop-color="#72d9e1"/><stop offset=".48" stop-color="#286f8c"/><stop offset="1" stop-color="#10273d"/></linearGradient>
 <linearGradient id="purple" x1="0" y1="0" x2="0" y2="1" data-volume-tone-count="3"><stop stop-color="#b6d2ff"/><stop offset=".48" stop-color="#4a6695"/><stop offset="1" stop-color="#202945"/></linearGradient>
 <linearGradient id="coral" x1="0" y1="0" x2="1" y2="1" data-volume-tone-count="3"><stop stop-color="#fff0d2"/><stop offset=".5" stop-color="#ff927e"/><stop offset="1" stop-color="#783b5e"/></linearGradient>
 <linearGradient id="gold" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#fff4c2"/><stop offset="1" stop-color="#e69b45"/></linearGradient>
 <linearGradient id="bone" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#fff8dc"/><stop offset=".55" stop-color="#e7d9ba"/><stop offset="1" stop-color="#938c83"/></linearGradient>
 <linearGradient id="skin" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#ffe3c3"/><stop offset=".32" stop-color="#e7a18a"/><stop offset=".33" stop-color="#f3c3a4"/><stop offset=".68" stop-color="#c97678"/><stop offset=".69" stop-color="#edb5a1"/><stop offset="1" stop-color="#86506c"/></linearGradient>
 <radialGradient id="cell"><stop stop-color="#ffdfea"/><stop offset="1" stop-color="#c86f96"/></radialGradient>
 <radialGradient id="rbc"><stop stop-color="#ffb6ae"/><stop offset=".45" stop-color="#d75563"/><stop offset=".7" stop-color="#a92d4e"/><stop offset="1" stop-color="#ff9e91"/></radialGradient>
</defs>'''
STYLE = '<style>@keyframes flow{to{stroke-dashoffset:-24}}.atlas-motion{animation:flow 5.8s linear infinite}.atlas-motion-off .atlas-motion{animation:none !important}</style>'


def iso_block(cx: float, y: float, w: float, h: float = 9) -> str:
    d = w * 0.57735026919
    a, b, c, z = (cx-w/2, y), (cx, y-d/2), (cx+w/2, y), (cx, y+d/2)
    ad, zd, cd = (a[0], a[1]+h), (z[0], z[1]+h), (c[0], c[1]+h)
    pts = lambda values: " ".join(f"{x:.1f},{yy:.1f}" for x, yy in values)
    attrs = 'stroke="#e1ffff" stroke-width="1.1" stroke-linejoin="round" data-iso-face="true"'
    return (
        f'<polygon points="{pts((a,b,c,z))}" fill="url(#teal)" {attrs} data-iso-orientation="top"/>'
        f'<polygon points="{pts((a,z,zd,ad))}" fill="url(#blue)" {attrs} data-iso-orientation="front"/>'
        f'<polygon points="{pts((z,c,cd,zd))}" fill="url(#purple)" {attrs} data-iso-orientation="side"/>'
    )


def frame(title: str, description: str, art: str, labels: str, shadow_y: int = 236) -> str:
    return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 300" preserveAspectRatio="xMidYMid meet" data-safe-margin="8%" data-depth-pass="1" data-depth-gradient-count="6" data-isometric-scene="true">
<title>{title}</title><desc>{description}</desc>{STYLE}{DEFS}
<g class="depth-scene" data-safe-bounds="40 24 400 252">
<text x="240" y="43" text-anchor="middle" fill="#effcff" font-family="Arial, Helvetica, sans-serif" font-size="18" font-weight="700">{title}</text>
<ellipse class="depth-ground-shadow" cx="240" cy="{shadow_y}" rx="190" ry="2.4" fill="#01070c" opacity=".9"/>
{art}
</g>
{labels}
</svg>'''

# SAN-007 — gland map, hormone-bearing blood flow and a receptor-specific target.
art = iso_block(236, 190, 100) + iso_block(384, 190, 70)
art += '''<!-- translucent torso and head orient endocrine structures anatomically -->
<circle cx="153" cy="80" r="13" fill="url(#skin)" stroke="#fff0dc" stroke-width="1.2"/>
<path d="M140 96 C126 98 118 108 117 121 L112 170 L125 177 L132 138 L134 207 L174 207 L176 138 L184 177 L197 170 L189 121 C188 108 180 98 166 96 Z" fill="url(#blue)" fill-opacity=".7" stroke="#dffbff" stroke-width="1.3" stroke-linejoin="round"/>
<path d="M152 91 C146 100 145 105 151 108 C157 110 162 104 157 97" fill="#ffd85f" stroke="#fff3b4" stroke-width="1.3"/>
<!-- recognizable endocrine landmarks: neck thyroid, adrenal caps, pancreas, gonads -->
<path d="M147 114 C139 110 136 119 141 125 C145 130 151 126 153 123 C155 126 161 130 165 125 C170 119 167 110 159 114 L153 118 Z" fill="#ff9c8e" stroke="#ffe8dc" stroke-width="1.1"/>
<path d="M137 146 Q143 138 148 145 L145 152 Q139 154 137 146 M158 145 Q164 138 170 146 Q168 154 161 152 Z" fill="#ffd06e" stroke="#fff2c6" stroke-width="1"/>
<path d="M145 166 C152 159 166 160 173 165 C167 171 153 173 145 169 Z" fill="#ffbd72" stroke="#fff0d8" stroke-width="1"/>
<circle cx="145" cy="191" r="4" fill="#df98d8" stroke="#fff0ff" stroke-width="1"/><circle cx="164" cy="191" r="4" fill="#df98d8" stroke="#fff0ff" stroke-width="1"/>
<!-- blood channel curls out of the anatomical map toward a remote tissue -->
<path d="M185 132 C213 119 216 151 241 150 L318 150 C333 150 340 139 350 132" fill="none" stroke="#ff958c" stroke-width="13" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M184 132 C212 119 216 151 241 150 L318 150 C333 150 340 139 350 132" fill="none" stroke="#ffd0bb" stroke-width="1.2" stroke-linecap="round"/>
<path d="M225 145 L258 145" fill="none" stroke="#fff0d4" stroke-width="2.2" stroke-dasharray="4 6" class="atlas-motion atlas-flow"/>
<!-- small hormone ligands moving in blood; only the matching target has a receptor -->
<circle cx="239" cy="138" r="3.4" fill="#ffe36e" stroke="#fff8d2" stroke-width=".8"/><circle cx="281" cy="156" r="3.4" fill="#ffe36e" stroke="#fff8d2" stroke-width=".8"/><circle cx="318" cy="141" r="3.4" fill="#ffe36e" stroke="#fff8d2" stroke-width=".8"/>
<path d="M357 118 C374 108 400 117 405 134 C410 151 397 168 380 168 C363 168 351 153 355 137 Z" fill="url(#cell)" stroke="#ffe7f0" stroke-width="1.5"/>
<ellipse cx="379" cy="141" rx="8" ry="6" fill="#783b67" stroke="#ffd8eb" stroke-width="1"/>
<path d="M354 131 L346 131 L342 125 M354 138 L344 138 L340 144" fill="none" stroke="#ffe36e" stroke-width="2.2" stroke-linecap="round"/>
<circle cx="343" cy="131" r="3" fill="#ffe36e" stroke="#fff8d2" stroke-width=".8"/>
<path d="M348 188 L382 188" fill="none" stroke="#8be4ff" stroke-width="2" stroke-dasharray="4 5" class="atlas-motion atlas-flow"/>
'''
labels = ''.join([
 '<text x="102" y="260" text-anchor="middle" fill="#ffe39a" font-family="Arial, Helvetica, sans-serif" font-size="18" font-weight="700">Glandes</text>',
 '<text x="260" y="260" text-anchor="middle" fill="#ffb7a8" font-family="Arial, Helvetica, sans-serif" font-size="18" font-weight="700">Hormones</text>',
 '<text x="389" y="260" text-anchor="middle" fill="#d6c8ff" font-family="Arial, Helvetica, sans-serif" font-size="18" font-weight="700">Cible</text>',
])

# SAN-008 — original side-perspective elbow lever with contracted biceps and tendon.
art2 = iso_block(235, 190, 100) + iso_block(305, 190, 80)
art2 += '''<!-- shoulder and upper arm create a readable bent-limb silhouette -->
<path d="M127 100 C143 88 165 88 181 100 L223 141" fill="none" stroke="url(#skin)" stroke-width="31" stroke-linecap="round"/>
<path d="M127 91 C146 82 164 84 179 96" fill="none" stroke="#fff0dc" stroke-width="2" stroke-linecap="round"/>
<!-- humerus and the paired forearm bones, with rounded articular ends -->
<path d="M143 103 L213 157" fill="none" stroke="url(#bone)" stroke-width="13" stroke-linecap="round"/>
<path d="M145 99 L213 151" fill="none" stroke="#fffced" stroke-width="2.2" stroke-linecap="round"/>
<circle cx="220" cy="160" r="12" fill="url(#bone)" stroke="#fff8df" stroke-width="1.3"/>
<path d="M222 163 L286 117" fill="none" stroke="url(#bone)" stroke-width="10" stroke-linecap="round"/>
<path d="M224 171 L292 124" fill="none" stroke="url(#bone)" stroke-width="7" stroke-linecap="round"/>
<path d="M222 159 L284 113" fill="none" stroke="#fffced" stroke-width="1.8" stroke-linecap="round"/>
<!-- contracted biceps belly sits anteriorly; narrow tendon inserts on radius -->
<path d="M158 107 C165 91 185 94 199 108 C208 117 209 132 201 142 C193 151 181 145 174 134 Z" fill="url(#coral)" stroke="#fff0dc" stroke-width="1.5"/>
<path d="M198 135 C207 145 217 151 228 157" fill="none" stroke="#ffe3cf" stroke-width="5" stroke-linecap="round"/>
<path d="M166 107 C176 101 188 105 196 115" fill="none" stroke="#fff0dd" stroke-width="1.6" stroke-linecap="round"/>
<!-- simplified shoulder cuff, elbow capsule and joint gap -->
<path d="M122 102 C128 87 143 84 154 94" fill="none" stroke="#a7f1ff" stroke-width="4" stroke-linecap="round"/>
<path d="M214 149 C219 145 226 148 229 154 M215 170 C220 175 228 172 231 166" fill="none" stroke="#a7f1ff" stroke-width="2" stroke-linecap="round"/>
<path d="M284 116 L304 101" fill="none" stroke="url(#skin)" stroke-width="14" stroke-linecap="round"/>
<!-- lifted load and lever-motion arc; this is a mechanical illustration, not exercise advice -->
<path d="M296 95 L321 95 M304 90 L304 101 M313 90 L313 101" stroke="#ffe39a" stroke-width="3" stroke-linecap="round"/>
<path d="M264 180 C297 169 315 147 312 123" fill="none" stroke="#a7f1ff" stroke-width="2.4" stroke-dasharray="5 5" class="atlas-motion atlas-flow"/>
<path d="M190 154 C204 145 211 141 220 140" fill="none" stroke="#ffb7a8" stroke-width="2.2" stroke-dasharray="4 5"/>
'''
labels2 = ''.join([
 '<text x="116" y="260" text-anchor="middle" fill="#fff0d7" font-family="Arial, Helvetica, sans-serif" font-size="18" font-weight="700">Os</text>',
 '<text x="239" y="260" text-anchor="middle" fill="#a7f1ff" font-family="Arial, Helvetica, sans-serif" font-size="18" font-weight="700">Articulation</text>',
 '<text x="367" y="260" text-anchor="middle" fill="#ffb7a8" font-family="Arial, Helvetica, sans-serif" font-size="18" font-weight="700">Muscle</text>',
])

# SAN-009 — cutaway skin cube with distinct barrier, dermal accessories and subcutaneous fat.
art3 = iso_block(240, 194, 90)
art3 += '''<!-- raised epidermal roof and three visibly stratified cross-section faces -->
<polygon points="135,118 240,57.4 345,118 240,178.6" fill="#ffc89d" stroke="#fff0dc" stroke-width="1.5" data-iso-face="true" data-iso-orientation="top"/>
<polygon points="135,118 240,178.6 240,230 135,169.4" fill="#cf8a78" stroke="#fff0dc" stroke-width="1.4" data-iso-face="true" data-iso-orientation="front"/>
<polygon points="240,178.6 345,118 345,169.4 240,230" fill="#a35c70" stroke="#ffe6d7" stroke-width="1.4" data-iso-face="true" data-iso-orientation="side"/>
<!-- epidermal boundary, vascular dermis, then a distinct fatty hypodermal band -->
<path d="M135 128 L240 188.6 L345 128" fill="none" stroke="#ff9e8d" stroke-width="2.8" stroke-linecap="round"/>
<polygon points="135,156 240,216.6 240,230 135,169.4" fill="#e5ad60" stroke="#fff0cf" stroke-width=".9"/>
<polygon points="240,216.6 345,156 345,169.4 240,230" fill="#b87950" stroke="#ffe7c2" stroke-width=".9"/>
<path d="M135 156 L240 216.6 L345 156" fill="none" stroke="#ffe39a" stroke-width="1.5"/>
<!-- follicle enters from surface into dermis; hair exits above the barrier -->
<path d="M180 91 C181 109 180 121 184 139 C187 155 194 158 199 146 C204 132 198 117 196 105" fill="none" stroke="#b09aa8" stroke-width="5" stroke-linecap="round"/>
<path d="M188 111 C177 125 176 146 188 157 C200 146 202 125 190 111 Z" fill="#f4b191" stroke="#ffe4d0" stroke-width="1.2"/>
<!-- coiled sweat gland and duct travel through dermis to a surface pore -->
<path d="M281 170 C268 162 273 151 286 154 C299 157 298 171 285 174 C270 178 270 190 284 192 C300 194 306 181 298 174 C292 169 286 171 285 176" fill="none" stroke="#a7f1ff" stroke-width="3" stroke-linecap="round"/>
<path d="M285 154 C280 137 267 128 252 123 L240 119" fill="none" stroke="#a7f1ff" stroke-width="2.2" stroke-linecap="round"/>
<circle cx="239" cy="118" r="3.5" fill="#eaffff" stroke="#bff5ff" stroke-width="1"/>
<!-- sensory receptor, dermal capillaries, and hypodermal fat lobules -->
<ellipse cx="334" cy="150" rx="9" ry="6" fill="#fff0c5" stroke="#fff9e3" stroke-width="1.2"/>
<path d="M318 169 C334 158 347 160 362 167 M318 176 C335 166 349 168 365 175" fill="none" stroke="#ef717f" stroke-width="3" stroke-linecap="round"/>
<path d="M135 148.4 L240 209 L345 148.4" fill="none" stroke="#ffe39a" stroke-width="2.2"/>
<ellipse cx="173" cy="166" rx="9" ry="5" fill="#ffe29b" stroke="#fff1cb" stroke-width="1"/><ellipse cx="207" cy="186" rx="9" ry="5" fill="#ffe29b" stroke="#fff1cb" stroke-width="1"/>
<ellipse cx="273" cy="186" rx="9" ry="5" fill="#ffe29b" stroke="#fff1cb" stroke-width="1"/><ellipse cx="307" cy="166" rx="9" ry="5" fill="#ffe29b" stroke="#fff1cb" stroke-width="1"/>
<!-- an external particle meets the intact surface: a visual barrier cue, not a pathogen claim -->
<path d="M130 73 L138 59 L146 73 Z" fill="#d6c8ff" stroke="#f1eaff" stroke-width="1.2"/>
<path d="M138 79 L138 90" stroke="#a7f1ff" stroke-width="2" stroke-dasharray="3 4"/>
<path d="M149 119 C176 130 195 132 217 128" fill="none" stroke="#b6dfff" stroke-width="1.8" stroke-dasharray="3 5" class="atlas-motion atlas-flow"/>
<path d="M124 85 L132 93 M145 84 L151 91" stroke="#ffe39a" stroke-width="2" stroke-linecap="round"/>
'''
labels3 = ''.join([
 '<text x="112" y="260" text-anchor="middle" fill="#fff0d7" font-family="Arial, Helvetica, sans-serif" font-size="18" font-weight="700">Épiderme</text>',
 '<text x="240" y="260" text-anchor="middle" fill="#ffb7a8" font-family="Arial, Helvetica, sans-serif" font-size="18" font-weight="700">Derme</text>',
 '<text x="368" y="260" text-anchor="middle" fill="#ffe39a" font-family="Arial, Helvetica, sans-serif" font-size="18" font-weight="700">Hypoderme</text>',
])

# SAN-010 — centrifuged blood and magnified formed elements; buffy coat deliberately enlarged.
art4 = iso_block(245, 194, 90) + iso_block(375, 194, 70)
art4 += '''<!-- tilted specimen tube with rounded glass wall, cap and separated contents -->
<path d="M166 83 L166 180 C166 196 182 205 199 205 C216 205 232 196 232 180 L232 83 Z" fill="#dffaff" fill-opacity=".12" stroke="#e4fbff" stroke-width="2.2"/>
<path d="M170 84 L170 143 L228 143 L228 84 Z" fill="#ffd982" fill-opacity=".94" stroke="#fff0c3" stroke-width=".8"/>
<path d="M170 146 L228 146 L228 151 L170 151 Z" fill="#fff4d5" stroke="#fffdf1" stroke-width=".8"/>
<path d="M170 154 L170 180 C170 193 182 200 199 200 C216 200 228 193 228 180 L228 154 Z" fill="#c8435c" stroke="#ffb2a5" stroke-width=".8"/>
<path d="M160 77 L238 77 L238 87 Q199 94 160 87 Z" fill="url(#purple)" stroke="#eaf6ff" stroke-width="1.4"/>
<path d="M177 95 L177 137 M221 95 L221 137" stroke="#fff8df" stroke-width="1.2" opacity=".75"/>
<path d="M178 120 L220 120" stroke="#fff0c3" stroke-width="1.6" stroke-dasharray="3 5" class="atlas-motion atlas-flow"/>
<!-- centrifuge rotor gives the sample a clear laboratory context without implying a test result -->
<path d="M144 205 Q199 225 254 205 L264 214 Q199 239 134 214 Z" fill="url(#blue)" stroke="#dffaff" stroke-width="1.2"/>
<!-- magnifier window floats beside tube and enlarges representative elements in plasma -->
<circle cx="335" cy="131" r="61" fill="#0c1a2a" fill-opacity=".85" stroke="#a7f1ff" stroke-width="2.2"/>
<path d="M378 174 L414 210" stroke="#a7f1ff" stroke-width="10" stroke-linecap="round"/>
<path d="M378 174 L414 210" stroke="#e6fdff" stroke-width="2" stroke-linecap="round"/>
<!-- biconcave red cell, nucleated leukocyte, and tiny platelet fragments -->
<ellipse cx="311" cy="123" rx="21" ry="14" fill="url(#rbc)" stroke="#ffc6bb" stroke-width="1.3"/>
<ellipse cx="311" cy="123" rx="8" ry="5" fill="#ffcac2" opacity=".9"/>
<path d="M344 104 C354 96 369 103 370 114 C373 124 366 133 354 132 C343 130 337 114 344 104 Z" fill="url(#cell)" stroke="#fff0f2" stroke-width="1.2"/>
<path d="M346 110 C350 105 358 107 360 112 C364 118 357 124 351 122 C345 121 343 115 346 110 Z" fill="#743d69"/>
<path d="M326 151 L332 147 L336 153 L331 158 Z M352 151 L358 148 L362 153 L357 157 Z M371 138 L376 136 L378 141 L373 144 Z" fill="#ffe6a0" stroke="#fff6d5" stroke-width=".8"/>
<path d="M233 127 C258 115 270 115 280 119" fill="none" stroke="#a7f1ff" stroke-width="1.8" stroke-dasharray="4 5"/>
'''
labels4 = ''.join([
 '<text x="145" y="260" text-anchor="middle" fill="#ffe39a" font-family="Arial, Helvetica, sans-serif" font-size="18" font-weight="700">Plasma</text>',
 '<text x="337" y="260" text-anchor="middle" fill="#a7f1ff" font-family="Arial, Helvetica, sans-serif" font-size="18" font-weight="700">Éléments figurés</text>',
])

# SAN-011 — complete pulmonary/systemic loop around a four-chamber heart in body context.
art5 = iso_block(240, 194, 90) + iso_block(325, 194, 70)
art5 += '''<!-- frontal body silhouette establishes that the circuit supplies and returns from tissues -->
<circle cx="240" cy="80" r="12" fill="url(#skin)" stroke="#fff0dc" stroke-width="1.2"/>
<path d="M228 95 C214 98 207 107 205 120 L199 167 L211 172 L220 137 L221 204 L259 204 L260 137 L270 172 L282 167 L275 120 C273 107 266 98 252 95 Z" fill="url(#blue)" fill-opacity=".55" stroke="#dffaff" stroke-width="1.1" stroke-linejoin="round"/>
<!-- paired lungs frame the heart; alveolar texture is reduced to clusters -->
<path d="M224 107 C210 104 205 117 207 136 C209 150 216 155 227 146 L237 124 L235 111 Z" fill="#b6dfff" fill-opacity=".82" stroke="#e9f8ff" stroke-width="1.2"/>
<path d="M256 107 C270 104 275 117 273 136 C271 150 264 155 253 146 L243 124 L245 111 Z" fill="#b6dfff" fill-opacity=".82" stroke="#e9f8ff" stroke-width="1.2"/>
<path d="M214 119 L225 132 M216 137 L228 126 M266 119 L255 132 M264 137 L252 126" stroke="#f0fbff" stroke-width="1"/>
<!-- four chambers are separated by a septum; right/left follow the body's orientation -->
<path d="M234 131 C226 124 217 130 219 139 C220 145 230 151 240 157 C250 151 260 145 261 139 C263 130 254 124 246 131 L240 137 Z" fill="url(#coral)" stroke="#fff0df" stroke-width="1.4"/>
<path d="M240 137 L240 155 M231 136 L238 139 M242 140 L250 135" fill="none" stroke="#fff2db" stroke-width="1"/>
<circle cx="230" cy="139" r="2.1" fill="#7b3e66"/><circle cx="250" cy="139" r="2.1" fill="#7b3e66"/>
<!-- pulmonary path: low-oxygen blood reaches lungs; oxygenated return enters the left heart -->
<path d="M229 145 C215 150 213 140 216 127 C218 119 221 115 225 113" fill="none" stroke="#77e8ff" stroke-width="4" stroke-linecap="round"/>
<polygon points="220,118 226,108 230,119" fill="#a7f1ff" stroke="#e8fcff" stroke-width=".8"/>
<path d="M255 113 C260 118 262 126 259 133 C256 139 251 141 249 144" fill="none" stroke="#ff9a8b" stroke-width="4" stroke-linecap="round"/>
<polygon points="247,138 256,144 248,149" fill="#ffb7a8" stroke="#fff0e8" stroke-width=".8"/>
<!-- systemic outflow and return arcs reach peripheral capillary beds in the limbs -->
<path d="M249 144 C276 151 288 165 286 184 C283 203 267 211 256 203" fill="none" stroke="#ff9a8b" stroke-width="4" stroke-linecap="round"/>
<path d="M222 202 C208 207 195 197 194 181 C193 164 205 153 229 145" fill="none" stroke="#77e8ff" stroke-width="4" stroke-linecap="round"/>
<path d="M229 145 C215 150 213 140 216 127 C218 119 221 115 225 113 M255 113 C260 118 262 126 259 133 C256 139 251 141 249 144 M249 144 C276 151 288 165 286 184 C283 203 267 211 256 203 M222 202 C208 207 195 197 194 181 C193 164 205 153 229 145" fill="none" stroke="#f0fcff" stroke-width="1.2" stroke-dasharray="2 8" stroke-linecap="round" class="atlas-motion atlas-flow"/>
<!-- distant tissue exchange beds, not a single terminal organ -->
<path d="M286 181 C303 170 312 165 320 162 M194 181 C177 169 169 164 160 160" fill="none" stroke="#ffb7a8" stroke-width="2.1" stroke-linecap="round"/>
<path d="M160 160 L170 167 L160 173 M320 162 L310 169 L320 175" fill="none" stroke="#a7f1ff" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/>
'''
labels5 = ''.join([
 '<text x="130" y="260" text-anchor="middle" fill="#b6dfff" font-family="Arial, Helvetica, sans-serif" font-size="18" font-weight="700">Poumons</text>',
 '<text x="240" y="260" text-anchor="middle" fill="#ffb7a8" font-family="Arial, Helvetica, sans-serif" font-size="18" font-weight="700">Cœur</text>',
 '<text x="350" y="260" text-anchor="middle" fill="#a7f1ff" font-family="Arial, Helvetica, sans-serif" font-size="18" font-weight="700">Tissus</text>',
])

ART = {
    7: ("san-007-systeme-endocrinien", "SAN-007 — Système endocrinien", "Des glandes endocrines libèrent des hormones dans le sang; une cellule à récepteur compatible répond au signal circulant.", ["systeme endocrinien", "hormones glandes endocrine", "cellule cible recepteur hormone"], "Des marqueurs hormonaux parcourent lentement le vaisseau, de régions glandulaires vers une cellule cible portant le récepteur correspondant."),
    8: ("san-008-systeme-musculosquelettique", "SAN-008 — Système musculosquelettique", "Au coude, un muscle squelettique transmet sa traction par un tendon à l’avant-bras; l’articulation permet le mouvement des os.", ["systeme musculosquelettique", "muscle os articulation mouvement", "coude biceps tendon"], "La contraction du biceps est suivie d’une traction tendineuse et d’une flexion lente de l’avant-bras autour du coude."),
    9: ("san-009-peau-et-barrieres-corporelles", "SAN-009 — Peau et barrières corporelles", "La peau associe un épiderme protecteur et un derme vivant; l’hypoderme sous-cutané contient notamment du tissu adipeux.", ["peau et barrieres corporelles", "epiderme derme hypoderme", "peau sensation protection"], "Un repère lumineux glisse sur la surface tandis que la coupe révèle follicule, glande sudoripare et réseau sensoriel sous la barrière."),
    10: ("san-010-sang-et-composants", "SAN-010 — Sang et ses composants", "Le plasma est le milieu fluide des globules rouges, des globules blancs et des fragments cellulaires que sont les plaquettes.", ["sang et composants", "plasma globules rouges blancs plaquettes", "elements figures sang"], "Le tube montre les couches après centrifugation; le hublot agrandit les globules rouges, un leucocyte et des fragments plaquettaires."),
    11: ("san-011-circulation-sanguine", "SAN-011 — Circulation sanguine", "Le circuit pulmonaire relie cœur et poumons; le circuit systémique distribue le sang aux tissus et le ramène au cœur.", ["circulation sanguine", "circuit pulmonaire systemique", "trajet sang coeur poumons tissus"], "Des repères lumineux progressent lentement sur les voies pulmonaire et systémique, de façon continue entre cœur, poumons et tissus."),
}

SCENES = {7: (art, labels), 8: (art2, labels2), 9: (art3, labels3), 10: (art4, labels4), 11: (art5, labels5)}


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    manifest_path = DOMAIN / "manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    for number, (slug, title, description, triggers, animation) in ART.items():
        svg_rel = f"holograms/{slug}.svg"
        meta_rel = f"holograms/{slug}.json"
        artwork, labels = SCENES[number]
        (DOMAIN / svg_rel).write_text(frame(title, description, artwork, labels), encoding="utf-8")
        metadata = {
            "id": slug,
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
    print(f"Generated SAN-007–011: {len(ART)} original SVG assets")


if __name__ == "__main__":
    main()
