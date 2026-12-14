#!/usr/bin/env python3
"""Create the researched first ten draft drawings for the electronics domain."""
from __future__ import annotations

import json
from pathlib import Path
import xml.etree.ElementTree as ET

from svgpathtools import parse_path

OUT = Path(__file__).resolve().parent / "holograms"
ET.register_namespace("", "http://www.w3.org/2000/svg")
SVG = "{http://www.w3.org/2000/svg}"
DOMAIN_ID = "electronics"

ASSETS = [
    {
        "id": "elec-001-resistance-dissipation", "title": "Résistance — valeur et dissipation",
        "description": "Une résistance transforme une partie de l'énergie électrique en chaleur; sa valeur, sa tolérance et sa puissance admissible sont des caractéristiques distinctes.",
        "triggers": ["résistance ohm résistance électrique resistor dissipation ohms"],
        "animation": "Le courant traverse la piste résistive tandis que la chaleur se diffuse vers l’air.",
        "labels": ["Courant I", "Tension V", "Dissipation"],
        "art": '''<g stroke-linecap="round" stroke-linejoin="round"><path d="M68 158H165M315 158H412" stroke="#90aeb4" stroke-width="4"/><path d="M68 158H151" class="atlas-motion" fill="none" stroke="#ffc36b" stroke-width="3" stroke-dasharray="7 7"/><rect x="150" y="126" width="180" height="64" rx="28" fill="url(#body)" stroke="#a9dce0" stroke-width="2"/><ellipse cx="161" cy="158" rx="12" ry="28" fill="#2d5662" stroke="#d7f1ee" stroke-width="1.5"/><path d="M198 131V185M222 128V188M248 128V188M274 131V185" stroke="#e88870" stroke-width="8"/><path d="M189 130V186M213 128V188M239 128V188M265 131V185" stroke="#653743" stroke-width="2"/><path d="M162 137H320" stroke="#eaffff" stroke-width="1" opacity=".55"/><path d="M184 203c-8 7-8 13 0 18m27-18c-8 7-8 13 0 18m27-18c-8 7-8 13 0 18m27-18c-8 7-8 13 0 18" fill="none" stroke="#ffbf69" stroke-width="2" opacity=".8"/></g>'''
    },
    {
        "id": "elec-002-condensateur-champ", "title": "Condensateur — charge et champ",
        "description": "Deux armatures séparées par un diélectrique stockent de l'énergie dans un champ électrique; les charges ne traversent pas le diélectrique.",
        "triggers": ["condensateur charge champ electrique capacitor dielectric"],
        "animation": "Les charges s'accumulent sur les armatures tandis que le champ électrique se met en place.",
        "labels": ["Armature +Q", "Champ E", "Énergie"],
        "art": '''<g stroke-linecap="round" stroke-linejoin="round"><path d="M78 157H184M296 157H402" stroke="#7f9ea6" stroke-width="3"/><path d="M78 157H184" class="atlas-motion" fill="none" stroke="#ffc36b" stroke-width="2.5" stroke-dasharray="6 7"/><rect x="185" y="107" width="20" height="100" rx="3" fill="url(#gold)" stroke="#ffde9a" stroke-width="2"/><rect x="275" y="107" width="20" height="100" rx="3" fill="url(#gold)" stroke="#ffde9a" stroke-width="2"/><rect x="207" y="113" width="66" height="88" rx="7" fill="url(#dielectric)" stroke="#56d7d6" stroke-width="1.5"/><path d="M222 124V190M239 124V190M256 124V190" stroke="#94f2e4" stroke-width="2" stroke-dasharray="3 7"/><circle cx="195" cy="128" r="4" fill="#ffbf69"/><circle cx="195" cy="151" r="4" fill="#ffbf69"/><circle cx="195" cy="174" r="4" fill="#ffbf69"/><circle cx="285" cy="128" r="4" fill="#69a7ff"/><circle cx="285" cy="151" r="4" fill="#69a7ff"/><circle cx="285" cy="174" r="4" fill="#69a7ff"/><path d="M204 120H274M204 144H274M204 168H274M204 192H274" stroke="#93f2e8" stroke-width="1.3" stroke-dasharray="2 6" opacity=".85"/><path d="M320 202v-36m-6 6 6-6 6 6" fill="none" stroke="#8be0b1" stroke-width="2"/></g>'''
    },
    {
        "id": "elec-003-mlcc-multicouche", "title": "MLCC — condensateur céramique multicouche",
        "description": "Les électrodes internes alternées et les couches céramiques forment une capacité compacte entre deux terminaisons; la valeur effective dépend de la famille et du point de fonctionnement.",
        "triggers": ["MLCC condensateur céramique multicouche céramique CMS"],
        "animation": "Une impulsion se propage entre les électrodes alternées du condensateur multicouche.",
        "labels": ["Borne", "Électrodes", "Céramique"],
        "art": '''<g stroke-linejoin="round"><polygon points="145,127 286,127 322,108 181,108" fill="#4396a1" stroke="#9be5e5" stroke-width="1.7"/><polygon points="286,127 322,108 322,174 286,194" fill="#164854" stroke="#79c8d1" stroke-width="1.7"/><rect x="145" y="127" width="141" height="67" rx="2" fill="url(#body)" stroke="#b4e8e6" stroke-width="1.7"/><rect x="137" y="124" width="17" height="73" rx="5" fill="url(#gold)" stroke="#ffe0a1" stroke-width="1.5"/><rect x="278" y="124" width="16" height="73" rx="5" fill="url(#gold)" stroke="#ffe0a1" stroke-width="1.5"/><path d="M155 137H269M168 147H284M155 157H269M168 167H284M155 177H269" stroke="#7ef0df" stroke-width="3"/><path d="M168 142H284M155 152H269M168 162H284M155 172H269M168 182H284" stroke="#183a49" stroke-width="3"/><path d="M80 160H135M296 160H397" stroke="#88a8ae" stroke-width="3"/><path d="M82 160H128" class="atlas-motion" fill="none" stroke="#ffc36b" stroke-width="2.5" stroke-dasharray="6 6"/><path d="M324 124v45m-6-6 6 6 6-6" fill="none" stroke="#8be0b1" stroke-width="2"/></g>'''
    },
    {
        "id": "elec-004-electrolytique-polarite", "title": "Électrolytique — polarité et ondulation",
        "description": "Le condensateur électrolytique aluminium classique est polarisé; sa tension, son courant d'ondulation et sa température admissibles dépendent de sa référence.",
        "triggers": ["condensateur électrolytique polarité aluminium ondulation"],
        "animation": "Le condensateur se recharge à chaque crête et l'ondulation restante diminue sur la charge.",
        "labels": ["Anode +", "Oxyde", "Cathode −"],
        "art": '''<g stroke-linecap="round" stroke-linejoin="round"><ellipse cx="239" cy="188" rx="67" ry="17" fill="#163c49" stroke="#76d4d7" stroke-width="2"/><rect x="172" y="119" width="134" height="69" fill="url(#body)" stroke="#8ad8dc" stroke-width="2"/><ellipse cx="239" cy="119" rx="67" ry="17" fill="url(#gold)" stroke="#ffe7b3" stroke-width="2"/><path d="M176 130v53M302 130v53" stroke="#bde9e7" stroke-width="1.5" opacity=".6"/><path d="M219 116v-11h40v11" fill="none" stroke="#ffc36b" stroke-width="3"/><path d="M231 105v-10m16 10v-10" stroke="#eaf6f7" stroke-width="2"/><path d="M152 146H171M307 146H326" stroke="#a7bec4" stroke-width="3"/><path d="M140 135h10m-5-5v10m185-5h10" stroke="#ffc36b" stroke-width="2.5"/><path d="M134 146h18m174 0h20" class="atlas-motion" fill="none" stroke="#ffbf69" stroke-width="2.5" stroke-dasharray="6 6"/><path d="M126 201c16-8 26-8 42 0s26 8 42 0 26-8 42 0 26 8 42 0 26-8 42 0" fill="none" stroke="#71dbd6" stroke-width="2"/><path d="M127 207H354" stroke="#688991" stroke-width="1" stroke-dasharray="4 4"/></g>'''
    },
    {
        "id": "elec-005-inductance-noyau", "title": "Inductance — bobinage et saturation",
        "description": "Le courant du bobinage crée un flux magnétique; l'inductance s'oppose aux variations de courant et un noyau réel peut saturer.",
        "triggers": ["inductance bobine noyau saturation magnétique"],
        "animation": "Le flux magnétique se renforce pendant que le courant de la bobine augmente.",
        "labels": ["Courant I", "Flux Φ", "Noyau"],
        "art": '''<g stroke-linecap="round" stroke-linejoin="round"><rect x="162" y="153" width="156" height="42" rx="8" fill="url(#core)" stroke="#78d4db" stroke-width="2"/><path d="M154 174H326" stroke="#112f3b" stroke-width="16" opacity=".8"/><path d="M154 174H326" class="atlas-motion" fill="none" stroke="#78e8da" stroke-width="2" stroke-dasharray="6 8"/><path d="M156 138c0-22 20-22 20 0v72c0 22 20 22 20 0v-72c0-22 20-22 20 0v72c0 22 20 22 20 0v-72c0-22 20-22 20 0v72c0 22 20 22 20 0v-72c0-22 20-22 20 0v72c0 22 20 22 20 0" fill="none" stroke="#f2a86d" stroke-width="7"/><path d="M127 155c-22 8-22 31 0 39m226-39c22 8 22 31 0 39" fill="none" stroke="#67c5df" stroke-width="2" stroke-dasharray="4 5"/><path d="M132 164l-6-8-6 8m228 0 6-8 6 8" fill="none" stroke="#9be5e5" stroke-width="2"/><path d="M220 121v-18m20 18v-18m20 18v-18" stroke="#ffc36b" stroke-width="2"/><path d="M348 180V120M348 180H420" stroke="#a8c2c8" stroke-width="1.5"/><path d="M352 174C365 170 372 160 380 146C388 133 400 128 416 127" fill="none" stroke="#ffbf69" stroke-width="3"/><path d="M354 174H416M354 174v-46" stroke="#67c5df" stroke-width="1" stroke-dasharray="3 4"/><text x="384" y="109" text-anchor="middle" fill="#e8fcff" font-family="Arial, Helvetica, sans-serif" font-size="16" font-weight="700">B–H</text></g>'''
    },
    {
        "id": "elec-006-potentiometre-curseur", "title": "Potentiomètre — piste et curseur",
        "description": "Une piste résistive et un curseur mobile donnent un diviseur à trois bornes ou une résistance variable à deux bornes; la charge influe sur la sortie.",
        "triggers": ["potentiomètre curseur résistance variable diviseur rhéostat"],
        "animation": "Le curseur glisse sur la piste et fait varier le rapport de tension en sortie.",
        "labels": ["Piste", "Curseur", "Sortie"],
        "art": '''<g stroke-linecap="round" stroke-linejoin="round"><circle cx="239" cy="151" r="57" fill="#102c39" stroke="#79d6dc" stroke-width="12"/><circle cx="239" cy="151" r="43" fill="#0a1b25" stroke="#375c69" stroke-width="2"/><path d="M199 116a52 52 0 0 1 80 5" fill="none" stroke="#ffc36b" stroke-width="5" stroke-dasharray="7 7" class="atlas-motion"/><path d="M239 151L270 112" stroke="#eaf6f7" stroke-width="6"/><circle cx="239" cy="151" r="9" fill="url(#gold)" stroke="#fff0cb" stroke-width="2"/><path d="M270 111l17-20m-31-4 30 0 15 22" fill="none" stroke="#9be5e5" stroke-width="4"/><path d="M183 213v14m56-14v14m56-14v14M183 227H295" stroke="#8ba9ae" stroke-width="2"/><path d="M183 213V201m56 12v-42m56 42v-12" stroke="#8ba9ae" stroke-width="2"/><path d="M239 186v22" class="atlas-motion" fill="none" stroke="#ffbf69" stroke-width="2.5" stroke-dasharray="4 4"/></g>'''
    },
    {
        "id": "elec-007-transformateur-couplage", "title": "Transformateur — couplage magnétique",
        "description": "Deux enroulements séparés transfèrent l'énergie par un flux variable dans un noyau; le rapport de spires décrit le modèle idéal, pas une création de puissance.",
        "triggers": ["transformateur primaire secondaire spires flux isolation"],
        "animation": "Le flux alternatif du primaire traverse le noyau et induit une tension au secondaire.",
        "labels": ["Primaire", "Flux", "Secondaire"],
        "art": '''<g stroke-linecap="round" stroke-linejoin="round"><path d="M207 108h66v20h-48v70h48v20h-66v-20h-12v-70h12z" fill="url(#core)" stroke="#86d8df" stroke-width="2"/><path d="M154 116C137 116 137 133 154 133C171 133 171 150 154 150C137 150 137 167 154 167C171 167 171 184 154 184C137 184 137 201 154 201" fill="none" stroke="#f2a86d" stroke-width="6"/><path d="M326 116C309 116 309 133 326 133C343 133 343 150 326 150C309 150 309 167 326 167C343 167 343 184 326 184C309 184 309 201 326 201" fill="none" stroke="#68c6ec" stroke-width="6"/><path d="M112 134h24M112 185h24M344 134h24M344 185h24" stroke="#a9c1c8" stroke-width="2"/><path d="M173 123h20m-20 17h20m-20 17h20m-20 17h20m-20 17h20m-20 17h20M287 123h20m-20 17h20m-20 17h20m-20 17h20m-20 17h20m-20 17h20" stroke="#8be0b1" stroke-width="1.8"/><path d="M221 149h38m-8-6 8 6-8 6M259 178h-38m8-6-8 6 8 6" fill="none" stroke="#ffc36b" stroke-width="2" stroke-dasharray="5 5" class="atlas-motion"/></g>'''
    },
    {
        "id": "elec-008-fusible-coupure", "title": "Fusible — surintensité et coupure",
        "description": "L'élément fusible s'échauffe et s'ouvre sous une surintensité prolongée; le temps et le pouvoir de coupure dépendent du type choisi.",
        "triggers": ["fusible surintensité coupure élément fusible ampérage"],
        "animation": "Le courant traverse l'élément fusible puis s'arrête lorsque le lien est rompu.",
        "labels": ["Lien fusible", "Courant", "Coupure"],
        "art": '''<g stroke-linecap="round" stroke-linejoin="round"><rect x="112" y="132" width="256" height="48" rx="24" fill="url(#glass)" stroke="#b2e7ea" stroke-width="2"/><ellipse cx="126" cy="156" rx="15" ry="23" fill="#b98756" stroke="#ffe0a1" stroke-width="2"/><ellipse cx="354" cy="156" rx="15" ry="23" fill="#b98756" stroke="#ffe0a1" stroke-width="2"/><path d="M126 156H216l13-8M247 164l13-8h68" fill="none" stroke="#ffc36b" stroke-width="4"/><path d="M78 156h37M366 156h38" stroke="#a4bcc2" stroke-width="4"/><path d="M80 156h78" class="atlas-motion" fill="none" stroke="#8be0b1" stroke-width="2.5" stroke-dasharray="7 6"/><circle cx="238" cy="150" r="4" fill="#ff9c70"/><path d="M228 142l-6-8m22 8 6-8m-17 28-7 7m20-7 7 7" stroke="#ff9c70" stroke-width="2"/><path d="M149 198h70m38 0h70" stroke="#74949c" stroke-width="1.5" stroke-dasharray="5 5"/><path d="M226 190l24 16m0-16-24 16" stroke="#f39abb" stroke-width="2.5"/></g>'''
    },
    {
        "id": "elec-009-relais-electromecanique", "title": "Relais électromécanique — bobine et contacts",
        "description": "Une bobine devient un électroaimant et déplace une armature qui commute des contacts; commande et circuit de charge restent isolés mécaniquement.",
        "triggers": ["relais bobine armature contacts normalement ouvert fermé"],
        "animation": "La bobine attire l'armature et rapproche le contact mobile du contact normalement ouvert.",
        "labels": ["Bobine", "Armature", "Contacts"],
        "art": '''<g stroke-linecap="round" stroke-linejoin="round"><rect x="83" y="137" width="104" height="50" rx="7" fill="url(#core)" stroke="#84d9df" stroke-width="2"/><path d="M98 142v40m14-40v40m14-40v40m14-40v40m14-40v40m14-40v40" stroke="#f2a86d" stroke-width="4"/><path d="M188 162h49l39-26" stroke="#d9ebed" stroke-width="5"/><circle cx="238" cy="162" r="6" fill="#ffc36b" stroke="#fff0c8" stroke-width="2"/><path d="M277 136h29m-29 52h29" stroke="#9ab7bd" stroke-width="4"/><circle cx="306" cy="136" r="5" fill="#8be0b1"/><circle cx="306" cy="188" r="5" fill="#f39abb"/><path d="M238 162l35-21" class="atlas-motion" fill="none" stroke="#ffc36b" stroke-width="2" stroke-dasharray="5 5"/><path d="M306 136h42m-42 52h42" stroke="#7797a0" stroke-width="2"/><path d="M84 211H184m-100 0v-13m100 13v-13" stroke="#5b7b84" stroke-width="2"/></g>'''
    },
    {
        "id": "elec-010-interrupteur-rebond", "title": "Interrupteur — contact et rebond",
        "description": "Les contacts mécaniques basculent entre circuit ouvert et fermé; lors d'une transition, le rebond peut produire plusieurs fronts avant stabilisation.",
        "triggers": ["interrupteur contact rebond commutation bouton"],
        "animation": "Le contact bascule une fois puis se stabilise après quelques rebonds mécaniques.",
        "labels": ["Ouvert", "Fermé", "Rebond"],
        "art": '''<g stroke-linecap="round" stroke-linejoin="round"><rect x="76" y="140" width="184" height="52" rx="13" fill="url(#body)" stroke="#8bd8de" stroke-width="2"/><circle cx="109" cy="166" r="9" fill="#ffc36b"/><circle cx="229" cy="166" r="9" fill="#8be0b1"/><path d="M109 166l74-34" stroke="#eaf6f7" stroke-width="8"/><path d="M181 128l10-5" stroke="#ffc36b" stroke-width="3"/><path d="M305 201V110m0 91h116" stroke="#65858f" stroke-width="1.5"/><path d="M312 132h22v35h8v-35h8v35h8v-35h8v35h9v-35h34" fill="none" stroke="#f39abb" stroke-width="3"/><path d="M311 177h99" stroke="#8be0b1" stroke-width="2"/><path d="M312 132h18" class="atlas-motion" fill="none" stroke="#ffc36b" stroke-width="2.5" stroke-dasharray="5 5"/><path d="M181 205h39m-7-7 7 7-7 7" fill="none" stroke="#76d4dc" stroke-width="2"/></g>'''
    },
]


