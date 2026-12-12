#!/usr/bin/env python3
"""Draw the first five isometric, researched processor composition fixes."""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1]
DOMAIN = ROOT / "domains/001-processeur"
OUT = DOMAIN / "holograms"
sys.path.insert(0, str(ROOT / "tooling"))
from generate_pilot import BLUE, CYAN, DARK, GOLD, GREEN, INK, PINK, WHITE, Scene, defs  # noqa: E402

MOTION = {
    "cpu-048-interruptions-exceptions-traps": ("route", "causeTurn", "@keyframes causeTurn{0%,100%{transform:rotate(-24deg)}50%{transform:rotate(24deg)}} .route{animation:causeTurn 3s ease-in-out infinite;transform-box:fill-box;transform-origin:center}"),
    "cpu-049-atomiques-barrieres-memoire": ("commit", "atomicCommit", "@keyframes atomicCommit{0%,44%{transform:translateY(0);opacity:.55}54%,76%{transform:translateY(-9px);opacity:1}100%{transform:translateY(0);opacity:.55}} @keyframes orderAccess{0%,10%{transform:translateX(0);opacity:.45}30%,42%{transform:translateX(-10px);opacity:1}62%,100%{transform:translateX(0);opacity:.45}} .commit{animation:atomicCommit 3s steps(1,end) infinite} .ordered{animation:orderAccess 4s ease-in-out infinite;transform-box:fill-box;transform-origin:center} .order-2{animation-delay:1.1s} .order-3{animation-delay:2.2s}"),
    "cpu-023-format-instruction-binaire": ("fields", "fieldLift", "@keyframes fieldLift{0%,30%,100%{transform:translateY(0)}50%,75%{transform:translateY(-7px)}} .fields{animation:fieldLift 3.4s ease-in-out infinite;transform-box:fill-box;transform-origin:center} .field-2{animation-delay:.55s} .field-3{animation-delay:1.1s} .field-4{animation-delay:1.65s} .field-5{animation-delay:2.2s}"),
    "cpu-036-ligne-cache-localite": ("word", "wordLoad", "@keyframes wordLoad{0%,12%{opacity:.35}28%,44%{opacity:1}60%,100%{opacity:.42}} .word{animation:wordLoad 3.2s steps(1,end) infinite} .word-1{animation-delay:.35s} .word-2{animation-delay:.7s} .word-4{animation-delay:1.05s} .word-5{animation-delay:1.4s} .word-6{animation-delay:1.75s}"),
    "cpu-024-cycle-instruction": ("phase", "instructionCycle", "@keyframes instructionCycle{0%,18%{opacity:1}20%,100%{opacity:.35}} .phase{animation:instructionCycle 5s steps(1,end) infinite} .phase-decode{animation-delay:1s} .phase-execute{animation-delay:2s} .phase-memory{animation-delay:3s} .phase-write{animation-delay:4s}"),
}

META = {
    "cpu-048-interruptions-exceptions-traps": {
        "heading": "Causes vers le gestionnaire", "caption": "Synchrone ou asynchrone",
        "description": "Une exception liée à l'instruction et une interruption externe suivent des voies distinctes vers le gestionnaire de traps.",
        "triggers": ["interruption processeur", "exception synchrone", "gestionnaire de traps"],
        "animation": "Le sélecteur pivote entre la cause liée à l'instruction et l'événement externe avant de diriger chacun vers le gestionnaire.",
        "left": "Instruction fautive", "right": "Signal externe",
    },
    "cpu-049-atomiques-barrieres-memoire": {
        "heading": "Valeur atomique et ordre", "caption": "Indivisible, puis ordonné",
        "description": "Une mise à jour atomique apparaît comme un seul changement; une barrière impose séparément l'ordre des accès mémoire.",
        "triggers": ["opération atomique", "barrière mémoire", "ordre des accès mémoire"],
        "animation": "La capsule de mise à jour se soulève d'un seul mouvement; les trois marqueurs franchissent ensuite le seuil un par un.",
        "left": "Mise à jour unique", "right": "Accès ordonnés",
    },
    "cpu-023-format-instruction-binaire": {
        "heading": "Champs du format R", "caption": "Une instruction de 32 bits",
        "description": "Un encodage RISC-V R-type répartit 32 bits entre opcode, destination, fonction et registres source; les champs dépendent du format.",
        "triggers": ["champs d'instruction", "format RISC-V R-type", "opcode et registres"],
        "animation": "Les champs de l'instruction se soulèvent l'un après l'autre, révélant les limites et les largeurs du format R.",
        "left": "Opcode · fonction", "right": "Registres source",
    },
    "cpu-036-ligne-cache-localite": {
        "heading": "Mots d'une ligne cache", "caption": "L'adresse et ses voisins",
        "description": "Un accès peut remplir une ligne avec des mots voisins de l'adresse demandée; taille et politique dépendent du processeur.",
        "triggers": ["ligne de cache", "mots voisins en mémoire", "localité des données"],
        "animation": "Après le mot demandé, les mots voisins s'illuminent en séquence pour expliquer leur arrivée dans une même ligne.",
        "left": "Adresse demandée", "right": "Mots voisins",
    },
    "cpu-024-cycle-instruction": {
        "heading": "Cycle d'instruction", "caption": "Lire → décoder → exécuter → écrire",
        "description": "Le modèle suit la récupération, le décodage, l'exécution et l'écriture; un détour mémoire dépend de l'instruction.",
        "triggers": ["cycle d'instruction", "boucle de traitement d'une instruction", "fetch et exécution"],
        "animation": "Les cinq stations s'allument à tour de rôle pour distinguer les phases; le trajet en pointillés signale l'accès mémoire facultatif.",
        "left": "Étapes nécessaires", "right": "Mémoire éventuelle",
    },
}

