#!/usr/bin/env python3
"""Generate original, research-led HIS-001–010 history illustrations."""
from __future__ import annotations

import json
import xml.etree.ElementTree as ET
from pathlib import Path

from svgpathtools import parse_path

ROOT = Path(__file__).resolve().parents[1]
DOMAIN = ROOT / "domains/007-histoire"
OUT = DOMAIN / "holograms"
REPORT = "../../docs/reports/DOMAIN-7-RESEARCH-BATCH-01.md"

DEFS = '''<defs>
 <linearGradient id="soil" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#e5b86e"/><stop offset=".52" stop-color="#a96242"/><stop offset="1" stop-color="#512e3d"/></linearGradient>
 <linearGradient id="brick" x1="0" y1="0" x2="0" y2="1" data-volume-tone-count="3"><stop stop-color="#ffd99a"/><stop offset=".46" stop-color="#d17a55"/><stop offset="1" stop-color="#67384b"/></linearGradient>
 <linearGradient id="sand" x1="0" y1="0" x2="1" y2="1" data-volume-tone-count="3"><stop stop-color="#fff0bd"/><stop offset=".5" stop-color="#d7a85f"/><stop offset="1" stop-color="#876045"/></linearGradient>
 <linearGradient id="teal" x1="0" y1="0" x2="0" y2="1" data-volume-tone-count="3"><stop stop-color="#c9ffef"/><stop offset=".48" stop-color="#45aaa0"/><stop offset="1" stop-color="#155064"/></linearGradient>
 <linearGradient id="stone" x1="0" y1="0" x2="1" y2="1" data-volume-tone-count="3"><stop stop-color="#f2dfbc"/><stop offset=".48" stop-color="#aa9077"/><stop offset="1" stop-color="#554957"/></linearGradient>
 <linearGradient id="bronze" x1="0" y1="0" x2="1" y2="1" data-volume-tone-count="3"><stop stop-color="#f3d07b"/><stop offset=".48" stop-color="#9b7544"/><stop offset="1" stop-color="#3d4b48"/></linearGradient>
 <linearGradient id="lapis" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#9ce7ed"/><stop offset="1" stop-color="#334f88"/></linearGradient>
 <linearGradient id="paint" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#ffd889"/><stop offset=".52" stop-color="#d76858"/><stop offset="1" stop-color="#763d5a"/></linearGradient>
</defs>'''
STYLE = '''<style>@keyframes drift{to{stroke-dashoffset:-24}}.atlas-motion{animation:drift 7.2s linear infinite}.atlas-motion-off .atlas-motion{animation:none !important}</style>'''


def iso_box(cx: float, y: float, w: float, h: float, _depth: float = 28,
            top: str = "url(#sand)", front: str = "url(#brick)", side: str = "url(#stone)") -> str:
    """A small, explicit 30-degree isometric block with connected visible faces."""
    d = w * 0.57735026919  # exact ±30-degree axes for every volume face
    a, b, c, z = (cx-w/2, y), (cx, y-d/2), (cx+w/2, y), (cx, y+d/2)
    down = lambda p: (p[0], p[1]+h)
    ad, zd, cd = down(a), down(z), down(c)
    pts = lambda vs: " ".join(f"{x:.1f},{yy:.1f}" for x, yy in vs)
    attrs = 'stroke="#fff0d5" stroke-width="1.05" stroke-linejoin="round" data-iso-face="true" data-isometric-feature="architecture"'
    return (
        f'<polygon points="{pts((a,b,c,z))}" fill="{top}" {attrs} data-iso-orientation="top"/>'
        f'<polygon points="{pts((a,z,zd,ad))}" fill="{front}" {attrs} data-iso-orientation="front"/>'
        f'<polygon points="{pts((z,c,cd,zd))}" fill="{side}" {attrs} data-iso-orientation="side"/>'
    )


def normalize_paths(svg: str) -> str:
    """Serialize all artwork paths with validated absolute SVG commands."""
    namespace = "http://www.w3.org/2000/svg"
    ET.register_namespace("", namespace)
    root = ET.fromstring(svg)
    for element in root.iter(f"{{{namespace}}}path"):
        element.set("d", parse_path(element.attrib["d"]).d())
    return ET.tostring(root, encoding="unicode")