def build(item: dict) -> str:
    ident = item["id"]
    labels = item["labels"]
    return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 300" preserveAspectRatio="xMidYMid meet" data-safe-margin="8%">
<title>{item['title']}</title><desc>{item['description']}</desc>
<defs>
 <linearGradient id="body" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#72cbd1"/><stop offset=".45" stop-color="#246171"/><stop offset="1" stop-color="#102d3b"/></linearGradient>
 <linearGradient id="gold" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#fff0bd"/><stop offset=".5" stop-color="#d6a655"/><stop offset="1" stop-color="#85552f"/></linearGradient>
 <linearGradient id="core" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#6e9eb1"/><stop offset=".55" stop-color="#2e586d"/><stop offset="1" stop-color="#173647"/></linearGradient>
 <linearGradient id="glass" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#9ee6e5" stop-opacity=".5"/><stop offset=".5" stop-color="#27717d" stop-opacity=".34"/><stop offset="1" stop-color="#a7ece5" stop-opacity=".53"/></linearGradient>
 <linearGradient id="dielectric" x1="0" y1="0" x2="1" y2="0"><stop stop-color="#19505d"/><stop offset=".5" stop-color="#2f8790"/><stop offset="1" stop-color="#153b49"/></linearGradient>
</defs>
<style>
@keyframes current-flow{{to{{stroke-dashoffset:-28}}}} .atlas-motion{{animation:current-flow 1.8s linear infinite}}
.atlas-motion-off .atlas-motion {{ animation: none !important; }}
</style>
{item['art']}
<text x="240" y="49" text-anchor="middle" fill="#e8fcff" font-family="Arial, Helvetica, sans-serif" font-size="18" font-weight="700">{item['title'].split(' — ')[0]}</text>
<text x="240" y="78" text-anchor="middle" fill="#88efbd" font-family="Arial, Helvetica, sans-serif" font-size="16" font-weight="700">Lot 01 · Matériel électronique</text>
<text x="102" y="260" text-anchor="middle" fill="#69a7ff" font-family="Arial, Helvetica, sans-serif" font-size="16" font-weight="700">{labels[0]}</text>
<text x="240" y="260" text-anchor="middle" fill="#ffc36b" font-family="Arial, Helvetica, sans-serif" font-size="16" font-weight="700">{labels[1]}</text>
<text x="378" y="260" text-anchor="middle" fill="#88efbd" font-family="Arial, Helvetica, sans-serif" font-size="16" font-weight="700">{labels[2]}</text>
</svg>
'''


def flatten_paths(svg: str) -> str:
    """Convert decorative Bézier/arc paths to sampled polylines for Atlas' strict SVG validator."""
    root = ET.fromstring(svg)
    for parent in root.iter():
        for child in list(parent):
            if child.tag != SVG + "path":
                continue
            parsed = parse_path(child.attrib.get("d", ""))
            groups: list[list[complex]] = []
            points: list[complex] = []
            previous: complex | None = None
            for segment in parsed:
                if previous is not None and abs(segment.start - previous) > 1e-5:
                    if len(points) > 1:
                        groups.append(points)
                    points = []
                if not points:
                    points.append(segment.start)
                steps = 1 if segment.__class__.__name__ == "Line" else 12
                points.extend(segment.point(index / steps) for index in range(1, steps + 1))
                previous = segment.end
            if len(points) > 1:
                groups.append(points)
            index = list(parent).index(child)
            parent.remove(child)
            for offset, group in enumerate(groups):
                attrs = dict(child.attrib)
                attrs.pop("d", None)
                attrs["points"] = " ".join(f"{point.real:.2f},{point.imag:.2f}" for point in group)
                replacement = ET.Element(SVG + "polyline", attrs)
                parent.insert(index + offset, replacement)
    return ET.tostring(root, encoding="unicode")


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    for item in ASSETS:
        svg_name = item["id"] + ".svg"
        metadata = {
            "id": item["id"],
            "title_fr": "ELEC-" + item["id"].split("-")[1] + " — " + item["title"],
            "domain_id": DOMAIN_ID,
            "description_fr": item["description"],
            "triggers": item["triggers"],
            "svg": "holograms/" + svg_name,
            "animation_description_fr": item["animation"],
            "research_report": "../../docs/reports/DOMAIN-2-RESEARCH-BATCH-01.md",
        }
        (OUT / svg_name).write_text(flatten_paths(build(item)), encoding="utf-8")
        (OUT / (item["id"] + ".json")).write_text(json.dumps(metadata, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Created {len(ASSETS)} researched draft SVG/JSON pairs in {OUT}")


if __name__ == "__main__":
    main()