# True isometric projection: the two horizontal world axes project at +30° and
# -30°; vertical edges remain vertical. Every marked face is checked by validator.
def iso_face(s: Scene, pts, fill: str, stroke: str = WHITE, width: float = 1.0, extra: str = "") -> None:
    points = " ".join(f"{x:.2f},{y:.2f}" for x, y in pts)
    s.parts.append(f'<polygon data-iso-face="true" points="{points}" fill="{fill}" stroke="{stroke}" stroke-width="{width:g}" {extra}/>')


def iso_block(s: Scene, x: float, y: float, w: float, h: float, d: float, accent: str = CYAN,
              front: str = "#155366", top: str = "#56bac2", side: str = "#092631") -> None:
    ux, uy = w * math.cos(math.radians(30)), w * math.sin(math.radians(30))
    vx, vy = d * math.cos(math.radians(30)), -d * math.sin(math.radians(30))
    a = (x, y); b = (x + ux, y + uy); c = (b[0] + vx, b[1] + vy); e = (x + vx, y + vy)
    A = (a[0], a[1] - h); B = (b[0], b[1] - h); C = (c[0], c[1] - h); D = (e[0], e[1] - h)
    iso_face(s, [A, B, C, D], top, WHITE, 1.1)
    iso_face(s, [B, b, c, C], side, accent, 1.25)
    iso_face(s, [A, B, b, a], front, accent, 1.35)


def face_panel(s: Scene, x: float, y: float, w: float, h: float, color: str, inset: float = 5) -> None:
    # A front-face inset shares the block's +30° and vertical axes.
    ux, uy = w * math.cos(math.radians(30)), w * math.sin(math.radians(30))
    left = x + inset * math.cos(math.radians(30)); base_y = y - inset
    width = max(5, w - 2 * inset)
    rx, ry = width * math.cos(math.radians(30)), width * math.sin(math.radians(30))
    iso_face(s, [(left, base_y), (left + rx, base_y + ry), (left + rx, base_y + ry - h), (left, base_y - h)], "#0b2935", color, .9)
    s.line(left + 4, base_y - h * .53, left + rx - 4, base_y + ry - h * .53, color, 1.5)


def group(s: Scene, css: str, draw) -> None:
    temp = Scene(); draw(temp)
    s.parts.append(f'<g class="atlas-motion {css}">{temp.render()}</g>')


def route(s: Scene, points, color: str, width: float = 2.1, dash: str | None = None) -> None:
    d = f'M {points[0][0]:g} {points[0][1]:g} ' + ' '.join(f'L {x:g} {y:g}' for x,y in points[1:])
    da = f' stroke-dasharray="{dash}"' if dash else ''
    s.parts.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width:g}" stroke-linecap="round" stroke-linejoin="round"{da}/>')


def draw_048(s: Scene) -> None:
    # Three-dimensional cause selector and distinct instruction/external source blocks.
    iso_block(s, 52, 162, 48, 28, 17, BLUE)
    face_panel(s, 52, 162, 48, 28, BLUE, 5)
    iso_block(s, 58, 114, 38, 20, 14, PINK, front="#4b203b", top="#cf5a9a")
    face_panel(s, 58, 114, 38, 20, PINK, 4)
    iso_block(s, 178, 187, 95, 72, 28, CYAN, front="#113d49", top="#47a8b2")
    face_panel(s, 178, 187, 95, 72, GOLD, 9)
    # A hinged isometric vane changes the selected cause before it enters the handler.
    group(s, "route", lambda t: iso_block(t, 207, 164, 37, 22, 12, PINK, front="#642348", top="#ff78bd"))
    iso_block(s, 339, 163, 57, 39, 20, GREEN, front="#10463f", top="#56b99d")
    face_panel(s, 339, 163, 57, 39, GREEN, 6)
    route(s, [(104,151),(129,151),(157,120),(178,120)], BLUE)
    route(s, [(101,104),(132,104),(157,138),(178,138)], PINK, dash="4 4")
    route(s, [(273,139),(300,139),(318,153),(339,153)], GOLD)
    s.circle(158, 120, 3.2, BLUE, WHITE, .6); s.circle(158, 138, 3.2, PINK, WHITE, .6)