def scene(code: str, heading: str, desc: str, art: str, labels: tuple[str, str, str], motion: str) -> str:
    label_svg = ''.join(
        f'<text x="{x}" y="270" text-anchor="middle" fill="{color}" font-family="Arial, Helvetica, sans-serif" font-size="17" font-weight="700">{text}</text>'
        for x, color, text in zip((105, 240, 375), ("#ffe2a1", "#9ce7ed", "#ffc0a4"), labels)
    )
    return normalize_paths(f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 300" preserveAspectRatio="xMidYMid meet" data-safe-margin="8%" data-depth-pass="1" data-depth-gradient-count="5" data-isometric-scene="true">
<title>{code} — {heading}</title><desc>{desc}</desc>{STYLE}{DEFS}
<g class="depth-scene" data-safe-bounds="40 24 400 252">
<text x="240" y="50" text-anchor="middle" fill="#effcff" font-family="Arial, Helvetica, sans-serif" font-size="18" font-weight="700">{code} · {heading}</text>
<ellipse class="depth-ground-shadow" cx="240" cy="235" rx="184" ry="2.4" fill="#01070c" opacity=".88"/>
{art}
{motion}
</g>{label_svg}
</svg>''')


ITEMS = [
    (1, "agriculture-et-sedentarisation", "Agriculture et sédentarité", "Faucille, grains, sillons et réserve de céréales montrent un exemple néolithique de culture et de stockage; la chasse et la cueillette coexistent encore.", ("Culture", "Récolte", "Réserve"),
     iso_box(231, 167, 194, 28, 66, "url(#soil)", "#784648", "#4e3947") +
     iso_box(330, 178, 40, 12, 20, "#edc568", "#9a5d49", "#63434b") +
     '''<path d="M147 161l38-22m-27 30 38-22m-27 30 38-22m-27 30 38-22m-27 30 38-22" fill="none" stroke="#f0c87a" stroke-width="2" opacity=".75"/>
<g stroke="#b7d278" stroke-width="3" stroke-linecap="round"><path d="M139 154l-3-29m-1 16-11-8m12 3 9-10M169 145l-1-36m0 19-11-9m11 4 10-12M200 154l3-32m-1 17-10-8m11 3 10-10M230 146l2-39m-1 22-10-11m10 5 12-12M263 151l5-34m-3 18-10-9m11 2 11-10"/></g>
<g fill="#edc568" stroke="#fff0b4" stroke-width=".8"><ellipse cx="135" cy="123" rx="3" ry="6"/><ellipse cx="143" cy="116" rx="3" ry="6"/><ellipse cx="158" cy="108" rx="3" ry="6"/><ellipse cx="168" cy="108" rx="3" ry="6"/><ellipse cx="195" cy="122" rx="3" ry="6"/><ellipse cx="204" cy="120" rx="3" ry="6"/><ellipse cx="228" cy="107" rx="3" ry="6"/><ellipse cx="238" cy="107" rx="3" ry="6"/></g>
<path d="M292 165q23-15 47-3v24q-24 13-47-1z" fill="url(#sand)" stroke="#fff0d5" stroke-width="1.2"/><ellipse cx="316" cy="163" rx="24" ry="9" fill="#dfb66d" stroke="#fff0d5" stroke-width="1.1"/><ellipse cx="316" cy="163" rx="11" ry="4" fill="#563a48"/><path d="M298 174q18 7 37 0" fill="none" stroke="#fff0d5" stroke-width="1.3"/>''',
     '<path d="M100 210 C150 198 177 202 211 187" fill="none" stroke="#d4f0d2" stroke-width="2.5" stroke-dasharray="4 6" class="atlas-motion"/>'),
    (2, "uruk-croissance-urbaine", "Uruk, ville ancienne", "Quartier en briques crues avec grand édifice à degrés, maisons à cour et ruelles évoque l’expansion urbaine de la Mésopotamie méridionale au IVe millénaire av. n. è.", ("Ruelle", "Temple", "Maisons"),
     iso_box(240, 170, 220, 14, 85, "#bd855d", "#704254", "#493646") +
     iso_box(240, 126, 112, 50, 51, "url(#sand)", "#9a554c", "#573a49") +
     iso_box(240, 102, 78, 31, 34, "#f3ce8d", "#a85f52", "#664050") +
     iso_box(240, 84, 48, 24, 24, "#ffe0a0", "#b36750", "#754452") +
     iso_box(132, 168, 62, 30, 30, "#e4bb83", "#94564e", "#58404a") +
     iso_box(347, 168, 64, 30, 32, "#eac88d", "#9e5d4d", "#56404a") +
     '''<path d="M132 151v-15l14-11 14 11v15m-14-11v11m187-3v-18l16-12 16 12v18m-16-13v13" fill="#58384a" stroke="#ffe2ae" stroke-width="1.3"/>
<g fill="#f3d48d"><circle cx="206" cy="173" r="3"/><circle cx="215" cy="168" r="3"/><circle cx="224" cy="163" r="3"/><circle cx="256" cy="164" r="3"/><circle cx="265" cy="169" r="3"/></g>
<path d="M92 207l67-39m141 0 68 39" fill="none" stroke="#f3d48d" stroke-width="2" stroke-dasharray="3 7"/>''',
     '<path d="M151 172C171 160 188 160 207 171" fill="none" stroke="#9ce7ed" stroke-width="2.4" stroke-dasharray="5 7" class="atlas-motion"/>'),
    (3, "tablettes-ecriture-cuneiforme", "Tablette cunéiforme", "Une tablette d’argile porte des marques en coins et une empreinte de sceau; ces supports servaient notamment à noter des comptes, et le cunéiforme fut adapté à plusieurs langues.", ("Argile", "Signes", "Sceau"),
     iso_box(223, 133, 142, 25, 13, "url(#brick)", "#9a574e", "#604253") +
     iso_box(330, 184, 42, 8, 20, "#d7a85f", "#87504d", "#563b49") +
     '''<polygon points="162,128 222,94 284,128 222,162" fill="#d59568" stroke="#ffe0ae" stroke-width="1.5"/><polygon points="222,162 284,128 284,139 222,173" fill="#704353" stroke="#f5d7a9" stroke-width="1.2"/><polygon points="162,128 222,162 222,173 162,139" fill="#87504d" stroke="#f5d7a9" stroke-width="1.2"/>
<g fill="#5a3547" stroke="#f5d7a9" stroke-width=".6"><path d="M181 124l9-5 2 4-9 5zM199 119l9-5 2 4-9 5zM217 125l9-5 2 4-9 5zM235 132l9-5 2 4-9 5zM189 137l9-5 2 4-9 5zM208 144l9-5 2 4-9 5zM227 149l9-5 2 4-9 5zM246 142l9-5 2 4-9 5z"/></g>
<path d="M299 113l42-24 5 7-42 24z" fill="url(#sand)" stroke="#fff0d5" stroke-width="1.2"/><path d="M339 90l11-6 7 11-11 6z" fill="#826149" stroke="#ffe7bd" stroke-width="1"/>
<ellipse cx="319" cy="160" rx="21" ry="11" fill="none" stroke="#d8b374" stroke-width="5"/><ellipse cx="319" cy="160" rx="9" ry="4" fill="#563c4a"/>''',
     '<path d="M181 124L199 114L217 125L235 132" fill="none" stroke="#9ce7ed" stroke-width="2.3" stroke-dasharray="4 6" class="atlas-motion"/>'),
    (4, "complexe-funeraire-ancien-empire", "Complexe pyramidal", "Pyramide, temples reliés par une chaussée et zone cultivée au bord du Nil évoquent les composantes d’un complexe royal de l’Ancien Empire; le plan variait selon le règne.", ("Pyramide", "Chaussée", "Temple"),
     iso_box(174, 200, 130, 8, 48, "#e8c783", "#a77753", "#644654") +
     iso_box(329, 188, 66, 18, 38, "#e9c57b", "#a26b51", "#684753") +
     '''<polygon points="101,186 174,144 247,186 174,228" fill="#856048" stroke="#ffe8b6" stroke-width="1.1"/><polygon points="174,89 101,186 174,228" fill="#f0ca7e" stroke="#fff1c8" stroke-width="1.5"/><polygon points="174,89 247,186 174,228" fill="#bd8858" stroke="#fff1c8" stroke-width="1.5"/><path d="M174 97v124M160 108l-45 65m59-65 45 65" stroke="#f8e0aa" stroke-width="1.2" opacity=".55"/>
<polygon points="294,163 329,143 364,163 329,183" fill="#d7a85f" stroke="#ffedc4" stroke-width="1.1"/><polygon points="329,129 294,163 329,183" fill="#e8bd74" stroke="#ffedc4" stroke-width="1.2"/><polygon points="329,129 364,163 329,183" fill="#ad7956" stroke="#ffedc4" stroke-width="1.2"/>
<path d="M247 187L294 163" stroke="#f0d28b" stroke-width="13"/><path d="M247 187L294 163" stroke="#ffe5a4" stroke-width="2" stroke-dasharray="4 7"/>
<path d="M85 206q34-13 67 0t67 0" fill="none" stroke="#57cbd0" stroke-width="7"/><path d="M95 207q34-13 67 0t67 0" fill="none" stroke="#b5f0e8" stroke-width="1.5"/>''',
     '<path d="M94 207q34-13 67 0t67 0" fill="none" stroke="#efffff" stroke-width="2" stroke-dasharray="5 8" class="atlas-motion"/>'),
    (5, "mohenjo-daro-planification-urbaine", "Mohenjo-daro", "Îlot de briques, rues à angle droit, puits et caniveau en coupe représentent des éléments documentés de la planification urbaine de Mohenjo-daro.", ("Rues", "Puits", "Drainage"),
     iso_box(238, 160, 200, 14, 74, "#bf895f", "#714653", "#463847") +
     iso_box(204, 112, 40, 10, 22, "#d9ad72", "#9b634e", "#614453") +
     '''<path d="M121 127l84-48 84 48-84 49z" fill="#dba66e" stroke="#ffe8bf" stroke-width="1.3"/><path d="M205 176v45" stroke="#d7bf90" stroke-width="10"/><path d="M205 176v45" stroke="#55c4c2" stroke-width="4"/>
<path d="M129 128l76 44 76-44M155 109l76 44m-7-63v86m44-52v42m-129-45v42" fill="none" stroke="#f7d7a1" stroke-width="2.2"/>
<g fill="#a85e51" stroke="#ffe4b8" stroke-width="1"><path d="M139 115l22-13 16 9-22 13z"/><path d="M245 104l21 12-17 10-21-12z"/><path d="M154 151l20 12-17 10-20-12z"/><path d="M241 159l24-14 15 9-24 14z"/></g>
<ellipse cx="204" cy="112" rx="17" ry="9" fill="#7d5149" stroke="#fff0cf" stroke-width="2"/><ellipse cx="204" cy="112" rx="8" ry="4" fill="#172d3a"/><path d="M189 111v-14m30 14V97" stroke="#ffe4b8" stroke-width="2"/>
<path d="M160 177h89" stroke="#57cbd0" stroke-width="9"/><path d="M161 177h88" stroke="#c5fff0" stroke-width="1.4" stroke-dasharray="4 6"/>''',
     '<path d="M171 177h67" fill="none" stroke="#f1ffff" stroke-width="2" stroke-dasharray="4 7" class="atlas-motion"/>'),
    (6, "shang-os-oraculaires", "Os oraculaires Shang", "Plastron gravé, cavités préparées et fissures stylisées évoquent les consultations rituelles documentées à Anyang; les marques de cet exemple sont inventées.", ("Plastron", "Chaleur", "Fissure"),
     iso_box(238, 170, 168, 10, 44, "#745148", "#483846", "#302d3d") +
     iso_box(330, 158, 32, 10, 20, "#ffc66f", "#9b5a43", "#563d48") +
     '''<path d="M156 113 C169 88 201 75 238 82 C275 75 307 88 320 113 C327 135 316 165 294 180 C278 193 257 199 238 198 C219 199 198 193 182 180 C160 165 149 135 156 113Z" fill="url(#sand)" stroke="#fff0d5" stroke-width="2"/>
<path d="M167 118C187 95 213 91 238 97c25-6 51-2 71 21m-137 7c21 13 43 17 66 14 23 3 45-1 66-14m-115 25c18-9 34-10 49-6 15-4 31-3 49 6m-104 11c20-5 38-3 55 3 17-6 35-8 55-3" fill="none" stroke="#b47857" stroke-width="1.7"/>
<g fill="#382f40" stroke="#f2d3a5" stroke-width="1"><ellipse cx="190" cy="116" rx="6" ry="8"/><ellipse cx="216" cy="108" rx="6" ry="8"/><ellipse cx="260" cy="108" rx="6" ry="8"/><ellipse cx="286" cy="116" rx="6" ry="8"/></g>
<g fill="#603c49"><path d="M181 137l11-6 3 5-11 6zM207 133l11-6 3 5-11 6zM234 142l11-6 3 5-11 6zM265 135l11-6 3 5-11 6zM222 163l11-6 3 5-11 6zM249 165l11-6 3 5-11 6z"/></g>
<path d="M188 88q-7-20 6-28m92 28q7-20-6-28" fill="none" stroke="#ffc66f" stroke-width="3" stroke-linecap="round"/>''',
     '<path d="M190 111L205 127L199 142L220 151L210 171" fill="none" stroke="#ffdda2" stroke-width="2" stroke-dasharray="3 7" class="atlas-motion"/>'),
    (7, "bronzes-rituels-shang", "Bronze rituel Shang", "Vase tripode à poignées, décor en relief et ligne de joint évoquent les formes des bronzes rituels Shang; l’objet montré est une création originale, pas une réplique précise.", ("Poignées", "Vase", "Pieds"),
     iso_box(240, 175, 180, 8, 82, "#876846", "#59444a", "#3d3945") +
     iso_box(240, 195, 154, 12, 82, "#735c46", "#50404a", "#353645") +
     '''<path d="M171 106q-27-31-36-4q-5 18 25 20m149-16q27-31 36-4q5 18-25 20" fill="none" stroke="url(#bronze)" stroke-width="12"/><path d="M171 106q-27-31-36-4q-5 18 25 20m149-16q27-31 36-4q5 18-25 20" fill="none" stroke="#ffe7a6" stroke-width="1.6"/>
<path d="M177 105h126l-9 61q-7 30-54 30t-54-30z" fill="url(#bronze)" stroke="#ffe9b2" stroke-width="1.7"/><ellipse cx="240" cy="105" rx="63" ry="16" fill="#d3a35a" stroke="#fff0c9" stroke-width="1.6"/><ellipse cx="240" cy="105" rx="45" ry="9" fill="#342f3d" stroke="#f3d28e" stroke-width="1.2"/>
<path d="M188 120q52 22 104 0M183 153q57 22 114 0" fill="none" stroke="#ffdf92" stroke-width="2.4"/><path d="M191 132q20-18 38 0q11 11 22 0q18-18 38 0l-10 16h-78z" fill="#33484a" stroke="#e8c773" stroke-width="1.5"/>
<ellipse cx="218" cy="137" rx="7" ry="9" fill="#e8c773"/><ellipse cx="262" cy="137" rx="7" ry="9" fill="#e8c773"/><path d="M200 186l-9 27h17l12-18m60-9 9 27h-17l-12-18" fill="#886441" stroke="#ffe7ab" stroke-width="1.5"/>
<path d="M167 104v45m146-45v45" fill="none" stroke="#fff0cf" stroke-width="1" stroke-dasharray="3 5"/>''',
     '<path d="M195 111q45 17 90 0" fill="none" stroke="#fff0cf" stroke-width="2" stroke-dasharray="4 7" class="atlas-motion"/>'),
    (8, "caral-plateforme-place-circulaire", "Caral, plateforme et place", "Plateforme en terrasses, escalier et cour circulaire en contrebas évoquent l’architecture monumentale de Caral-Supe; des sacs de pierre sont montrés comme détail constructif.", ("Plateforme", "Escalier", "Cour"),
     iso_box(178, 165, 150, 26, 62, "#d1a568", "#91604d", "#624551") +
     iso_box(178, 146, 116, 22, 46, "#e5bd79", "#a16a4d", "#674958") +
     iso_box(178, 128, 82, 18, 31, "#f3d08a", "#b47551", "#76505b") +
     '''<polygon points="247,163 315,124 383,163 315,202" fill="#6c554d" stroke="#f1d9aa" stroke-width="1.3"/><ellipse cx="315" cy="163" rx="43" ry="20" fill="#c49a60" stroke="#f0d5a5" stroke-width="1.5"/><ellipse cx="315" cy="166" rx="32" ry="14" fill="#71514c" stroke="#e4bc77" stroke-width="1.5"/><ellipse cx="315" cy="169" rx="22" ry="9" fill="#263d4b"/><path d="M315 169v-16m-7 7 7-7 7 7" fill="none" stroke="#f3d08a" stroke-width="2"/>
<path d="M231 161l21-12 17 10-21 13z" fill="#dba95f" stroke="#fff0cb" stroke-width="1.2"/><path d="M237 162l20-12m-14 16 20-12" stroke="#f8dfaa" stroke-width="1.2"/>
<g fill="#b87a57" stroke="#f0d6a6" stroke-width=".8"><path d="M111 188l14-8 12 7-14 8z"/><path d="M135 201l14-8 12 7-14 8z"/><path d="M160 214l14-8 12 7-14 8z"/></g>
<path d="M122 186l13 7m12 6 13 7m12 6 13 7" stroke="#efd6a2" stroke-width="1"/>''',
     '<path d="M238 145C260 148 276 155 291 162" fill="none" stroke="#9ce7ed" stroke-width="2.3" stroke-dasharray="3 6" class="atlas-motion"/>'),
    (9, "tetes-colossales-olmeques", "Tête colossale olmèque", "Portrait sculpté dans un grand bloc de basalte avec coiffe et traits individualisés; l’échelle humaine rend visible le caractère monumental des têtes olmèques.", ("Basalte", "Visage", "Échelle"),
     iso_box(240, 182, 150, 9, 31, "#78604e", "#493947", "#34313d") +
     iso_box(354, 188, 28, 8, 18, "#a88e77", "#65515a", "#403d49") +
     '''<path d="M181 99q7-27 59-29 52 2 59 29l-7 78q-7 31-52 38-45-7-52-38z" fill="url(#stone)" stroke="#ffe5bd" stroke-width="1.8"/>
<path d="M177 104q0-30 63-37 63 7 63 37l-13 4q-12-15-50-15-38 0-50 15z" fill="#574555" stroke="#eed8b4" stroke-width="1.5"/><path d="M190 102q50 12 100 0" fill="none" stroke="#d9c09a" stroke-width="3"/>
<path d="M196 126q16-13 33 0m22 0q17-13 33 0" fill="none" stroke="#f0d2aa" stroke-width="6" stroke-linecap="round"/><ellipse cx="212" cy="127" rx="3" ry="2" fill="#f5e4c9"/><ellipse cx="268" cy="127" rx="3" ry="2" fill="#f5e4c9"/>
<path d="M240 125l-11 29 14 6" fill="none" stroke="#71606a" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/><path d="M216 169q24 11 48 0" fill="none" stroke="#f0d2aa" stroke-width="7" stroke-linecap="round"/><path d="M220 173q20 7 40 0" fill="none" stroke="#ead6b8" stroke-width="1.6"/>
<path d="M184 147q-11 7-4 23 7 10 15 5m119-28q11 7 4 23-7 10-15 5" fill="#a88e77" stroke="#eddbba" stroke-width="1.4"/><path d="M195 95v85m90-85v85" stroke="#fff0d6" stroke-width="1.2" opacity=".55"/>
<path d="M354 185v-37m-6 0h12m-12 37h12" stroke="#9ce7ed" stroke-width="2.2"/><circle cx="354" cy="139" r="4" fill="#9ce7ed"/>''',
     '<path d="M354 185V148" fill="none" stroke="#9ce7ed" stroke-width="2.2" stroke-dasharray="4 7" class="atlas-motion"/>'),
    (10, "cnossos-images-saut-taureau", "Cnossos, saut au taureau", "Panneau peint en stuc avec fragments visibles, taureau en mouvement et figure acrobatique évoque l’iconographie minoenne; la composition est une interprétation originale, non la copie d’une fresque restaurée.", ("Stuc", "Taureau", "Fragments"),
     iso_box(240, 191, 160, 10, 47, "#714552", "#4b3747", "#383442") +
     iso_box(132, 188, 34, 9, 20, "#e4b773", "#9c5e4d", "#5c424b") +
     '''<polygon points="127,94 240,73 353,94 353,177 240,197 127,177" fill="#ca8061" stroke="#ffe9c8" stroke-width="2"/><polygon points="138,102 240,84 342,102 342,168 240,186 138,168" fill="#4f7590" stroke="#edc98d" stroke-width="1.3"/>
<path d="M169 137q14-21 37-19l31 3q24-17 53-8l21 12-9 13-23 0q-13 21-44 19l-37-4q-19 7-34-3z" fill="url(#paint)" stroke="#ffe2ae" stroke-width="1.5"/>
<path d="M288 116l13-12 10 3-6 12m-69 7q-10-21-3-30m7 31q8-21 16-22" fill="none" stroke="#f5d497" stroke-width="4" stroke-linecap="round"/><path d="M183 139l-20-18m26 25-18 17m105-24 18 18m-11-15 23 13" fill="none" stroke="#e8bd82" stroke-width="5" stroke-linecap="round"/>
<path d="M212 126q15-16 24-5l7 16-11 9-11-7-13-2z" fill="#f4dba5" stroke="#fff0cf" stroke-width="1.2"/><circle cx="219" cy="120" r="5" fill="#f5d6a3"/><path d="M220 145l-8 15m17-15 8 14" stroke="#f5d6a3" stroke-width="4" stroke-linecap="round"/>
<path d="M156 111l25-5m-31 51 26 5m118-53 23 7m-9 49 23-5" stroke="#eabf7f" stroke-width="3"/><path d="M205 92v22m55 61v14m-92-12v9m130-77v12" stroke="#f6dfb8" stroke-width="2" opacity=".8"/>''',
     '<path d="M156 101C210 89 270 89 324 101" fill="none" stroke="#ffd98b" stroke-width="2.3" stroke-dasharray="5 8" class="atlas-motion"/>'),
]

ANIMATION_DESCRIPTIONS = {
    1: "Le repère parcourt lentement un sillon jusqu’à la réserve de grains, sans clignotement.",
    2: "Un filet lumineux suit lentement la ruelle entre les maisons et le temple.",
    3: "Une marque discrète glisse lentement le long d’une ligne de signes fictifs.",
    4: "La ligne claire suit lentement le bord du Nil représenté près du complexe.",
    5: "Un filet d’eau avance lentement dans le canal représenté en coupe.",
    6: "Un repère souligne progressivement une fissure, sans pulsation ni clignotement.",
    7: "Un reflet discret suit lentement la ligne de joint du vase en bronze.",
    8: "Un repère suit lentement l’escalier vers la cour circulaire en contrebas.",
    9: "Le repère de mesure se déplace lentement près de la sculpture monumentale.",
    10: "Un reflet doux longe lentement le bord du panneau peint en stuc.",
}


def write_batch() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    records = []
    for number, slug, title, description, labels, art, motion in ITEMS:
        code = f"HIS-{number:03d}"
        identifier = f"his-{number:03d}-{slug}"
        drawing = scene(code, title, description, art, labels, motion)
        metadata = {
            "id": identifier,
            "title_fr": f"{code} — {title}",
            "domain_id": "history",
            "description_fr": description,
            "triggers": [title.lower(), f"{title.lower()} histoire civilisation", f"{slug.replace('-', ' ')}"],
            "svg": f"holograms/{identifier}.svg",
            "research_report": REPORT,
            "animation_description_fr": ANIMATION_DESCRIPTIONS[number],
        }
        (OUT / f"{identifier}.svg").write_text(drawing, encoding="utf-8")
        (OUT / f"{identifier}.json").write_text(json.dumps(metadata, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        records.append({"metadata": f"holograms/{identifier}.json", "svg": f"holograms/{identifier}.svg"})
    manifest = {"domain_id": "history", "version": "0.1.0", "research_report": REPORT, "holograms": records}
    (DOMAIN / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Créé : {len(records)} hologrammes HIS-001–HIS-010 dans {DOMAIN}")


if __name__ == "__main__":
    write_batch()
