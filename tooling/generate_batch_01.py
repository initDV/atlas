#!/usr/bin/env python3
"""Generate original isometric processor holograms CPU-003 through CPU-012."""
from __future__ import annotations

import json
import sys
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "domains/001-processeur/holograms"
MANIFEST = ROOT / "domains/001-processeur/manifest.json"
RESEARCH = "../../../docs/reports/DOMAIN-1-RESEARCH-BATCH-01.md"
sys.path.insert(0, str(ROOT / "tooling"))
from generate_pilot import (  # noqa: E402
    BLUE, CYAN, DARK, GOLD, GREEN, INK, PINK, WHITE,
    Scene, defs,
)


SUBJECTS = [
    ("cpu-003-substrat-interposeur", "CPU-003 — Substrat et interposeur", "Substrat, dies de calcul, pont silicium local et liaisons die-à-die; schéma d'un exemple de packaging.", ("Substrat", "Pont local", "Dies reliés"), "substrat interposeur EMIB pont silicium chiplets"),
    ("cpu-004-monolithique-chiplets", "CPU-004 — Die monolithique ou chiplets", "Comparaison d'un die unique et de plusieurs dies reliés dans un package multi-die.", ("Monolithique / chiplets", "Die unique", "Dies reliés"), "monolithique chiplets die package interconnexion"),
    ("cpu-005-contacts-pga-lga", "CPU-005 — Contacts PGA et LGA", "Dessous schématique : les broches sont sur le CPU en PGA; les plages sont sur le CPU en LGA.", ("Contacts CPU", "PGA · broches CPU", "LGA · plages CPU"), "PGA LGA broches plages contacts processeur"),
    ("cpu-006-socket-detrompeur", "CPU-006 — Socket, détrompeur et rétention", "Pose à plat d'un processeur orienté par un repère, puis retenu par la plaque de charge et le levier.", ("Pose sur socket", "Repère d'angle", "Plaque · levier"), "socket detrompeur orientation plaque charge retention"),
    ("cpu-007-wafer-dies-rendement", "CPU-007 — Du wafer aux dies testés", "Une galette de silicium est découpée en dies; certains sont testés puis classés ou écartés.", ("Wafer et rendement", "Wafer → dies", "Test · tri"), "wafer dies découpe rendement test défauts"),
    ("cpu-008-noeud-procede", "CPU-008 — Nœud de procédé et nanomètres", "Un nom de génération ne correspond pas à une unique dimension physique du transistor.", ("Nœud procédé", "Nom de nœud", "Mesures variées"), "noeud technologie nanometres transistor dimensions"),
    ("cpu-009-binning", "CPU-009 — Tri et binning des puces", "Tests de dies fonctionnels mesurant des caractéristiques électriques et les fonctions disponibles.", ("Tri des puces", "Tests électriques", "Fréquence · fonctions"), "binning tri fréquence tension puissance cores"),
    ("cpu-010-histoire-moore", "CPU-010 — Histoire et loi de Moore", "Tendance historique du nombre de composants intégrés et ralentissement de la croissance, sans loi physique garantie.", ("Loi de Moore", "Tendance passée", "Pas une loi"), "histoire processeur Moore tendance intégration"),
    ("cpu-011-cmos-porte-logique", "CPU-011 — Transistors CMOS et porte logique", "Un inverseur associe un pMOS de tirage vers VDD et un nMOS de tirage vers la masse.", ("Porte CMOS", "pMOS · VDD", "nMOS · masse"), "transistor CMOS inverseur pMOS nMOS logique"),
    ("cpu-012-topologie-package-coeurs", "CPU-012 — Package, cœurs et processeurs logiques", "Exemple schématique : un package contient des cœurs physiques; le SMT expose plusieurs threads matériels/logiques par cœur.", ("Topologie CPU", "Package · 3 cœurs", "Threads logiques"), "package coeur physique thread SMT processeur logique"),
]


