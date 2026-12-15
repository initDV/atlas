#!/usr/bin/env python3
"""Generate the researched SAN-017–021 educational SVG batch."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOMAIN = ROOT / "domains/006-sante"
REPORT = "../../docs/reports/DOMAIN-6-RESEARCH-BATCH-05.md"
DEFS = '''<defs>
<linearGradient id="teal" x1="0" y1="0" x2="1" y2="1" data-volume-tone-count="3"><stop stop-color="#e1ffff"/><stop offset=".48" stop-color="#55c9cf"/><stop offset="1" stop-color="#14566f"/></linearGradient>
<linearGradient id="blue" x1="0" y1="0" x2="0" y2="1" data-volume-tone-count="3"><stop stop-color="#72d9e1"/><stop offset=".48" stop-color="#286f8c"/><stop offset="1" stop-color="#10273d"/></linearGradient>
<linearGradient id="purple" x1="0" y1="0" x2="0" y2="1" data-volume-tone-count="3"><stop stop-color="#b6d2ff"/><stop offset=".48" stop-color="#4a6695"/><stop offset="1" stop-color="#202945"/></linearGradient>
<linearGradient id="coral" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#fff0d2"/><stop offset=".5" stop-color="#ff927e"/><stop offset="1" stop-color="#783b5e"/></linearGradient>
<linearGradient id="gold" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#fff4c2"/><stop offset="1" stop-color="#e69b45"/></linearGradient>
<linearGradient id="skin" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#ffe3c3"/><stop offset=".5" stop-color="#e7a18a"/><stop offset="1" stop-color="#86506c"/></linearGradient>
<linearGradient id="vessel" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#ffb8a9"/><stop offset=".48" stop-color="#ca5168"/><stop offset="1" stop-color="#7c294b"/></linearGradient>
<radialGradient id="cell"><stop stop-color="#ffe2e9"/><stop offset="1" stop-color="#ca7297"/></radialGradient>
<radialGradient id="kidney"><stop stop-color="#ffb7a4"/><stop offset="1" stop-color="#9f3e63"/></radialGradient>
<radialGradient id="nucleus"><stop stop-color="#dcafe0"/><stop offset="1" stop-color="#694f88"/></radialGradient>
</defs>'''
STYLE = '<style>@keyframes flow{to{stroke-dashoffset:-24}}.atlas-motion{animation:flow 6s linear infinite}.atlas-motion-off .atlas-motion{animation:none !important}</style>'
FONT = 'font-family="Arial, Helvetica, sans-serif"'

def iso(cx: float, y: float, w: float, h: float = 9) -> str:
    d = w * .57735026919
    a, b, c, z = (cx-w/2, y), (cx, y-d/2), (cx+w/2, y), (cx, y+d/2)
    ad, zd, cd = (a[0], a[1]+h), (z[0], z[1]+h), (c[0], c[1]+h)
    pts = lambda arr: " ".join(f"{x:.1f},{yy:.1f}" for x, yy in arr)
    common = 'stroke="#e1ffff" stroke-width="1.1" stroke-linejoin="round"'
    return (f'<polygon points="{pts((a,b,c,z))}" fill="url(#teal)" {common} data-iso-face="true" data-volume-tone-count="3" data-iso-orientation="top"/>'
            f'<polygon points="{pts((a,z,zd,ad))}" fill="url(#blue)" {common} data-iso-face="true" data-volume-tone-count="3" data-iso-orientation="front"/>'
            f'<polygon points="{pts((z,c,cd,zd))}" fill="url(#purple)" {common} data-iso-face="true" data-volume-tone-count="3" data-iso-orientation="side"/>')

def text(x: int, y: int, value: str, color: str, size: int = 17) -> str:
    return f'<text x="{x}" y="{y}" text-anchor="middle" fill="{color}" {FONT} font-size="{size}" font-weight="700">{value}</text>'

def frame(title: str, heading: str, description: str, art: str, labels: str) -> str:
    return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 300" preserveAspectRatio="xMidYMid meet" data-safe-margin="8%" data-depth-pass="1" data-depth-gradient-count="8" data-isometric-scene="true">
<title>{title}</title><desc>{description}</desc>{STYLE}{DEFS}
<g class="depth-scene" data-safe-bounds="40 24 400 252">
<text x="240" y="52" text-anchor="middle" fill="#effcff" {FONT} font-size="18" font-weight="700">{heading}</text>
<ellipse class="depth-ground-shadow" cx="240" cy="236" rx="190" ry="2.4" fill="#01070c" opacity=".9"/>
{art}</g>{labels}</svg>'''

# SAN-017: actual kidney silhouette in cutaway with cortex/medulla and a separate nephron zoom.
a17 = iso(176, 197, 95) + iso(356, 197, 86)
a17 += '''<path d="M138 88 C107 91 93 116 100 148 C106 174 128 183 146 170 C161 158 151 144 166 132 C180 121 194 129 198 111 C203 91 172 82 155 87 Z" fill="url(#kidney)" stroke="#ffe4dc" stroke-width="1.6"/>
<path d="M145 96 C120 102 111 121 116 144 C120 161 133 169 145 158 C155 149 147 138 162 126 C174 116 184 111 181 101 C172 95 157 93 145 96 Z" fill="#ffb18f" stroke="#ffe7d8" stroke-width="1.1"/>
<path d="M145 107 L159 118 L143 133 L158 145 L143 159 M165 103 L175 115 L162 126 L174 138 L159 153" fill="none" stroke="#ba6683" stroke-width="6" stroke-linejoin="round"/>
<path d="M169 128 C184 127 190 133 196 143 L201 155" fill="none" stroke="#ffe39a" stroke-width="5" stroke-linecap="round"/>
<path d="M108 130 C119 129 126 131 136 137" fill="none" stroke="#67ddff" stroke-width="6" stroke-linecap="round"/>
<path d="M108 139 C119 139 127 141 137 145" fill="none" stroke="#ff9b91" stroke-width="4" stroke-linecap="round"/>
<!-- zoomed nephron: glomerulus, tubule loop and collecting duct are distinct from its capillary -->
<circle cx="316" cy="105" r="20" fill="url(#coral)" stroke="#fff0df" stroke-width="1.4"/>
<path d="M303 105 C304 91 320 89 326 101 C333 115 311 119 307 104 C304 95 318 93 322 104" fill="none" stroke="#b94563" stroke-width="3" stroke-linecap="round"/>
<path d="M334 105 C348 104 352 111 344 119 C332 130 332 142 344 151 C356 160 369 150 364 139 C360 131 350 130 350 140 C350 153 368 163 375 150 L375 99" fill="none" stroke="#ffe39a" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M297 102 C286 97 282 105 289 114 C295 122 294 136 303 144 C313 153 325 151 333 143" fill="none" stroke="#ff8290" stroke-width="3" stroke-linecap="round"/>
<circle cx="319" cy="112" r="3" fill="#67ddff"/><circle cx="312" cy="117" r="3" fill="#67ddff"/>
<path d="M319 112 C325 122 332 127 341 131" fill="none" stroke="#67ddff" stroke-width="1.7" stroke-dasharray="3 5" class="atlas-motion"/>
<ellipse cx="286" cy="101" rx="4.5" ry="3" fill="#c53d59" stroke="#ffd5cb" stroke-width=".6"/>
<path d="M288 101 C299 96 305 95 311 98" fill="none" stroke="#ff9b91" stroke-width="2" stroke-dasharray="3 4"/>
<path d="M375 150 C383 160 386 170 386 180" fill="none" stroke="#ffe39a" stroke-width="4" stroke-linecap="round"/>
'''
l17 = text(116,259,'Cortex','#ffd3c5',18)+text(225,259,'Médulla','#c4d9ff',18)+text(372,259,'Néphron','#ffe39a',18)

# SAN-018: inputs and losses around a visibly regulated kidney/body-fluid loop.
a18 = iso(240,184,120) + iso(370,184,73)
a18 += '''<path d="M219 82 C204 85 197 99 198 119 L204 173 L218 182 L262 182 L277 122 C278 101 263 84 245 81 Z" fill="url(#blue)" fill-opacity=".55" stroke="#dffaff" stroke-width="1.4"/>
<circle cx="238" cy="78" r="16" fill="url(#skin)" stroke="#fff0dc" stroke-width="1.2"/>
<path d="M226 86 C220 103 220 116 223 130 M251 86 C258 103 256 117 253 130" fill="none" stroke="#ffb6a5" stroke-width="5" stroke-linecap="round"/>
<ellipse cx="237" cy="134" rx="22" ry="11" fill="url(#vessel)" stroke="#ffd8cb" stroke-width="1"/>
<path d="M219 136 C211 143 212 157 220 164 C229 171 239 166 240 158 C240 152 235 150 231 154" fill="none" stroke="#ff9b91" stroke-width="6" stroke-linecap="round"/>
<path d="M247 151 C257 151 264 157 266 165" fill="none" stroke="#ffe39a" stroke-width="3" stroke-dasharray="3 4"/>
<!-- fluid compartment, hypothalamic cue and renal output are linked by a feedback arc -->
<path d="M163 113 C178 99 194 101 207 110" fill="none" stroke="#67ddff" stroke-width="3" stroke-dasharray="4 6" class="atlas-motion"/>
<path d="M268 116 C295 101 310 104 325 121" fill="none" stroke="#ffe39a" stroke-width="2" stroke-dasharray="4 5"/>
<path d="M323 124 C311 141 292 150 268 150" fill="none" stroke="#a7f1ff" stroke-width="2" stroke-dasharray="4 5"/>
<path d="M115 94 C105 109 107 124 118 131 C130 124 131 108 115 94 Z" fill="#67ddff" stroke="#eaffff" stroke-width="1.2"/>
<path d="M115 137 L115 165" stroke="#67ddff" stroke-width="2" stroke-dasharray="3 5" class="atlas-motion"/>
<path d="M374 101 C365 112 365 123 374 129 C384 123 383 112 374 101 Z" fill="#a7f1ff" stroke="#eaffff" stroke-width="1.1"/>
<path d="M373 133 L373 174" stroke="#a7f1ff" stroke-width="2" stroke-dasharray="3 5"/>
<path d="M293 82 C306 72 316 72 327 79" fill="none" stroke="#ffbd73" stroke-width="2" stroke-dasharray="3 5"/>
'''
l18 = text(113,259,'Apports','#67ddff',18)+text(238,259,'Régulation','#ffe39a',18)+text(373,259,'Pertes','#a7f1ff',18)

# SAN-019: skin section differentiates warm vasodilation/sweat from cool vasoconstriction.
a19 = iso(233,174,122)+iso(365,198,75)
a19 += '''<!-- epidermis, vascular dermis and subcutaneous layer form a thick visible cutaway -->
<path d="M64 104 L410 104 L410 120 L64 120 Z" fill="url(#gold)" stroke="#fff2ce" stroke-width="1.2"/>
<path d="M64 120 L410 120 L410 169 L64 169 Z" fill="url(#skin)" stroke="#ffd9cb" stroke-width="1.1"/>
<path d="M64 169 L410 169 L410 193 L64 193 Z" fill="#ba83a0" stroke="#e9c4d6" stroke-width="1.1"/>
<!-- coiled sweat gland duct rises to the surface; evaporation leaves as tiny droplets -->
<path d="M112 156 C98 151 103 139 117 140 C131 141 131 155 119 158 C107 161 109 170 121 170 C135 170 138 161 136 150 L136 108" fill="none" stroke="#67ddff" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
<circle cx="136" cy="101" r="4" fill="#a7f1ff" stroke="#efffff" stroke-width=".8"/><circle cx="128" cy="95" r="3" fill="#a7f1ff" stroke="#efffff" stroke-width=".7"/><circle cx="145" cy="92" r="2.5" fill="#a7f1ff"/>
<!-- dilated warm-side and constricted cool-side vessels are visibly different -->
<path d="M181 155 C204 142 222 150 242 155 C262 160 276 151 293 143" fill="none" stroke="#e34e69" stroke-width="9" stroke-linecap="round"/>
<path d="M302 155 C322 148 338 152 354 155" fill="none" stroke="#67ddff" stroke-width="4" stroke-linecap="round"/>
<path d="M205 147 L222 145 M222 163 L238 165 M317 149 L329 149" stroke="#ffd7cc" stroke-width="1.2"/>
<!-- heat moves toward surface on the warm side; insulation reduces outward heat transfer on cold side -->
<path d="M194 145 C186 130 184 118 184 103 M250 146 C258 128 260 116 260 103" fill="none" stroke="#ffbd73" stroke-width="2.3" stroke-dasharray="4 6" class="atlas-motion"/>
<path d="M337 132 C344 121 346 111 345 103" fill="none" stroke="#b6d2ff" stroke-width="1.8" stroke-dasharray="3 5"/>
<path d="M74 89 L90 89 M386 89 L402 89" stroke="#b6d2ff" stroke-width="2"/>
<path d="M95 80 L95 97 M374 80 L374 97" stroke="#ffbd73" stroke-width="2"/>
'''
l19 = text(104,259,'Chaud','#67ddff',18)+text(240,259,'Vaisseaux','#ffb7a8',18)+text(376,259,'Froid','#b6d2ff',18)

# SAN-020: epithelial barrier, innate phagocyte and adaptive lymphocytes are distinct interacting actors.
a20 = iso(155,198,100)+iso(350,198,94)
a20 += '''<!-- layered epithelial barrier with a gap-free surface and a sentinel phagocyte below -->
<path d="M65 104 L229 104 L229 117 L65 117 Z" fill="url(#gold)" stroke="#fff0c4" stroke-width="1.1"/>
<path d="M65 118 L229 118 L229 127 L65 127 Z" fill="url(#coral)" stroke="#ffe4d9" stroke-width=".9"/>
<path d="M79 100 C76 89 80 79 89 75 C99 83 100 94 96 103 Z" fill="#90d4af" stroke="#ddffeb" stroke-width="1.1"/>
<circle cx="111" cy="92" r="5" fill="#ff7c91" stroke="#ffe4ec" stroke-width=".8"/><circle cx="124" cy="84" r="4" fill="#ff7c91" stroke="#ffe4ec" stroke-width=".8"/><circle cx="136" cy="96" r="3.5" fill="#ff7c91"/>
<!-- innate phagocyte engulfs a particle just beneath the barrier -->
<path d="M131 154 C118 139 126 129 141 132 C148 119 163 126 163 139 C178 135 183 148 173 158 C176 172 161 178 151 169 C140 179 127 169 131 154 Z" fill="url(#cell)" stroke="#ffe8ef" stroke-width="1.3"/>
<circle cx="151" cy="151" r="9" fill="url(#nucleus)" stroke="#f3e3ff" stroke-width=".8"/>
<circle cx="169" cy="143" r="3.2" fill="#ff7c91"/><path d="M171 143 C180 137 184 131 186 123" fill="none" stroke="#ff9b91" stroke-width="1.8" stroke-dasharray="3 4"/>
<!-- adaptive B/T lymphocytes and antibody Y-shapes indicate specificity and memory -->
<circle cx="300" cy="130" r="22" fill="url(#nucleus)" stroke="#e9ddff" stroke-width="1.3"/>
<circle cx="300" cy="130" r="10" fill="#4e477f" stroke="#e1d4ff" stroke-width=".8"/>
<path d="M317 124 L327 116 M327 116 L333 108 M327 116 L335 120" fill="none" stroke="#ffe39a" stroke-width="2.2" stroke-linecap="round"/>
<path d="M343 111 L351 101 M351 101 L359 94 M351 101 L359 106 M365 128 L373 118 M373 118 L381 111 M373 118 L382 123" fill="none" stroke="#ffe39a" stroke-width="2.4" stroke-linecap="round"/>
<circle cx="396" cy="144" r="17" fill="#8ab6e4" stroke="#e4f3ff" stroke-width="1.2"/><circle cx="396" cy="144" r="7" fill="#4c6694"/>
<path d="M218 145 C244 133 258 130 276 130" fill="none" stroke="#a7f1ff" stroke-width="2" stroke-dasharray="4 5" class="atlas-motion"/>
<path d="M322 147 C337 154 351 157 370 153" fill="none" stroke="#b6d2ff" stroke-width="2" stroke-dasharray="3 5"/>
'''
l20 = text(90,259,'Barrière','#ffe39a',18)+text(185,259,'Innée','#ffb7a8',18)+text(282,259,'Adaptative','#d6c5ff',18)+text(398,259,'Mémoire','#b6d2ff',18)

# SAN-021: dimensional food plate and three structurally different macronutrient models.
a21 = iso(110,196,85)+iso(243,196,88)+iso(374,196,88)
a21 += '''<!-- an oblique plate with recognizable food forms; portions are deliberately non-prescriptive -->
<ellipse cx="105" cy="128" rx="54" ry="25" fill="#c9e9ef" stroke="#f1ffff" stroke-width="1.6"/>
<ellipse cx="105" cy="125" rx="43" ry="18" fill="#f7f2df" stroke="#ffffff" stroke-width="1.1"/>
<path d="M76 126 C82 110 97 109 101 123 C104 137 86 141 76 126 Z" fill="#f0c264" stroke="#fff0ba" stroke-width="1"/>
<path d="M104 119 C117 108 132 115 130 127 C128 138 110 139 104 119 Z" fill="#69b987" stroke="#e3ffed" stroke-width="1"/>
<ellipse cx="101" cy="125" rx="8" ry="5" fill="#ce6b69" stroke="#ffe7d8" stroke-width=".8"/>
<path d="M87 115 C91 108 97 109 100 115 M112 132 C118 128 124 129 128 134" fill="none" stroke="#fff6d8" stroke-width="1.3"/>
<!-- carbohydrate: a branching ring-and-bead polysaccharide -->
<path d="M176 112 L191 103 L207 112 L222 103 L238 112 L253 103" fill="none" stroke="#ffe39a" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M207 112 L207 128 L222 137 M238 112 L238 127 L251 135" fill="none" stroke="#ffe39a" stroke-width="2.5" stroke-linecap="round"/>
<g fill="#e9a94b" stroke="#fff0c4" stroke-width="1"><circle cx="176" cy="112" r="7"/><circle cx="191" cy="103" r="7"/><circle cx="207" cy="112" r="7"/><circle cx="222" cy="103" r="7"/><circle cx="238" cy="112" r="7"/><circle cx="253" cy="103" r="7"/><circle cx="207" cy="128" r="6"/><circle cx="222" cy="137" r="6"/><circle cx="238" cy="127" r="6"/><circle cx="251" cy="135" r="6"/></g>
<!-- lipid: glycerol backbone and three long fatty-acid chains -->
<path d="M328 105 L341 115 L328 125" fill="none" stroke="#a7f1ff" stroke-width="4" stroke-linecap="round"/>
<path d="M341 115 C355 106 362 108 374 101 C384 95 391 98 400 91 M341 115 C356 115 362 124 376 120 C388 117 394 125 403 122 M328 125 C338 137 346 140 355 151 C363 160 372 158 381 164" fill="none" stroke="#67c9dc" stroke-width="3.2" stroke-linecap="round"/>
<circle cx="328" cy="105" r="4" fill="#ffe39a"/><circle cx="341" cy="115" r="4" fill="#ffe39a"/><circle cx="328" cy="125" r="4" fill="#ffe39a"/>
<!-- protein: a folded chain of varied amino-acid beads -->
<path d="M354 74 C367 65 381 68 378 78 C375 88 360 82 360 93 C360 104 378 104 386 96 C394 88 404 94 399 104 C394 115 379 111 375 122" fill="none" stroke="#ec9ac2" stroke-width="4" stroke-linecap="round"/>
<g fill="#bd78aa" stroke="#ffeafa" stroke-width=".9"><circle cx="354" cy="74" r="5"/><circle cx="378" cy="78" r="5"/><circle cx="360" cy="93" r="5"/><circle cx="386" cy="96" r="5"/><circle cx="399" cy="104" r="5"/><circle cx="375" cy="122" r="5"/></g>
'''
l21 = text(95,259,'Aliments','#effcff',18)+text(200,259,'Glucides','#ffe39a',18)+text(306,259,'Lipides','#a7f1ff',18)+text(393,259,'Protéines','#f3c8e3',18)+'<path d="M86 149 C125 163 151 164 177 151" fill="none" stroke="#a7f1ff" stroke-width="1.8" stroke-dasharray="3 5" class="atlas-motion"/>'

RECORDS = {
17: ("san-017-reins-et-filtration", "SAN-017 — Reins et filtration", "Les reins filtrent une partie du plasma au glomérule; réabsorption et sécrétion tubulaires modifient le filtrat avant qu'il ne devienne urine.", ["reins filtration", "nephron glomerule urine", "filtration renale tubule"], "Un filtrat schématique suit le néphron tandis que les cellules sanguines restent dans le capillaire."),
18: ("san-018-equilibre-hydrique", "SAN-018 — Équilibre hydrique", "Les apports et les pertes d'eau varient; les reins et des signaux de régulation, dont l'ADH, ajustent la conservation et l'excrétion d'eau.", ["equilibre hydrique", "eau reins ADH pertes", "regulation eau corporelle"], "Des flux d'eau illustrent les apports, la régulation rénale et diverses pertes sans fixer de besoin quotidien."),
19: ("san-019-thermoregulation", "SAN-019 — Thermorégulation", "La thermorégulation coordonne notamment les réponses cutanées au chaud et au froid, dont sudation, vasodilatation, vasoconstriction et frisson.", ["thermoregulation", "peau sueur chaud froid", "temperature vasodilatation vasoconstriction"], "Une coupe cutanée oppose une réponse chaude avec sueur et vaisseaux dilatés à une réponse froide avec vaisseaux resserrés."),
20: ("san-020-immunite-innee-adaptative", "SAN-020 — Immunité innée et adaptative", "L'immunité innée comprend des défenses rapides et des barrières; l'immunité adaptative mobilise des lymphocytes spécifiques et peut former une mémoire.", ["immunite innee adaptative", "barriere phagocyte lymphocyte", "anticorps cellules memoire"], "Une barrière et un phagocyte illustrent l'innée; lymphocytes, anticorps et cellule mémoire évoquent la réponse adaptative."),
21: ("san-021-macronutriments", "SAN-021 — Macronutriments", "Les glucides, lipides et protéines sont des catégories de macronutriments aux structures et rôles distincts; leur représentation n'est pas une recommandation alimentaire.", ["macronutriments", "glucides lipides proteines", "structure molecules nutrition"], "Une assiette stylisée est associée à des modèles distincts de chaîne glucidique, triglycéride et protéine."),
}
SCENES = {17:(a17,l17),18:(a18,l18),19:(a19,l19),20:(a20,l20),21:(a21,l21)}
HEADINGS = {17:"Reins : filtration",18:"Équilibre hydrique",19:"Thermorégulation",20:"Défenses immunitaires",21:"Macronutriments"}

def main() -> None:
    manifest_path = DOMAIN / "manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    for number, (slug,title,description,triggers,animation) in RECORDS.items():
        svg_rel, meta_rel = f"holograms/{slug}.svg", f"holograms/{slug}.json"
        art, labels = SCENES[number]
        (DOMAIN / svg_rel).write_text(frame(title,HEADINGS[number],description,art,labels),encoding="utf-8")
        metadata = {"id":slug,"title_fr":title,"domain_id":"health","description_fr":description,"triggers":triggers,"svg":svg_rel,"research_report":REPORT,"animation_description_fr":animation}
        (DOMAIN / meta_rel).write_text(json.dumps(metadata,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
        entry = {"metadata":meta_rel,"svg":svg_rel}
        if entry not in manifest["holograms"]: manifest["holograms"].append(entry)
    manifest["research_report"] = REPORT
    manifest_path.write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(f"Generated SAN-017–021: {len(RECORDS)} original SVG assets")

if __name__ == "__main__": main()
