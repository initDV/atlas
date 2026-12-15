#!/usr/bin/env python3
"""Generate the individually researched SAN-012–016 educational SVG batch."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOMAIN = ROOT / "domains/006-sante"
OUT = DOMAIN / "holograms"
REPORT = "../../docs/reports/DOMAIN-6-RESEARCH-BATCH-04.md"

DEFS = '''<defs>
 <linearGradient id="teal" x1="0" y1="0" x2="1" y2="1" data-volume-tone-count="3"><stop stop-color="#e1ffff"/><stop offset=".48" stop-color="#55c9cf"/><stop offset="1" stop-color="#14566f"/></linearGradient>
 <linearGradient id="blue" x1="0" y1="0" x2="0" y2="1" data-volume-tone-count="3"><stop stop-color="#72d9e1"/><stop offset=".48" stop-color="#286f8c"/><stop offset="1" stop-color="#10273d"/></linearGradient>
 <linearGradient id="purple" x1="0" y1="0" x2="0" y2="1" data-volume-tone-count="3"><stop stop-color="#b6d2ff"/><stop offset=".48" stop-color="#4a6695"/><stop offset="1" stop-color="#202945"/></linearGradient>
 <linearGradient id="coral" x1="0" y1="0" x2="1" y2="1" data-volume-tone-count="3"><stop stop-color="#fff0d2"/><stop offset=".5" stop-color="#ff927e"/><stop offset="1" stop-color="#783b5e"/></linearGradient>
 <linearGradient id="gold" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#fff4c2"/><stop offset="1" stop-color="#e69b45"/></linearGradient>
 <linearGradient id="skin" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#ffe3c3"/><stop offset=".5" stop-color="#e7a18a"/><stop offset="1" stop-color="#86506c"/></linearGradient>
 <linearGradient id="vessel" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#ffb8a9"/><stop offset=".48" stop-color="#ca5168"/><stop offset="1" stop-color="#7c294b"/></linearGradient>
 <radialGradient id="heart"><stop stop-color="#ffb09c"/><stop offset="1" stop-color="#a94062"/></radialGradient>
 <radialGradient id="alveolus"><stop stop-color="#f4fdff"/><stop offset=".72" stop-color="#bcecff"/><stop offset="1" stop-color="#5fa8c4"/></radialGradient>
 <radialGradient id="cell"><stop stop-color="#ffe2e9"/><stop offset="1" stop-color="#ca7297"/></radialGradient>
 <radialGradient id="rbc"><stop stop-color="#ffb6ae"/><stop offset=".42" stop-color="#d75563"/><stop offset=".72" stop-color="#a92d4e"/><stop offset="1" stop-color="#ff9e91"/></radialGradient>
</defs>'''
STYLE = '<style>@keyframes flow{to{stroke-dashoffset:-24}}.atlas-motion{animation:flow 6s linear infinite}.atlas-motion-off .atlas-motion{animation:none !important}</style>'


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


def frame(title: str, description: str, art: str, labels: str) -> str:
    return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 300" preserveAspectRatio="xMidYMid meet" data-safe-margin="8%" data-depth-pass="1" data-depth-gradient-count="8" data-isometric-scene="true">
<title>{title}</title><desc>{description}</desc>{STYLE}{DEFS}
<g class="depth-scene" data-safe-bounds="40 24 400 252">
<text x="240" y="43" text-anchor="middle" fill="#effcff" font-family="Arial, Helvetica, sans-serif" font-size="18" font-weight="700">{title}</text>
<ellipse class="depth-ground-shadow" cx="240" cy="236" rx="190" ry="2.4" fill="#01070c" opacity=".9"/>
{art}
</g>
{labels}
</svg>'''

# SAN-012 — four-chamber cutaway and coordinated filling/ejection/relaxation.
a12 = iso_block(231, 190, 100) + iso_block(354, 190, 75)
a12 += '''<path d="M240 92 C221 75 192 88 196 114 C200 138 220 160 240 179 C260 160 280 138 284 114 C288 88 259 75 240 92 Z" fill="url(#heart)" stroke="#fff0df" stroke-width="1.6"/>
<!-- atria sit superiorly; ventricles inferiorly, with a septum between right and left -->
<path d="M201 108 C207 98 223 99 235 110 L235 132 C223 136 210 130 202 121 Z" fill="#56b9d0" stroke="#e4fbff" stroke-width="1.1"/>
<path d="M245 110 C257 99 273 98 279 108 L278 121 C270 130 257 136 245 132 Z" fill="#ff9b8c" stroke="#fff0dc" stroke-width="1.1"/>
<path d="M202 124 C211 132 222 136 235 134 L237 163 C225 155 210 143 202 124 Z" fill="#287d9e" stroke="#e4fbff" stroke-width="1.1"/>
<path d="M243 134 C256 136 267 132 277 124 C270 143 255 155 243 163 Z" fill="#d45069" stroke="#fff0dc" stroke-width="1.1"/>
<path d="M240 108 L240 163 M235 133 L240 137 L245 133" fill="none" stroke="#fff7e8" stroke-width="1.6" stroke-linecap="round"/>
<!-- valve leaflets separate atria from ventricles; semilunar gates sit at the outlets -->
<path d="M222 131 L229 137 L235 131 M245 131 L251 137 L258 131" fill="none" stroke="#fff3d7" stroke-width="2" stroke-linecap="round"/>
<path d="M217 96 C213 82 208 73 200 68 M261 96 C268 83 276 78 286 76" fill="none" stroke="#7ce7ff" stroke-width="5" stroke-linecap="round"/>
<path d="M261 95 C260 82 263 72 273 65 M224 96 C219 82 218 73 223 67" fill="none" stroke="#ffb29d" stroke-width="5" stroke-linecap="round"/>
<path d="M208 67 L198 67 M279 67 L290 67" stroke="#eaffff" stroke-width="2"/>
<!-- slow phase trace encircles the heart; separate from any rapid visual pulsing -->
<path d="M157 111 C167 79 196 61 229 62 C264 62 294 82 302 111 C310 141 292 168 266 179" fill="none" stroke="#ffe39a" stroke-width="2.1" stroke-dasharray="4 7" stroke-linecap="round" class="atlas-motion"/>
<path d="M294 168 L267 180 L279 156" fill="none" stroke="#ffe39a" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M170 190 L205 190" fill="none" stroke="#a7f1ff" stroke-width="1.8" stroke-dasharray="3 5" class="atlas-motion"/>
'''
l12 = ''.join([
 '<text x="106" y="260" text-anchor="middle" fill="#a7f1ff" font-family="Arial, Helvetica, sans-serif" font-size="18" font-weight="700">Remplissage</text>',
 '<text x="240" y="260" text-anchor="middle" fill="#ffb7a8" font-family="Arial, Helvetica, sans-serif" font-size="18" font-weight="700">Systole</text>',
 '<text x="375" y="260" text-anchor="middle" fill="#ffe39a" font-family="Arial, Helvetica, sans-serif" font-size="18" font-weight="700">Diastole</text>',
])

# SAN-013 — one alveolus and a wraparound pulmonary capillary show opposite diffusion paths.
a13 = iso_block(204, 190, 100) + iso_block(352, 190, 75)
a13 += '''<path d="M73 108 C99 108 107 108 126 108" fill="none" stroke="#b6eaff" stroke-width="17" stroke-linecap="round"/>
<path d="M72 103 C99 103 109 103 127 103" fill="none" stroke="#f2fcff" stroke-width="2" stroke-linecap="round"/>
<path d="M122 108 C132 108 136 116 142 124" fill="none" stroke="#b6eaff" stroke-width="10" stroke-linecap="round"/>
<circle cx="174" cy="129" r="50" fill="url(#alveolus)" stroke="#e4fbff" stroke-width="2"/>
<path d="M144 131 C148 112 163 101 181 103 C200 105 210 120 205 139 C201 156 185 165 167 158 C151 153 141 144 144 131 Z" fill="#eefaff" fill-opacity=".55" stroke="#f7ffff" stroke-width="1.4"/>
<!-- pulmonary capillary loops follow the alveolar wall: low-O2 inlet, high-O2 outlet -->
<path d="M208 88 C226 82 241 92 241 106 C242 121 226 128 219 139 C213 150 221 166 239 166 C256 166 268 151 264 136 C261 124 247 116 249 103 C251 92 264 87 277 94" fill="none" stroke="#5ed9f2" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M208 88 C226 82 241 92 241 106 C242 121 226 128 219 139 C213 150 221 166 239 166 C256 166 268 151 264 136 C261 124 247 116 249 103 C251 92 264 87 277 94" fill="none" stroke="#ff9e91" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>
<!-- erythrocytes move through the capillary, but remain inside its lumen -->
<ellipse cx="224" cy="91" rx="7" ry="4.2" fill="#ba3f5a" stroke="#ffc7bd" stroke-width=".8"/>
<ellipse cx="231" cy="158" rx="7" ry="4.2" fill="#db5366" stroke="#ffd2c4" stroke-width=".8"/>
<ellipse cx="262" cy="100" rx="7" ry="4.2" fill="#e15d67" stroke="#ffd2c4" stroke-width=".8"/>
<!-- oxygen crosses alveolar wall into blood; carbon dioxide travels the reverse way -->
<circle cx="184" cy="119" r="4" fill="#67ddff" stroke="#f0fdff" stroke-width="1"/><circle cx="191" cy="132" r="3" fill="#67ddff" stroke="#f0fdff" stroke-width=".8"/>
<path d="M192 118 C208 113 216 111 226 108" fill="none" stroke="#a7f1ff" stroke-width="2.3" stroke-dasharray="4 5" class="atlas-motion"/>
<circle cx="224" cy="130" r="3.5" fill="#ffe39a" stroke="#fff8d4" stroke-width=".8"/><circle cx="216" cy="143" r="3" fill="#ffe39a" stroke="#fff8d4" stroke-width=".8"/>
<path d="M220 133 C202 133 193 133 182 133" fill="none" stroke="#ffe39a" stroke-width="1.9" stroke-dasharray="3 5"/>
<path d="M280 98 C298 87 310 83 324 84" fill="none" stroke="#ff9e91" stroke-width="5" stroke-linecap="round"/>
<path d="M283 105 L306 105" fill="none" stroke="#a7f1ff" stroke-width="1.7" stroke-dasharray="3 5" class="atlas-motion"/>
'''
l13 = ''.join([
 '<text x="111" y="260" text-anchor="middle" fill="#b6eaff" font-family="Arial, Helvetica, sans-serif" font-size="18" font-weight="700">Alvéole</text>',
 '<text x="240" y="260" text-anchor="middle" fill="#a7f1ff" font-family="Arial, Helvetica, sans-serif" font-size="18" font-weight="700">O₂ vers sang</text>',
 '<text x="370" y="260" text-anchor="middle" fill="#ffe39a" font-family="Arial, Helvetica, sans-serif" font-size="18" font-weight="700">CO₂ sort</text>',
])

# SAN-014 — hemoglobin as reversible oxygen cargo inside a biconcave red cell.
a14 = iso_block(235, 190, 100) + iso_block(361, 190, 75)
a14 += '''<!-- pulmonary alveolar cue, then a blood vessel carrying the RBC toward tissue -->
<circle cx="93" cy="120" r="27" fill="url(#alveolus)" stroke="#e4fbff" stroke-width="1.5"/>
<circle cx="108" cy="100" r="13" fill="url(#alveolus)" stroke="#e4fbff" stroke-width="1.1"/>
<path d="M110 123 C142 130 164 132 188 132 L355 132" fill="none" stroke="url(#vessel)" stroke-width="23" stroke-linecap="round"/>
<path d="M110 118 C145 125 166 127 188 127 L355 127" fill="none" stroke="#ffd8cb" stroke-width="1.2" stroke-linecap="round"/>
<ellipse cx="251" cy="132" rx="59" ry="37" fill="url(#rbc)" stroke="#ffc3b8" stroke-width="1.6"/>
<ellipse cx="251" cy="132" rx="27" ry="14" fill="#ffb3a9" opacity=".82" stroke="#ffd2c8" stroke-width="1"/>
<!-- magnified four-subunit hemoglobin with iron-bearing heme centers -->
<circle cx="237" cy="122" r="13" fill="#d58bc1" stroke="#fff0f7" stroke-width="1.2"/>
<circle cx="260" cy="122" r="13" fill="#ae74bc" stroke="#fff0f7" stroke-width="1.2"/>
<circle cx="237" cy="143" r="13" fill="#ba7bbd" stroke="#fff0f7" stroke-width="1.2"/>
<circle cx="260" cy="143" r="13" fill="#d58bc1" stroke="#fff0f7" stroke-width="1.2"/>
<circle cx="237" cy="122" r="4" fill="#ffe39a" stroke="#fff7cf" stroke-width=".8"/><circle cx="260" cy="122" r="4" fill="#ffe39a" stroke="#fff7cf" stroke-width=".8"/>
<circle cx="237" cy="143" r="4" fill="#ffe39a" stroke="#fff7cf" stroke-width=".8"/><circle cx="260" cy="143" r="4" fill="#ffe39a" stroke="#fff7cf" stroke-width=".8"/>
<!-- oxygen molecules bind in the lungs and are released in the tissue bed -->
<circle cx="222" cy="108" r="4" fill="#67ddff" stroke="#f1fdff" stroke-width=".8"/><circle cx="275" cy="109" r="4" fill="#67ddff" stroke="#f1fdff" stroke-width=".8"/>
<circle cx="221" cy="157" r="4" fill="#67ddff" stroke="#f1fdff" stroke-width=".8"/><circle cx="275" cy="157" r="4" fill="#67ddff" stroke="#f1fdff" stroke-width=".8"/>
<path d="M130 104 L176 104" fill="none" stroke="#a7f1ff" stroke-width="2" stroke-dasharray="4 6" class="atlas-motion"/>
<circle cx="372" cy="117" r="15" fill="url(#cell)" stroke="#ffe8ef" stroke-width="1.2"/><circle cx="397" cy="142" r="13" fill="url(#cell)" stroke="#ffe8ef" stroke-width="1.2"/><circle cx="369" cy="154" r="12" fill="url(#cell)" stroke="#ffe8ef" stroke-width="1.2"/>
<path d="M338 112 C351 111 358 113 365 117 M337 147 C349 150 355 153 360 154" fill="none" stroke="#a7f1ff" stroke-width="2" stroke-dasharray="3 5" class="atlas-motion"/>
<circle cx="351" cy="112" r="3.5" fill="#67ddff" stroke="#f1fdff" stroke-width=".8"/><circle cx="352" cy="151" r="3.5" fill="#67ddff" stroke="#f1fdff" stroke-width=".8"/>
'''
l14 = ''.join([
 '<text x="94" y="260" text-anchor="middle" fill="#b6eaff" font-family="Arial, Helvetica, sans-serif" font-size="18" font-weight="700">Poumons</text>',
 '<text x="242" y="260" text-anchor="middle" fill="#e6c9ff" font-family="Arial, Helvetica, sans-serif" font-size="18" font-weight="700">Hémoglobine</text>',
 '<text x="385" y="260" text-anchor="middle" fill="#ffb7a8" font-family="Arial, Helvetica, sans-serif" font-size="18" font-weight="700">Tissus</text>',
])

# SAN-015 — digestive tract and a magnified villus with distinct blood and lymph routes.
a15 = iso_block(150, 191, 90) + iso_block(356, 191, 90)
a15 += '''<!-- soft torso establishes organ location without making a generic whole-body icon -->
<path d="M133 76 C120 81 115 94 116 111 L122 177 L135 190 L208 190 L218 133 L211 91 C207 80 196 75 184 75 Z" fill="url(#blue)" fill-opacity=".52" stroke="#dcf8ff" stroke-width="1.2"/>
<circle cx="163" cy="69" r="13" fill="url(#skin)" stroke="#fff0dc" stroke-width="1.1"/>
<path d="M163 82 L163 107 L169 117" fill="none" stroke="#ffe5cc" stroke-width="4" stroke-linecap="round"/>
<path d="M168 116 C153 117 148 132 160 141 C170 148 183 142 183 131 C183 124 178 121 173 121" fill="none" stroke="#ff9b8d" stroke-width="8" stroke-linecap="round"/>
<path d="M177 140 C187 145 184 151 174 155 C165 158 159 153 153 159 C148 164 154 170 162 168 C169 166 176 161 184 164 C192 167 191 174 183 178 C173 182 161 178 153 182" fill="none" stroke="#ffbd73" stroke-width="4.3" stroke-linecap="round" stroke-linejoin="round"/>
<!-- zoom connector points from the small-intestinal loops to the villus cutaway -->
<path d="M187 157 C221 131 242 114 272 113" fill="none" stroke="#b6eaff" stroke-width="1.8" stroke-dasharray="4 5"/>
<circle cx="335" cy="130" r="57" fill="#12283b" stroke="#b6eaff" stroke-width="2"/>
<!-- a single intestinal villus is an epithelial projection into the lumen -->
<path d="M313 170 C305 151 307 121 314 98 C319 79 330 68 338 68 C349 68 359 82 364 101 C370 124 369 151 359 170 C347 180 326 180 313 170 Z" fill="url(#gold)" stroke="#fff3cb" stroke-width="1.4"/>
<path d="M321 163 C316 143 319 119 324 101 C328 87 334 81 338 81 C345 83 350 98 353 114 C357 136 355 153 350 166" fill="none" stroke="#a7f1ff" stroke-width="4" stroke-linecap="round"/>
<path d="M314 159 C325 151 348 150 360 159 M315 165 C329 157 348 157 358 164" fill="none" stroke="#e45b70" stroke-width="2.8" stroke-linecap="round"/>
<!-- water-soluble sugars/amino acids enter capillaries; long-chain lipid cargo enters lacteal -->
<circle cx="289" cy="108" r="3.5" fill="#ffe39a" stroke="#fff5cf" stroke-width=".8"/><circle cx="296" cy="123" r="3.5" fill="#ffe39a" stroke="#fff5cf" stroke-width=".8"/>
<path d="M294 111 L320 125" fill="none" stroke="#ffe39a" stroke-width="1.8" stroke-dasharray="3 5" class="atlas-motion"/>
<path d="M338 135 L338 164" fill="none" stroke="#8ff0ff" stroke-width="3" stroke-linecap="round"/>
<circle cx="343" cy="101" r="3.4" fill="#ffbd73" stroke="#fff3d7" stroke-width=".8"/><circle cx="347" cy="112" r="3.4" fill="#ffbd73" stroke="#fff3d7" stroke-width=".8"/>
<path d="M344 112 L341 142" fill="none" stroke="#ffbd73" stroke-width="1.8" stroke-dasharray="3 5"/>
<path d="M327 173 C338 184 348 184 361 174" fill="none" stroke="#8ff0ff" stroke-width="3" stroke-linecap="round"/>
'''
l15 = ''.join([
 '<text x="110" y="260" text-anchor="middle" fill="#ffbd73" font-family="Arial, Helvetica, sans-serif" font-size="18" font-weight="700">Tube digestif</text>',
 '<text x="250" y="260" text-anchor="middle" fill="#ff9b8d" font-family="Arial, Helvetica, sans-serif" font-size="18" font-weight="700">Capillaires</text>',
 '<text x="380" y="260" text-anchor="middle" fill="#8ff0ff" font-family="Arial, Helvetica, sans-serif" font-size="18" font-weight="700">Lactéale</text>',
])

# SAN-016 — portal nutrient delivery, hepatic processing/storage and bile output.
a16 = iso_block(211, 192, 110) + iso_block(365, 192, 75)
a16 += '''<!-- digestive loop feeds nutrient-rich portal blood into a clearly shaped liver -->
<path d="M81 177 C93 160 112 163 119 176 C125 188 113 197 99 194 C91 192 87 186 81 177 Z" fill="url(#coral)" stroke="#fff0df" stroke-width="1.2"/>
<path d="M112 177 C132 173 146 160 164 146" fill="none" stroke="#67ddff" stroke-width="11" stroke-linecap="round"/>
<path d="M113 173 C133 169 147 156 165 142" fill="none" stroke="#e7fbff" stroke-width="1.4" stroke-linecap="round"/>
<circle cx="131" cy="166" r="3.2" fill="#ffe39a" stroke="#fff8d4" stroke-width=".8"/><circle cx="146" cy="157" r="3.2" fill="#ffe39a" stroke="#fff8d4" stroke-width=".8"/>
<!-- liver with broad right lobe, smaller left lobe and a visible cutaway plane -->
<path d="M157 112 C172 91 201 91 220 101 C239 95 261 105 267 122 C273 138 260 151 246 155 C229 160 211 153 196 159 C177 166 158 156 151 143 C146 132 149 122 157 112 Z" fill="url(#heart)" stroke="#ffe6d8" stroke-width="1.6"/>
<path d="M163 119 C181 105 204 104 222 112 C237 105 252 112 259 124 C250 132 233 136 216 132 C196 127 178 137 158 136" fill="none" stroke="#ffc9b1" stroke-width="1.4"/>
<path d="M168 144 C190 135 211 140 226 144 C240 148 252 141 262 134" fill="none" stroke="#ffe39a" stroke-width="2" stroke-dasharray="3 4"/>
<!-- portal blood traverses sinusoid, then exits through hepatic vein toward systemic blood -->
<path d="M165 142 C184 129 204 130 224 135 C245 140 261 128 280 113" fill="none" stroke="#67ddff" stroke-width="4" stroke-linecap="round"/>
<path d="M220 137 C242 142 261 132 279 117" fill="none" stroke="#ffb7a8" stroke-width="4" stroke-linecap="round"/>
<path d="M179 135 L202 134" fill="none" stroke="#f0fcff" stroke-width="1.8" stroke-dasharray="3 5" class="atlas-motion"/>
<!-- magnified hepatocyte contains glycogen granules; glucose is stored, not a generic detox filter -->
<circle cx="352" cy="131" r="48" fill="url(#cell)" stroke="#ffe8ef" stroke-width="1.5"/>
<circle cx="352" cy="131" r="11" fill="#74446e" stroke="#ffeaf0" stroke-width="1"/>
<circle cx="334" cy="114" r="3.5" fill="#ffe39a"/><circle cx="341" cy="147" r="3.5" fill="#ffe39a"/><circle cx="368" cy="111" r="3.5" fill="#ffe39a"/><circle cx="372" cy="149" r="3.5" fill="#ffe39a"/><circle cx="361" cy="160" r="3.5" fill="#ffe39a"/>
<path d="M329 102 C335 92 346 88 355 88" fill="none" stroke="#ffe39a" stroke-width="1.9" stroke-dasharray="3 5" class="atlas-motion"/>
<!-- bile leaves the liver through a duct to a small gallbladder and the duodenum -->
<path d="M241 150 C243 163 247 169 252 177" fill="none" stroke="#ffe39a" stroke-width="3.2" stroke-linecap="round"/>
<path d="M252 176 C243 185 248 198 256 201 C265 197 268 185 259 176 Z" fill="url(#gold)" stroke="#fff1c9" stroke-width="1.2"/>
<path d="M260 186 C273 190 280 188 290 181" fill="none" stroke="#ffe39a" stroke-width="2.4" stroke-linecap="round"/>
<path d="M278 180 L290 181 L285 190" fill="none" stroke="#fff1c9" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
'''
l16 = ''.join([
 '<text x="102" y="260" text-anchor="middle" fill="#67ddff" font-family="Arial, Helvetica, sans-serif" font-size="18" font-weight="700">Veine porte</text>',
 '<text x="239" y="260" text-anchor="middle" fill="#ffb7a8" font-family="Arial, Helvetica, sans-serif" font-size="18" font-weight="700">Foie</text>',
 '<text x="374" y="260" text-anchor="middle" fill="#ffe39a" font-family="Arial, Helvetica, sans-serif" font-size="18" font-weight="700">Glycogène</text>',
])

RECORDS = {
 12: ("san-012-cycle-cardiaque", "SAN-012 — Cycle cardiaque", "Le cycle cardiaque coordonne remplissage, systole atriale et ventriculaire, puis relâchement des cavités et fermeture/ouverture séquentielle des valves.", ["cycle cardiaque", "systole diastole valves", "remplissage et contraction du coeur"], "Un repère parcourt lentement la séquence remplissage, contraction et relâchement autour des cavités cardiaques."),
 13: ("san-013-echanges-gazeux-poumons", "SAN-013 — Échanges gazeux", "À la membrane respiratoire, l’oxygène diffuse de l’air alvéolaire vers le sang et le dioxyde de carbone diffuse du sang vers l’alvéole.", ["echanges gazeux poumons", "alveole oxygene dioxyde de carbone", "membrane respiratoire diffusion"], "Des repères moléculaires illustrent lentement les directions opposées de diffusion des gaz à travers la membrane alvéolo-capillaire."),
 14: ("san-014-transport-oxygene", "SAN-014 — Transport de l’oxygène", "Les globules rouges transportent principalement l’oxygène lié de façon réversible aux groupes hème de l’hémoglobine, des poumons vers les tissus.", ["transport oxygene sang", "hemoglobine globule rouge", "liaison reversible oxygene tissus"], "Une hématie portant des sites hème chargés progresse du repère pulmonaire vers les tissus et y libère une partie de son oxygène."),
 15: ("san-015-digestion-et-absorption", "SAN-015 — Digestion et absorption", "La digestion transforme les aliments en molécules absorbables; dans l’intestin grêle, les sucres et acides aminés rejoignent surtout les capillaires, tandis que les lipides à longue chaîne entrent dans les lactéales.", ["digestion et absorption", "intestin grele villosite capillaires lacteale", "nutriments sang lymphe"], "Un repère parcourt le tube digestif et l’agrandissement villositaire montre les nutriments vers les capillaires et les lipides vers la lactéale."),
 16: ("san-016-foie-et-metabolisme", "SAN-016 — Foie et métabolisme", "Le foie reçoit les nutriments du tube digestif par la veine porte, transforme ou stocke certaines substances et produit la bile vers le duodénum.", ["foie et metabolisme", "veine porte hepatique glycogene bile", "foie stockage glucose nutriments"], "Des particules nutritives arrivent par le sang portal; une fraction de glucose est stockée en glycogène et la bile suit un conduit séparé."),
}
SCENES = {12:(a12,l12),13:(a13,l13),14:(a14,l14),15:(a15,l15),16:(a16,l16)}


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    manifest_path = DOMAIN / "manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    for number, (slug, title, description, triggers, animation) in RECORDS.items():
        svg_rel, meta_rel = f"holograms/{slug}.svg", f"holograms/{slug}.json"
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
    print(f"Generated SAN-012–016: {len(RECORDS)} original SVG assets")


if __name__ == "__main__":
    main()