def label(text: str, x: int, y: int, color: str) -> str:
    return (f'<text x="{x}" y="{y}" font-family="Arial, Helvetica, sans-serif" '
            f'font-size="16" font-weight="700" text-anchor="middle" fill="{color}" '
            f'stroke="{INK}" stroke-width="2" paint-order="stroke">{escape(text)}</text>')


def doc(title: str, desc: str, labels: tuple[str, str, str], scene: Scene) -> str:
    notes = "\n".join((label(labels[0], 240, 43, WHITE), label(labels[1], 145, 267, BLUE), label(labels[2], 335, 267, GOLD)))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 300" preserveAspectRatio="xMidYMid meet" data-safe-margin="8%">
<title>{escape(title)}</title><desc>{escape(desc)}</desc>{defs()}
<ellipse cx="240" cy="236" rx="150" ry="5" fill="#01080d" opacity=".34"/>
<g class="atlas-motion parallax" data-safe-bounds="42 32 396 234">{scene.render()}</g>
{notes}</svg>'''


def base_plate(s: Scene, x: float, y: float, w: float, h: float, depth: float, accent: str = CYAN) -> None:
    s.cube(x, y, w, h, depth, accent)


def pga_surface(s: Scene, x: float, y: float, w: float, h: float, cols: int, rows: int, color: str) -> None:
    s.polygon([(x, y), (x+w, y), (x+w+12, y-8), (x+12, y-8)], "#153e4b", color, 1.5)
    for r in range(rows):
        for c in range(cols):
            px=x+9+c*(w-18)/max(1,cols-1); py=y-5-r*max(4,h/rows)
            s.line(px,py,px+2,py+8,GOLD,1.4,.95)
            s.circle(px+1,py,1.3,"#ffe3a0",WHITE,.3,.9)


def die(s: Scene, x: float, y: float, w: float, h: float, accent: str = CYAN) -> None:
    s.cube(x,y,w,h,14,accent)
    s.rect(x+8,y-h+7,w-16,h*.28,"#0b3440",WHITE,.8,2,.9)
    for k in range(3):
        s.path([(x+14+k*12,y-h+12),(x+20+k*12,y-h+12)],accent,1.2,opacity=.8)


def substrate_interposer() -> Scene:
    s=Scene(); base_plate(s,86,218,306,36,38,BLUE)
    die(s,125,177,111,28,BLUE); die(s,250,177,96,28,PINK)
    # A compact bridge spans only the neighboring die edges, unlike a full interposer.
    s.cube(226,177,27,8,12,GOLD)
    for i in range(5):
        x=226+i*5
        s.path([(x,168),(x,160),(x+4,156),(x+4,150)],GOLD,1.1,opacity=.95)
    s.trace([(174,153),(204,153),(226,153)],BLUE,2)
    s.trace([(254,153),(282,153),(307,153)],PINK,2)
    for i in range(10): s.rect(111+i*26,220,9,5,GOLD,"#ffe4a6",.4,1)
    return s


def monolithic_chiplets() -> Scene:
    s=Scene();base_plate(s,49,219,161,23,24,BLUE);base_plate(s,267,219,161,23,24,PINK)
    die(s,79,188,105,29,BLUE)
    for i,(x,c) in enumerate(((287,BLUE),(338,CYAN),(389,PINK))): die(s,x,188,37,29,c)
    s.trace([(185,170),(228,170),(253,170),(287,170)],GOLD,2.3)
    s.trace([(325,170),(338,170)],CYAN,1.8);s.trace([(376,170),(389,170)],PINK,1.8)
    # Die outlines and a shared heat spreader make the contrasting scales legible.
    s.path([(67,148),(198,148),(208,142),(77,142),(67,148)],WHITE,1.2,opacity=.65)
    s.path([(279,148),(421,148),(431,142),(289,142),(279,148)],WHITE,1.2,opacity=.65)
    for i in range(7): s.line(83+i*15,153,83+i*15,161,BLUE,1,.72)
    return s


def contact_comparison() -> Scene:
    s=Scene();base_plate(s,61,224,162,16,20,BLUE);base_plate(s,257,224,162,16,20,GOLD)
    s.polygon([(77,186),(205,186),(221,176),(93,176)],"#2b7a82",WHITE,1.2)
    s.polygon([(274,186),(401,186),(417,176),(290,176)],"#2b7a82",WHITE,1.2)
    # PGA pins descend from CPU; LGA pads stay flat on the CPU over socket contacts.
    for r in range(3):
        for c in range(6):
            x=92+c*20;y=187+r*8
            s.line(x,y,x+2,y+19,GOLD,1.8,.98)
            s.circle(x+2,y+20,1.7,"#ffe2a0",WHITE,.4)
    for r in range(3):
        for c in range(6):
            x=291+c*19;y=181+r*9
            s.rect(x,y,8,4,"#f7bf69",WHITE,.5,1)
            if r<2: s.circle(x+4,y+12,2.3,CYAN,WHITE,.5,.9)
    return s


def socket_scene() -> Scene:
    s=Scene();base_plate(s,104,220,274,30,36,BLUE)
    s.rect(131,143,218,41,"#0a2a36",CYAN,2,8)
    for r in range(4):
        for c in range(12):
            s.circle(145+c*16,151+r*7,1.7,"#eab85e",WHITE,.35,.9)
    # Floating, aligned CPU is shown just before seating; one corner is keyed.
    s.polygon([(167,119),(300,119),(323,105),(190,105)],"#56bac2",WHITE,1.3)
    s.polygon([(167,119),(300,119),(300,143),(167,143)],"#155366",CYAN,1.4)
    s.polygon([(300,119),(323,105),(323,129),(300,143)],"#092631",CYAN,1.2)
    s.polygon([(167,119),(180,119),(180,132),(167,132)],"#0a2631",GOLD,1.2)
    s.path([(335,143),(357,143),(376,125),(376,99)],GOLD,3)
    s.circle(376,99,4,GOLD,WHITE,.7)
    s.trace([(178,98),(178,108),(182,115)],GOLD,2.2)
    s.trace([(191,108),(229,108),(245,95)],CYAN,2)
    s.path([(118,187),(122,195),(131,195)],BLUE,2,"4 5",.8,True)
    return s


def wafer_scene() -> Scene:
    s=Scene()
    # Wafer face with a visible sawn edge and regular die grid.
    s.ellipse(144,167,91,54,"#0d4050",BLUE,2,.98)
    s.ellipse(144,159,91,54,"#195d6c",WHITE,1.5,.98)
    for xx in range(-5,6):
        x=144+xx*17
        if abs(xx)<5:s.line(x,115,x,204,"#62cbd1",.8,.66)
    for yy in (-4,-3,-2,-1,0,1,2,3,4):
        y=159+yy*10
        s.path([(61,y),(225,y)],"#62cbd1",.7,opacity=.64)
    # Some rectangular dies have separated after dicing; one marked die is rejected.
    for r in range(3):
        for c in range(4):
            x=270+c*37;y=107+r*39
            col=PINK if (r,c)==(1,2) else (CYAN,BLUE,GREEN)[(r+c)%3]
            s.cube(x,y+23,27,18,10,col)
            if (r,c)==(1,2): s.path([(x+6,y+5),(x+21,y+19)],PINK,2.2);s.path([(x+21,y+5),(x+6,y+19)],PINK,2.2)
    s.trace([(234,161),(252,161),(269,142)],GOLD,2.2)
    s.rect(82,217,121,6,"#071922","none",0,2,.8)
    return s


def node_scene() -> Scene:
    s=Scene();base_plate(s,69,215,150,18,22,BLUE);base_plate(s,259,215,150,18,22,GOLD)
    # Planar transistor illustration on the left, FinFET on the right.
    s.rect(93,157,102,14,"#257a84",CYAN,1.1,3)
    s.rect(128,132,32,24,"#bbdfe0",WHITE,1.1,3)
    s.path([(111,153),(111,143),(125,143)],BLUE,2);s.path([(179,153),(179,143),(163,143)],BLUE,2)
    s.rect(281,157,105,14,"#257a84",CYAN,1.1,3)
    for i in range(3):s.rect(309+i*14,132,7,25,(CYAN,BLUE,GREEN)[i],WHITE,.8,1)
    s.path([(298,129),(396,129)],GOLD,1.5,"3 4",.8)
    # Multiple rulers emphasize that node branding does not name one gate length.
    s.line(99,117,193,117,GOLD,1.4);s.line(99,113,99,121,GOLD,1.4);s.line(193,113,193,121,GOLD,1.4)
    s.line(285,109,380,109,PINK,1.4);s.line(285,105,285,113,PINK,1.4);s.line(380,105,380,113,PINK,1.4)
    s.line(297,116,365,116,CYAN,1.2);s.line(297,112,297,120,CYAN,1.2);s.line(365,112,365,120,CYAN,1.2)
    s.trace([(144,107),(144,98),(287,98),(287,107)],WHITE,1.7)
    return s


def binning_scene() -> Scene:
    s=Scene();base_plate(s,51,218,138,26,26,BLUE)
    # Wafer pieces enter an electrical test head.
    for r in range(3):
        for c in range(4):
            x=67+c*24;y=160+r*14
            s.rect(x,y,16,10,"#165260",(BLUE,CYAN,GOLD)[(r+c)%3],.8,1)
    s.rect(215,107,69,63,"#0d303c",GOLD,1.7,7)
    for i in range(5): s.line(225+i*12,81,225+i*12,106,GOLD,1.3,.9)
    s.path([(222,81),(278,81),(284,88)],WHITE,1.4)
    for i,col in enumerate((GREEN,BLUE,PINK)):
        x=307+i*39
        s.cube(x,218,37,34,22,col)
        s.rect(x+8,163,22,27,"#0b2a36",col,1.2,3)
        for k in range(3-i): s.rect(x+11+k*6,169,4,14,col,"none",0,1)
        s.trace([(284,139),(302,139),(x+16,152)],col,1.7)
    s.circle(249,123,8,"none",GOLD,1.5);s.circle(249,123,2.2,GOLD,"none",0)
    return s


def moore_scene() -> Scene:
    s=Scene();base_plate(s,56,219,362,17,20,BLUE)
    xs=(72,145,218,291,364);cols=(BLUE,CYAN,GOLD,PINK,GREEN)
    densities=(4,9,16,24,27)
    for i,x in enumerate(xs):
        s.cube(x,205,43,36,16,cols[i])
        for k in range(densities[i]):
            row=k//6; col=k%6
            s.circle(x+7+col*6,190+row*6,1.7,cols[i],WHITE,.35,.95)
    # Historical trend bends over; no numeric promises or false physical law.
    pts=[(73,164),(117,151),(159,135),(205,119),(252,109),(302,103),(353,101),(406,100)]
    s.path(pts,GOLD,3,opacity=.95)
    for x,y in pts:s.circle(x,y,2.4,GOLD,WHITE,.5,.9)
    s.path([(67,177),(420,177)],"#6f9ca4",1.1,"4 6",.5)
    s.path([(73,171),(73,95)],"#6f9ca4",1.1,"4 6",.5)
    return s


def cmos_scene() -> Scene:
    s=Scene();base_plate(s,120,225,243,24,28,CYAN)
    # Complementary devices in one inverter: upper pull-up, lower pull-down.
    s.cube(202,152,77,18,18,PINK)
    s.cube(202,207,77,18,18,BLUE)
    s.rect(216,132,49,19,"#0e3440",PINK,1.3,4)
    s.rect(216,188,49,19,"#0e3440",BLUE,1.3,4)
    # Shared input drives both gates; output is joined at the midpoint.
    s.path([(115,168),(171,168),(190,168),(216,141)],WHITE,2.4)
    s.path([(190,168),(216,197)],WHITE,2.4)
    s.path([(279,141),(298,141),(298,178),(320,178)],GOLD,2.5)
    s.path([(279,197),(298,197),(298,178)],GOLD,2.5)
    s.path([(241,119),(241,105),(302,105)],PINK,2.4)
    s.path([(241,215),(241,230),(302,230)],BLUE,2.4)
    s.circle(298,178,4,GOLD,WHITE,.6)
    s.path([(303,105),(303,98)],PINK,2);s.path([(303,230),(303,237)],BLUE,2)
    s.trace([(112,168),(98,168),(88,158)],CYAN,2.2)
    s.trace([(320,178),(350,178),(364,167)],GOLD,2.3)
    # State glow alternates without claiming analog voltage values.
    s.circle(298,178,7,"none",GOLD,1.3,.9,"atlas-motion")
    return s


def topology_scene() -> Scene:
    s=Scene();base_plate(s,113,190,252,33,34,BLUE)
    core_x=(143,217,291)
    for i,x in enumerate(core_x):
        col=(CYAN,GOLD,PINK)[i]
        s.cube(x,157,52,43,20,col)
        s.rect(x+7,123,38,23,"#0c2b37",col,1.2,4)
        s.rect(x+11,128,13,12,col,"none",0,2,.9)
        s.rect(x+28,128,13,12,col,"none",0,2,.62)
        # Two hardware-thread lanes emerge from one physical core.
        s.line(x+14,121,x+14,106,col,1.7,.95)
        s.line(x+35,121,x+35,106,col,1.7,.72)
    thread_boxes=(134,171,208,245,282,319)
    for i,x in enumerate(thread_boxes):
        col=(BLUE,CYAN,GOLD,PINK,GREEN,BLUE)[i]
        s.rect(x,72,34,22,"#0a2632",col,1.2,4)
        for j in range(3):s.rect(x+6+j*8,79,5,8,col,"none",0,1,.9 if j==i%3 else .45)
    for idx,x in enumerate(core_x):
        n1,n2=thread_boxes[2*idx:2*idx+2]
        col=(CYAN,GOLD,PINK)[idx]
        s.trace([(x+14,105),(x+14,98),(n1+17,98),(n1+17,94)],col,1.7)
        s.trace([(x+35,105),(x+35,101),(n2+17,101),(n2+17,94)],col,1.7)
    return s


BUILDERS = [substrate_interposer, monolithic_chiplets, contact_comparison, socket_scene,
            wafer_scene, node_scene, binning_scene, moore_scene, cmos_scene, topology_scene]


def main() -> None:
    manifest=json.loads(MANIFEST.read_text(encoding="utf-8"))
    entries=list(manifest["holograms"])
    known={Path(item["metadata"]).stem for item in entries}
    for (ident,title,description,labels,triggers),build in zip(SUBJECTS,BUILDERS,strict=True):
        svg_path=OUT/f"{ident}.svg";meta_path=OUT/f"{ident}.json"
        svg_path.write_text(doc(title,description,labels,build()),encoding="utf-8")
        metadata={"id":ident,"title_fr":title,"domain_id":"processor","description_fr":description,
                  "triggers":[triggers],"svg":f"holograms/{ident}.svg","research_report":RESEARCH}
        meta_path.write_text(json.dumps(metadata,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
        if meta_path.stem not in known:
            entries.append({"metadata":f"holograms/{ident}.json","svg":f"holograms/{ident}.svg"})
            known.add(meta_path.stem)
    manifest["holograms"]=entries
    manifest["version"]="0.5.0"
    manifest["research_batches"]=["../../docs/reports/DOMAIN-1-RESEARCH-BATCH-01.md"]
    MANIFEST.write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(f"Generated CPU-003 through CPU-012: {len(SUBJECTS)} original isometric drawings")


if __name__=="__main__":main()