def draw_049(s: Scene) -> None:
    # One indivisible update on the left; a separate stepped ordering gate on the right.
    iso_block(s, 63, 180, 56, 39, 23, BLUE, front="#123c53", top="#4b91d4")
    face_panel(s, 63, 180, 56, 39, BLUE, 7)
    iso_block(s, 145, 184, 44, 34, 21, CYAN, front="#12444d", top="#51c2c2")
    face_panel(s, 145, 184, 44, 34, CYAN, 6)
    iso_block(s, 232, 177, 49, 44, 22, GOLD, front="#5c482b", top="#ffc36b")
    face_panel(s, 232, 177, 49, 44, GOLD, 7)
    iso_block(s, 319, 193, 45, 56, 21, PINK, front="#3e2940", top="#c05d9e")
    face_panel(s, 319, 193, 45, 56, PINK, 6)
    # Three ordered accesses wait beyond the raised barrier and cross one at a time.
    for i, color in enumerate((BLUE, CYAN, GREEN), start=1):
        x, y = 357 + (i - 1) * 17, 123 + (i - 1) * 10
        group(s, f"ordered order-{i}", lambda t,x=x,y=y,color=color: iso_block(t,x,y,14,10,7,color,front="#123744",top=color))
    route(s, [(119,161),(145,161)], BLUE, 2.3)
    route(s, [(189,162),(210,162),(232,151)], CYAN, 2.3)
    route(s, [(281,153),(301,153),(319,166)], GOLD, 2.3)
    group(s, "commit", lambda t: iso_block(t, 241, 166, 24, 19, 12, WHITE, front="#ffc36b", top="#ffe2a6"))


def draw_023(s: Scene) -> None:
    # A single 32-bit instruction word is physically segmented into unequal isometric fields.
    # Proportional field lengths for RISC-V R-type: 7, 5, 3, 5, 5, 7 bits.
    widths = [48, 34, 20, 34, 34, 48]
    colors = [GOLD, BLUE, GREEN, PINK, CYAN, BLUE]
    x, y = 64.0, 124.0
    for i, (w, color) in enumerate(zip(widths, colors)):
        def part(t, x=x, y=y, w=w, color=color):
            iso_block(t, x, y, w, 32, 12, color, front="#102e3c", top="#276b77")
            face_panel(t, x, y, w, 32, color, 3)
        group(s, f"fields field-{i}", part)
        x += w * math.cos(math.radians(30))
        y += w * math.sin(math.radians(30))


def draw_036(s: Scene) -> None:
    # Seven cache words share one oblique isometric axis; the requested word is highlighted.
    x, y = 63.0, 136.0
    for i in range(7):
        w = 27.0
        xx = x + i * w * math.cos(math.radians(30))
        yy = y + i * w * math.sin(math.radians(30))
        color = GOLD if i == 3 else (CYAN if i % 2 else BLUE)
        front = "#604a29" if i == 3 else "#123744"
        top = "#ffc36b" if i == 3 else "#1c5562"
        def word_block(t, xx=xx, yy=yy, w=w, color=color, front=front, top=top):
            iso_block(t, xx, yy, w, 37 if i == 3 else 32, 14, color, front=front, top=top)
            face_panel(t, xx, yy, w, 37 if i == 3 else 32, color, 4)
        if i == 3:
            word_block(s)
        else:
            group(s, f"word word-{i}", word_block)
    # Vertical request marker points to the selected word; neighbors are physically contiguous.
    selected_x = x + 3 * 27.0 * math.cos(math.radians(30))
    selected_y = y + 3 * 27.0 * math.sin(math.radians(30))
    route(s, [(selected_x + 14, selected_y - 34), (selected_x + 14, 101)], GOLD, 2)
    s.circle(selected_x + 14, 99, 4, GOLD, WHITE, .7)


def draw_024(s: Scene) -> None:
    # Five raised isometric stations circle a processor hub; memory is a conditional detour.
    stations = [
        (76, 153, 37, 24, BLUE), (157, 119, 37, 24, CYAN),
        (250, 132, 39, 25, GOLD), (278, 190, 37, 24, PINK),
        (151, 204, 37, 24, GREEN),
    ]
    for i, (x,y,w,h,color) in enumerate(stations):
        group(s, f"phase phase-{('fetch','decode','execute','memory','write')[i]}",
              lambda t,x=x,y=y,w=w,h=h,color=color: (iso_block(t,x,y,w,h,14,color),face_panel(t,x,y,w,h,color,5)))
    # Larger central core silhouette, deliberately distinct from the five perimeter stations.
    iso_block(s, 185, 180, 71, 34, 22, CYAN, front="#0d3a48", top="#3994a2")
    face_panel(s, 185, 180, 71, 34, CYAN, 8)
    # The normal instruction route loops around the hub; memory branches off and returns.
    route(s, [(107,147),(128,135),(157,135)], BLUE, 1.8)
    route(s, [(194,114),(222,98),(250,115)], CYAN, 1.8)
    route(s, [(289,151),(316,167),(311,181)], GOLD, 1.8)
    route(s, [(279,202),(253,218),(225,203)], PINK, 1.8, "4 4")
    route(s, [(151,196),(127,181),(113,166)], GREEN, 1.8)
    # Directional dots reveal the loop direction without another box-flowchart.
    for x,y,color in ((136,131,CYAN),(231,98,GOLD),(322,172,PINK),(132,185,GREEN)):
        s.circle(x,y,3,color,WHITE,.6)


DRAW = {
    # Work the strongest similarity pairs first. This is the complete first lot of five.
    "cpu-048-interruptions-exceptions-traps": draw_048,
    "cpu-049-atomiques-barrieres-memoire": draw_049,
    "cpu-023-format-instruction-binaire": draw_023,
    "cpu-036-ligne-cache-localite": draw_036,
    "cpu-024-cycle-instruction": draw_024,
}

ANIMATION = {key: value["animation"] for key, value in META.items()}


def make_svg(ident: str, meta: dict, scene: Scene) -> str:
    heading, caption = META[ident]["heading"], META[ident]["caption"]
    actor, keyframe, css = MOTION[ident]
    style = f'<style>.atlas-motion{{animation:{keyframe} 3s ease-in-out infinite}} {css} .atlas-motion-off .atlas-motion{{animation:none!important}}</style>'
    labels = [
        f'<text x="240" y="43" font-family="Arial, Helvetica, sans-serif" font-size="16" font-weight="700" text-anchor="middle" fill="{WHITE}" stroke="{INK}" stroke-width="2" paint-order="stroke">{escape(heading)}</text>',
        f'<text x="240" y="73" font-family="Arial, Helvetica, sans-serif" font-size="16" font-weight="700" text-anchor="middle" fill="{GREEN}" stroke="{INK}" stroke-width="2" paint-order="stroke">{escape(caption)}</text>',
        f'<text x="145" y="267" font-family="Arial, Helvetica, sans-serif" font-size="16" font-weight="700" text-anchor="middle" fill="{BLUE}" stroke="{INK}" stroke-width="2" paint-order="stroke">{escape(META[ident]["left"])}</text>',
        f'<text x="335" y="267" font-family="Arial, Helvetica, sans-serif" font-size="16" font-weight="700" text-anchor="middle" fill="{GOLD}" stroke="{INK}" stroke-width="2" paint-order="stroke">{escape(META[ident]["right"])}</text>',
    ]
    subject = meta["title_fr"]
    number = ident.split("-")[1]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 300" preserveAspectRatio="xMidYMid meet" data-safe-margin="8%" data-isometric-scene="true" data-isometric-tolerance-deg="3">
<title>{escape(subject)}</title><desc>{escape(meta["description_fr"])}</desc>{defs()}{style}
<ellipse cx="240" cy="236" rx="126" ry="4" fill="#01080d" opacity=".25"/>
<g data-safe-bounds="42 32 396 234">{scene.render()}</g>{''.join(labels)}</svg>'''


def main() -> None:
    manifest = json.loads((DOMAIN / "manifest.json").read_text(encoding="utf-8"))
    entries = {Path(item["metadata"]).stem: item for item in manifest["holograms"]}
    for ident, draw in DRAW.items():
        entry = entries[ident]
        meta_path = DOMAIN / entry["metadata"]
        meta = json.loads(meta_path.read_text(encoding="utf-8"))
        content = META[ident]
        meta["description_fr"] = content["description"]
        meta["triggers"] = content["triggers"]
        meta["animation_description_fr"] = content["animation"]
        scene = Scene(); draw(scene)
        (DOMAIN / entry["svg"]).write_text(make_svg(ident, meta, scene), encoding="utf-8")
        meta_path.write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("Drew first isometric batch of five: " + ", ".join(DRAW))


if __name__ == "__main__":
    main()
