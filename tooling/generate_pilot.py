#!/usr/bin/env python3
"""Generate Atlas's labelled, detailed 16-visual processor pilot deterministically."""
from __future__ import annotations

import json
import math
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "domains" / "001-processeur" / "holograms"

CYAN = "#55e7ec"
BLUE = "#69a7ff"
GOLD = "#ffc36b"
PINK = "#ff78bd"
GREEN = "#88efbd"
WHITE = "#e8fcff"
INK = "#06141d"
DARK = "#0a2632"
BOARD = "#102f3a"
COPPER = "#d69b50"


class Scene:
    def __init__(self) -> None:
        self.parts: list[str] = []

    def raw(self, markup: str) -> None:
        self.parts.append(markup)

    def label(self, x: float, y: float, text: str, size: float = 17, color: str = WHITE, anchor: str = "middle") -> None:
        self.parts.append(
            f'<text x="{x:g}" y="{y:g}" font-family="Arial, Helvetica, sans-serif" '
            f'font-size="{size:g}" font-weight="700" text-anchor="{anchor}" '
            f'fill="{color}" stroke="{INK}" stroke-width="2.8" stroke-linejoin="round" '
            f'paint-order="stroke">{escape(text)}</text>'
        )

    def polygon(self, points: list[tuple[float, float]], fill: str, stroke: str = CYAN,
                width: float = 1.4, opacity: float = 1.0) -> None:
        points_text = " ".join(f"{x:g},{y:g}" for x, y in points)
        self.parts.append(f'<polygon points="{points_text}" fill="{fill}" stroke="{stroke}" stroke-width="{width:g}" opacity="{opacity:g}"/>')

    def path(self, points: list[tuple[float, float]], stroke: str = CYAN, width: float = 2,
             dash: str | None = None, opacity: float = 1, motion: bool = False,
             fill: str = "none", extra_class: str = "") -> None:
        if not points:
            return
        d = f"M {points[0][0]:g} {points[0][1]:g} " + " ".join(f"L {x:g} {y:g}" for x, y in points[1:])
        dash_attr = f' stroke-dasharray="{dash}"' if dash else ""
        classes = " ".join(x for x in ("atlas-motion" if motion else "", extra_class) if x)
        cls = f' class="{classes}"' if classes else ""
        self.parts.append(f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{width:g}" stroke-linecap="round" stroke-linejoin="round" opacity="{opacity:g}"{dash_attr}{cls}/>')

    def line(self, x1: float, y1: float, x2: float, y2: float, stroke: str = CYAN,
             width: float = 1.5, opacity: float = 1, dash: str | None = None,
             motion: bool = False) -> None:
        dash_attr = f' stroke-dasharray="{dash}"' if dash else ""
        cls = ' class="atlas-motion"' if motion else ""
        self.parts.append(f'<line x1="{x1:g}" y1="{y1:g}" x2="{x2:g}" y2="{y2:g}" stroke="{stroke}" stroke-width="{width:g}" stroke-linecap="round" opacity="{opacity:g}"{dash_attr}{cls}/>')

    def rect(self, x: float, y: float, w: float, h: float, fill: str = "none",
             stroke: str = CYAN, width: float = 1.2, rx: float = 0,
             opacity: float = 1, cls: str = "") -> None:
        class_attr = f' class="{cls}"' if cls else ""
        self.parts.append(f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{rx:g}" fill="{fill}" stroke="{stroke}" stroke-width="{width:g}" opacity="{opacity:g}"{class_attr}/>')

    def circle(self, cx: float, cy: float, r: float, fill: str = CYAN,
               stroke: str = WHITE, width: float = 1, opacity: float = 1,
               cls: str = "") -> None:
        class_attr = f' class="{cls}"' if cls else ""
        self.parts.append(f'<circle cx="{cx:g}" cy="{cy:g}" r="{r:g}" fill="{fill}" stroke="{stroke}" stroke-width="{width:g}" opacity="{opacity:g}"{class_attr}/>')

    def ellipse(self, cx: float, cy: float, rx: float, ry: float,
                fill: str = "none", stroke: str = CYAN, width: float = 1.5,
                opacity: float = 1) -> None:
        self.parts.append(f'<ellipse cx="{cx:g}" cy="{cy:g}" rx="{rx:g}" ry="{ry:g}" fill="{fill}" stroke="{stroke}" stroke-width="{width:g}" opacity="{opacity:g}"/>')

    def trace(self, points: list[tuple[float, float]], color: str = CYAN,
              width: float = 2.5, delay: float = 0) -> None:
        self.path(points, color, width, "8 8", .96, True)
        self.circle(*points[0], 3.2, color, WHITE, .6, .95)
        self.circle(*points[-1], 3.2, color, WHITE, .6, .95)

    def cube(self, x: float, y: float, w: float, h: float, depth: float,
             accent: str = CYAN, perspective: bool = False,
             vanishing: tuple[float, float] = (240, 42), scale: float = 1) -> None:
        """Shaded volume; x,y is the lower-left front corner."""
        w *= scale; h *= scale; depth *= scale
        if perspective:
            vx, vy = vanishing
            strength = min(.24, depth / 170)
            def back(px: float, py: float) -> tuple[float, float]:
                return (px + (vx - px) * strength, py + (vy - py) * strength)
            tl, tr = (x, y-h), (x+w, y-h)
            blt, brt = back(*tl), back(*tr)
            lb, rb = (x, y), (x+w, y)
            blb, brb = back(*lb), back(*rb)
            self.polygon([tl,tr,brt,blt], "#258c99", accent, 1.5)
            self.polygon([tr,rb,brb,brt], "#092d3a", accent, 1.5)
            self.polygon([tl,tr,rb,lb], "#104657", accent, 1.8)
        else:
            dx, dy = depth*.48, depth*.28
            tl, tr = (x,y-h), (x+w,y-h)
            blt, brt = (x+dx,y-h-dy), (x+w+dx,y-h-dy)
            lb, rb = (x,y), (x+w,y)
            blb, brb = (x+dx,y-dy), (x+w+dx,y-dy)
            self.polygon([tl,tr,brt,blt], "#258c99", accent, 1.5)
            self.polygon([tr,rb,brb,brt], "#092d3a", accent, 1.5)
            self.polygon([tl,tr,rb,lb], "#104657", accent, 1.8)
        # A recognizable front-facing vent and status LED.
        self.rect(x+w*.16,y-h*.62,w*.48,max(4,h*.10),accent,accent,.4,rx=2,opacity=.8)
        self.circle(x+w*.83,y-h*.35,max(2,min(4,w*.05)),GOLD,WHITE,.6,.95)

    def render(self) -> str:
        return "\n".join(self.parts)


def package(s: Scene, cx: float, cy: float, size: float, accent: str = CYAN,
            contacts: bool = True, fins: bool = False, perspective: bool = False) -> None:
    """Square CPU package with silicon die, bevel, socket contacts and optional cooler."""
    x0,x1=cx-size/2,cx+size/2
    top_y,bottom_y=cy-size*.50,cy-size*.27
    dx,dy=size*.18,size*.11
    ft_l,ft_r=(x0,top_y),(x1,top_y)
    bk_r,bk_l=(x1+dx,top_y-dy),(x0+dx,top_y-dy)
    fb_l,fb_r=(x0,bottom_y),(x1,bottom_y)
    bb_r,bb_l=(x1+dx,bottom_y-dy),(x0+dx,bottom_y-dy)
    if perspective:
        vx,vy=240,34
        factor=.12
        def project(point: tuple[float,float]) -> tuple[float,float]:
            return point[0]+(vx-point[0])*factor,point[1]+(vy-point[1])*factor
        bk_r,bk_l=project(ft_r),project(ft_l)
        bb_r,bb_l=project(fb_r),project(fb_l)
    s.polygon([fb_l,fb_r,bb_r,bb_l],"#0a2731",accent,1.8)
    s.polygon([ft_r,bk_r,bb_r,fb_r],"#08202b",accent,1.7)
    s.polygon([ft_l,ft_r,fb_r,fb_l],"#134956",accent,1.8)
    s.polygon([ft_l,ft_r,bk_r,bk_l],"#2b7783",WHITE,1.5)
    inset=size*.22
    a,b=x0+inset,x1-inset
    yf=top_y-size*.05
    ddx,ddy=size*.10,size*.06
    s.polygon([(a,yf),(b,yf),(b+ddx,yf-ddy),(a+ddx,yf-ddy)],"url(#die)",WHITE,1.4)
    s.polygon([(a,yf),(b,yf),(b,yf+size*.12),(a,yf+size*.12)],"#0c5260",accent,1.1)
    # Bond pads and traces on the die face.
    for i in range(4):
        px=a+size*(.09+i*.14)
        s.line(px,yf-size*.015,px+ddx*.5,yf-ddy-size*.015,WHITE,1,.75)
    if contacts:
        for i in range(9):
            px=x0+size*(.045+i*.112)
            s.rect(px,bottom_y-size*.055,size*.055,size*.04,GOLD,"#ffe3aa",.55,rx=1)
            py=bottom_y-size*(.045+i*.07)
            s.circle(x1+size*.065,py,size*.017,GOLD,"#ffe3aa",.45,.95)
    if fins:
        # Finned cooler, visibly larger than the silicon die below it.
        for i in range(7):
            px=x0+size*(.10+i*.105)
            s.polygon([(px,top_y-size*.13),(px+size*.055,top_y-size*.13),
                       (px+size*.055+dx*.24,top_y-size*.13-dy*.24),
                       (px+dx*.24,top_y-size*.13-dy*.24)],"#8beef2",WHITE,.8,.95)


def dimm(s: Scene, x: float, y: float, w: float = 38, h: float = 118,
         accent: str = BLUE, chips: int = 6) -> None:
    s.polygon([(x,y),(x+w,y),(x+w+8,y-5),(x+8,y-5)],"#1b626b",WHITE,1.2)
    s.polygon([(x+w,y),(x+w,y+h),(x+w+8,y+h-5),(x+w+8,y-5)],"#0a303b",accent,1.1)
    s.rect(x,y,w,h,"#0c3943",accent,1.5,rx=2)
    step=(h-29)/chips
    for i in range(chips):
        yy=y+7+i*step
        s.rect(x+5,yy,w-10,step-3,"#142e3b","#8ce7ed",.9,rx=2)
        s.rect(x+9,yy+3,w-18,3,accent,accent,.4,rx=1,opacity=.85)
        s.circle(x+w-9,yy+step*.48,1.8,GOLD,GOLD,.3,.9)
    for i in range(10):
        px=x+3+i*(w-6)/10
        if w*.42 < px-x < w*.59: continue
        s.rect(px,y+h-8,(w-8)/12,7,GOLD,"#ffe3a3",.45,rx=.5)
    s.rect(x+w*.43,y+h-5,w*.16,5,INK,INK,0)


def gpu_card(s: Scene, x: float, y: float, w: float = 170, h: float = 80) -> None:
    s.rect(x+13,y,w-13,h,"#123c48",PINK,1.8,rx=7)
    s.rect(x,y+4,13,h-7,"#8198a4",WHITE,1,rx=2)
    s.rect(x+5,y+12,4,h-20,"#182c35",GOLD,.7,rx=1)
    for cx in (x+53,x+109):
        s.circle(cx,y+35,25,"#092633","#91f2f3",1.7)
        s.circle(cx,y+35,6,"#1c6471",WHITE,1.1)
        for k in range(6):
            ang=math.radians(k*60)
            ang2=math.radians(k*60+35)
            s.path([(cx+9*math.cos(ang),y+35+9*math.sin(ang)),
                    (cx+20*math.cos(ang2),y+35+20*math.sin(ang2))],CYAN,2)
    for i in range(7): s.line(x+145+i*3,y+13,x+145+i*3,y+61,GOLD,1.1,.82)
    for i in range(12): s.rect(x+23+i*9,y+h-8,5,7,GOLD,"#ffe4a7",.4,rx=.5)


def m2_drive(s: Scene, x: float, y: float, w: float = 140, h: float = 34) -> None:
    s.polygon([(x,y),(x+w-10,y),(x+w,y-5),(x+10,y-5)],"#19616b",CYAN,1.2)
    s.rect(x,y,w-10,h,"#0b3743",CYAN,1.4,rx=3)
    s.circle(x+w-6,y+h/2,4,"none",GOLD,1.5)
    for i in range(3):
        s.rect(x+14+i*28,y+6,20,18,"#15313e",WHITE,.9,rx=2)
        s.line(x+18+i*28,y+10,x+29+i*28,y+10,GOLD,1.2)
    s.rect(x+2,y+h-6,18,6,GOLD,"#ffe3a3",.4)


def defs() -> str:
    return '''<defs>
<linearGradient id="board" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#163d4b"/><stop offset="1" stop-color="#071822"/></linearGradient>
<linearGradient id="die" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#e0ffff"/><stop offset=".45" stop-color="#38d7df"/><stop offset="1" stop-color="#176278"/></linearGradient>
<linearGradient id="metal" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#dcffff"/><stop offset="1" stop-color="#347b87"/></linearGradient>
</defs>
<style>
@keyframes flow { from { stroke-dashoffset: 0; opacity: .30; } 50% { opacity: 1; } to { stroke-dashoffset: -34; opacity: .40; } }
@keyframes bit-travel { 0% { transform: translateX(0); opacity: 0; } 12% { opacity: 1; } 82% { transform: translateX(105px); opacity: 1; } 100% { transform: translateX(126px); opacity: 0; } }
@keyframes result-on { 0%,65% { opacity: .18; } 82%,100% { opacity: 1; } }
.atlas-motion { animation: flow 1.8s linear infinite; }
.atlas-motion.bit { animation: bit-travel 2.1s ease-in-out infinite; transform-box: fill-box; transform-origin: center; }
.atlas-motion.result { animation: result-on 2.5s ease-in-out infinite; }
.atlas-motion-off .atlas-motion { animation: none !important; }
</style>'''


def document(ident: str, title: str, description: str, scene: Scene) -> str:
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 300" preserveAspectRatio="xMidYMid meet" data-safe-margin="8%">
<title>{escape(title)}</title><desc>{escape(description)}</desc>
{defs()}
{scene.render()}
</svg>
'''


def board(s: Scene, top: float = 228) -> None:
    s.polygon([(48,top),(355,top),(432,top-45),(125,top-45)],"url(#board)","#39828d",1.8)
    s.polygon([(48,top),(355,top),(355,top+14),(48,top+14)],"#071720","#2d6570",1.3)
    s.polygon([(355,top),(432,top-45),(432,top-31),(355,top+14)],"#081b24","#2d6570",1.3)
    for i in range(7):
        yy=top-37+i*5
        s.path([(70,yy+34),(118,yy+8),(152,yy+8)],"#2f7480",1.2,opacity=.58)


def cpu_overview() -> Scene:
    s=Scene(); board(s,236)
    # Socket + square CPU with a real fin stack, next to a DIMM, GPU card and M.2 SSD.
    s.polygon([(167,198),(270,198),(294,184),(191,184)],"#223843",GOLD,1.6)
    for i in range(8): s.rect(175+i*11,197,6,5,GOLD,"#ffe2a1",.4)
    package(s,220,203,100,CYAN,True,True)
    dimm(s,74,75,43,132,BLUE,7)
    dimm(s,126,81,38,124,CYAN,6)
    gpu_card(s,257,84,169,82)
    m2_drive(s,60,224,128,28)
    s.trace([(172,194),(149,174),(131,174),(119,150)],BLUE,2.5)
    s.trace([(268,189),(285,177),(308,177)],PINK,2.5)
    s.trace([(233,213),(252,225),(278,225)],GOLD,2.2)
    s.label(110,59,"Mémoire RAM",15,BLUE)
    s.label(344,65,"Carte graphique",16,PINK)
    s.label(222,145,"Processeur",18,CYAN)
    s.label(122,269,"SSD NVMe",16,GOLD)
    s.label(239,252,"Carte mère",16,WHITE)
    return s


def alu_scene() -> Scene:
    s=Scene()
    # Two bit buses enter a square ALU; four full-adder stages and carry chain are explicit.
    s.rect(45,79,92,48,"#0d3442",BLUE,1.8,rx=5)
    s.rect(45,185,92,48,"#0d3442",PINK,1.8,rx=5)
    for i,b in enumerate((1,0,1,1)):
        s.rect(54+i*18,91,13,23,BLUE,WHITE,1,rx=2,cls="" if b else "")
        s.label(60+i*18,108,str(b),14,WHITE)
    for i,b in enumerate((0,1,1,0)):
        s.rect(54+i*18,197,13,23,PINK,WHITE,1,rx=2)
        s.label(60+i*18,214,str(b),14,WHITE)
    # four-bit adder is a square IC, not a generic floating box.
    package(s,228,226,114,CYAN,True,False)
    for i in range(4):
        x=182+i*24
        s.rect(x,148,20,42,"#12424e",CYAN,1.5,rx=3)
        s.circle(x+10,157,3,GOLD,WHITE,.6)
        s.path([(x+4,169),(x+16,169)],GOLD,1.4)
        s.circle(x+10,181,3,GOLD,WHITE,.6)
        if i<3: s.trace([(x+20,181),(x+24,181)],GOLD,1.8)
    s.trace([(137,102),(159,102),(171,155),(181,155)],BLUE,2.6)
    s.trace([(137,209),(158,209),(171,178),(181,178)],PINK,2.6)
    s.trace([(278,169),(314,169),(335,169)],GOLD,2.5)
    for i,b in enumerate((1,0,0,1)):
        s.rect(346+i*19,145,15,30,"#173c45",GOLD,1.2,rx=3,cls="atlas-motion result")
        s.label(353+i*19,166,str(b),15,GOLD)
    s.circle(146,102,5,BLUE,WHITE,.8,1,"atlas-motion bit")
    s.circle(146,209,5,PINK,WHITE,.8,1,"atlas-motion bit")
    s.label(91,64,"Opérande A",17,BLUE)
    s.label(91,170,"Opérande B",17,PINK)
    s.label(228,130,"ALU / additionneur",17,CYAN)
    s.label(228,254,"Retenue entre bits",15,GOLD)
    s.label(385,126,"Résultat",17,GOLD)
    return s


def simd_scene() -> Scene:
    s=Scene(); board(s,238)
    package(s,91,199,78,GOLD,True,False)
    s.label(100,136,"Instruction",16,GOLD)
    # Four parallel lanes each have source cells, an execution slice, and result cells.
    for i,y in enumerate((74,119,164,209)):
        col=(BLUE,CYAN,PINK,GREEN)[i]
        s.rect(158,y,252,35,"#0b202b",col,1.5,rx=6)
        s.label(174,y+23,f"Voie {i+1}",15,col,"start")
        for j in range(3):
            s.rect(225+j*22,y+8,16,18,"#123b47",col,1,rx=2)
            s.rect(288+j*22,y+8,16,18,"#15343e",GOLD,.9,rx=2)
        s.trace([(168,y+17),(207,y+17),(222,y+17)],col,2)
        s.trace([(353,y+17),(383,y+17),(401,y+17)],GOLD,1.8)
        s.circle(200,y+17,3,col,WHITE,.5,.9,"atlas-motion bit")
    s.trace([(130,177),(146,177),(146,92),(158,92)],GOLD,2)
    s.label(286,55,"Même instruction, quatre calculs",17,WHITE)
    s.label(393,258,"Résultats",15,GOLD)
    return s


def branch_scene() -> Scene:
    s=Scene(); board(s,240)
    package(s,91,208,78,BLUE,True,False)
    s.label(91,153,"Branche",17,BLUE)
    # Prediction table has history counters, target addresses, and a resolution point.
    s.rect(151,72,154,101,"#0a202b",GOLD,1.8,rx=6)
    s.label(228,62,"Prédicteur",18,GOLD)
    for r in range(3):
        for c in range(4):
            x=162+c*32; y=86+r*24
            s.rect(x,y,26,18,"#123743",CYAN,.9,rx=2)
            for n in range((r+c)%4+1): s.rect(x+4+n*5,y+6,3,7,(GOLD,CYAN,BLUE,PINK)[n],"none",0,rx=1)
    s.rect(322,95,88,55,"#103845",CYAN,1.5,rx=5)
    s.label(366,87,"Cible BTB",16,CYAN)
    s.circle(319,193,13,GOLD,WHITE,1.2)
    s.trace([(130,208),(151,208),(164,193),(306,193),(319,193)],BLUE,2.8)
    # predicted path is bright; alternate path is visible but dim.
    s.trace([(319,193),(344,167),(374,167),(400,147)],CYAN,2.8)
    s.path([(319,193),(344,222),(374,222),(400,242)],PINK,2.2,"5 7",.65,True)
    s.label(386,130,"Prédit",15,CYAN)
    s.label(387,265,"Autre voie",15,PINK)
    s.label(316,185,"Choix",14,INK)
    return s


def l1_cache_scene() -> Scene:
    s=Scene(); board(s,239)
    package(s,77,204,66,BLUE,True,False)
    s.label(80,155,"Cœur",16,BLUE)
    # SRAM bank, tag compare, and data array.
    s.rect(130,76,220,141,"#0a202b",CYAN,1.8,rx=5)
    s.label(240,66,"Cache L1 de données",18,CYAN)
    s.rect(143,88,70,111,"#102f3b",GOLD,1.2,rx=3)
    s.label(178,106,"Étiquette",14,GOLD)
    for row in range(4):
        s.rect(151,116+row*19,54,15,"#143e49",GOLD,.8,rx=1)
        s.rect(158,120+row*19,9,7,CYAN,CYAN,.4)
        s.rect(174,120+row*19,9,7,BLUE,BLUE,.4)
        s.rect(190,120+row*19,9,7,GOLD,GOLD,.4)
    s.rect(228,88,108,111,"#102f3b",CYAN,1.1,rx=3)
    s.label(282,106,"Lignes de données",14,CYAN)
    for row in range(5):
        s.rect(237,116+row*15,89,11,"#123944",CYAN,.7,rx=1)
        for col in range(6): s.rect(242+col*13,119+row*15,8,5,(GOLD if row==2 and col==3 else BLUE),"none",0,rx=.5)
    s.trace([(110,204),(126,204),(137,173),(146,173)],BLUE,2.6)
    s.trace([(207,163),(224,163),(233,163),(324,163)],GOLD,2.5)
    s.circle(255,163,5,GOLD,WHITE,.7,1,"atlas-motion bit")
    s.label(236,253,"Succès = lecture près du cœur",15,WHITE)
    return s


def mesi_scene() -> Scene:
    s=Scene(); board(s,239)
    # Four core-local line records display the MESI state of the same shared address.
    locations=((54,74),(259,74),(54,188),(259,188))
    state=("Modified","Exclusive","Shared","Invalid")
    colors=(PINK,GOLD,CYAN,BLUE)
    for i,((x,y),st,col) in enumerate(zip(locations,state,colors)):
        package(s,x+64,y+52,83,col,True,False)
        s.rect(x+9,y+5,110,28,"#0a202b",col,1.4,rx=4)
        s.label(x+64,y+25,f"Cœur {i+1} · {st}",15,col)
        s.rect(x+23,y+64,81,16,"#132f3a",col,1,rx=2)
        for k in range(4): s.rect(x+28+k*18,y+68,13,8,col if k==i%4 else "#34535a","none",0,rx=1)
    # Directory/interconnect routes show sharing and invalidation.
    s.rect(181,130,116,38,"#122f39",GOLD,1.6,rx=8)
    s.label(239,154,"Directory",16,GOLD)
    for px,py in ((118,125),(323,125),(118,202),(323,202)):
        s.path([(px,py),(159,py),(181,149)],"#5aaab3",1.8,"3 5",.9,True)
    s.trace([(120,125),(160,125),(183,143),(296,143),(322,125)],PINK,2)
    s.label(240,53,"États d'une ligne de cache",16,WHITE)
    return s


def smt_scene() -> Scene:
    s=Scene(); board(s,238)
    # One shared physical core with two independent thread contexts.
    package(s,240,228,196,CYAN,True,True)
    s.label(240,119,"Un cœur physique",18,CYAN)
    for i,(y,col,name) in enumerate(((62,BLUE,"Thread 0"),(96,PINK,"Thread 1"))):
        s.rect(50,y,118,27,"#0b202b",col,1.5,rx=5)
        s.label(109,y+19,name,15,col)
        for j in range(4): s.rect(61+j*20,y+35,14,12,col,WHITE,.7,rx=2)
        s.trace([(169,y+14),(192,y+14),(205,139+i*22)],col,2.4)
    # shared execution resources engraved across the core's face
    s.rect(201,151,78,20,"#0c303c",GOLD,1.2,rx=4)
    s.rect(201,178,78,20,"#0c303c",CYAN,1.2,rx=4)
    s.label(240,166,"ALU partagée",14,GOLD)
    s.label(240,193,"Ports communs",14,CYAN)
    s.circle(213,165,4,GOLD,WHITE,.6,1,"atlas-motion bit")
    s.label(360,76,"Deux contextes",16,WHITE)
    s.label(360,101,"même cœur",16,WHITE)
    return s


def memory_scene() -> Scene:
    s=Scene(); board(s,238)
    package(s,104,213,84,GOLD,True,False)
    s.label(103,160,"CPU",17,GOLD)
    s.rect(157,97,109,88,"#0b2631",CYAN,1.8,rx=8)
    s.label(211,87,"Contrôleur mémoire",16,CYAN)
    s.rect(176,115,70,49,"#123c48",CYAN,1.1,rx=3)
    for k in range(4): s.rect(183+k*14,127,9,24,(BLUE,CYAN,PINK,GOLD)[k],WHITE,.5,rx=1)
    # Two independent channel traces terminate at recognizable DDR DIMMs.
    dimm(s,299,66,39,126,BLUE,6)
    dimm(s,361,66,39,126,PINK,6)
    s.trace([(146,192),(164,192),(171,176),(179,154),(291,154),(303,145)],BLUE,2.4)
    s.trace([(246,170),(272,170),(285,207),(352,207),(365,192)],PINK,2.4)
    s.label(319,54,"Canal A · DDR",15,BLUE)
    s.label(382,54,"Canal B · DDR",15,PINK)
    s.label(337,231,"Barrette mémoire",15,WHITE)
    return s


def boost_scene() -> Scene:
    s=Scene(); board(s,239)
    package(s,227,229,188,CYAN,True,True)
    s.label(227,116,"Cœurs du processeur",18,CYAN)
    # Four actual square core regions; one gets the raised boost/frequency halo.
    for i,cx in enumerate((166,207,248,289)):
        col=GOLD if i==1 else (BLUE,CYAN,PINK)[i%3]
        s.rect(cx-17,145,34,38,"#0a2430",col,1.3,rx=3)
        s.rect(cx-10,153,20,20,"url(#die)",col,1,rx=2)
        if i==1:
            s.ellipse(cx,139,26,16,"none",GOLD,1.7,.9)
            s.circle(cx,139,19,"none",GOLD,2,.95,"atlas-motion")
            s.path([(cx-6,138),(cx,128),(cx+6,138)],GOLD,2.2,"4 3",1,True)
    s.rect(58,70,124,40,"#0c2530",GOLD,1.5,rx=5)
    s.label(120,95,"Boost",18,GOLD)
    s.rect(298,70,126,40,"#0c2530",BLUE,1.5,rx=5)
    s.label(361,95,"Limite thermique",15,BLUE)
    s.trace([(180,90),(204,90),(220,121)],GOLD,2.6)
    s.trace([(298,90),(278,90),(258,121)],BLUE,2.4)
    s.label(228,261,"Boost limité par puissance et chaleur",14,WHITE)
    return s


def throttling_scene() -> Scene:
    s=Scene(); board(s,239)
    package(s,210,235,156,CYAN,True,False)
    s.label(210,147,"Die du processeur",17,CYAN)
    # Heat spreader and radiator fins above the die.
    s.rect(120,105,183,22,"url(#metal)",WHITE,1.5,rx=3)
    for i in range(9):
        x=128+i*20
        s.rect(x,59,9,47,"#1c6571",CYAN,1.1,rx=2)
        s.line(x+2,65,x+2,99,WHITE,.8,.75)
    s.label(211,49,"Dissipateur",16,WHITE)
    for i in range(4):
        x=153+i*37
        s.path([(x,138),(x-7,127),(x+4,116),(x-2,106)],GOLD,2.2,"4 4",.85,True)
    s.circle(77,145,12,"#173c49",GOLD,1.6)
    s.label(77,150,"°C",14,GOLD)
    s.label(79,117,"Sonde",15,GOLD)
    # thermal gate clips the signal after the threshold
    s.rect(326,119,91,55,"#0c2632",PINK,1.6,rx=5)
    s.rect(341,130,13,31,GOLD,GOLD,.7,rx=2)
    s.rect(365,133,13,24,PINK,PINK,.7,rx=2)
    s.rect(389,137,13,16,BLUE,BLUE,.7,rx=2)
    s.label(365,108,"Fréquence réduite",14,PINK)
    s.trace([(303,148),(317,148),(327,145)],GOLD,2.7)
    s.path([(417,148),(431,148)],BLUE,1.8,"3 8",.45,True)
    s.label(372,197,"Protection",15,WHITE)
    s.label(210,267,"La chaleur peut réduire la fréquence du CPU",14,WHITE)
    return s


def package_comparison(perspective: bool) -> Scene:
    s=Scene()
    # Same exploded stack in both views: heatsink/lid, die, substrate and contacts.
    s.cube(172,87,125,28,46,BLUE,perspective,(240,34))
    # Cooler fins on the lid.
    for i in range(6):
        x=184+i*17
        s.line(x,57,x+8,52,WHITE,1.5,.9)
        s.line(x,57,x,84,BLUE,1.1,.8)
    s.cube(190,145,91,20,33,CYAN,perspective,(240,34))
    # visible die square inset on the middle layer
    s.polygon([(209,130),(255,130),(266,124),(220,124)],"url(#die)",WHITE,1.1)
    s.cube(126,211,185,26,58,GOLD,perspective,(240,34))
    for row in range(2):
        for col in range(8):
            x=143+col*20
            s.rect(x,216+row*11,12,7,BLUE,WHITE,.7,rx=1)
    # An exposed underside contact field, aligned to substrate footprint.
    for row in range(3):
        for col in range(9): s.circle(143+col*19,242+row*7,2.4,GOLD,"#ffe5ab",.45,.95)
    s.trace([(237,89),(237,121),(237,143),(237,174),(237,209)],CYAN,2.4)
    s.label(150,92,"Dissipateur",15,BLUE,"end")
    s.label(337,148,"Die silicium",15,CYAN,"start")
    s.label(150,211,"Substrat",15,GOLD,"end")
    s.label(242,268,"Contacts du package",15,WHITE)
    return s


def pipeline_comparison(perspective: bool) -> Scene:
    s=Scene()
    stages=[("IF","Lire instruction",BLUE),("ID","Décoder",CYAN),("EX","Calculer",GOLD),("MEM","Accéder mémoire",PINK),("WB","Écrire résultat",GREEN)]
    xs=(48,127,206,285,364)
    for i,(abbr,name,col) in enumerate(stages):
        scale=1-.035*i if perspective else 1
        x=xs[i]
        w=54*scale; h=87*scale
        y=219+i*2
        s.cube(x,y,w,h,24*scale,col,perspective,(240,40),scale=1)
        s.label(x+27,y-h-13,abbr,18,col)
        # Stage-specific visual mark.
        if i==0:
            s.rect(x+12,y-h+22,w-24,17,"#0b2631",col,1,rx=2)
            for j in range(4): s.rect(x+13+j*7,y-h+26,5,9,col,"none",0)
        elif i==1:
            for j in range(3): s.circle(x+14+j*13,y-h+30,4,col,WHITE,.6)
            s.path([(x+11,y-h+49),(x+w-11,y-h+49)],col,1.4)
        elif i==2:
            s.circle(x+w/2,y-h+35,12,"#103844",GOLD,1.2)
            s.path([(x+w/2-7,y-h+35),(x+w/2,y-h+28),(x+w/2+7,y-h+35)],GOLD,1.3)
        elif i==3:
            for j in range(3): s.rect(x+12,y-h+22+j*14,w-24,10,"#102d38",PINK,.8,rx=1)
        else:
            for j in range(3): s.rect(x+12+j*10,y-h+28,7,23,GREEN,"none",0,rx=1)
        if i<4:
            s.trace([(x+w+2,y-49),(xs[i+1]-6,y-47)],col,2.2)
            s.circle(x+w+8,y-49,4,col,WHITE,.6,.95,"atlas-motion bit")
    s.path([(67,247),(136,250),(215,252),(294,254),(388,256)],WHITE,1.4,"3 7",.58,True)
    s.label(240,54,"Pipeline pédagogique : cinq étapes",15,WHITE)
    s.label(74,269,"IF",14,BLUE); s.label(154,269,"ID",14,CYAN); s.label(233,269,"EX",14,GOLD); s.label(312,269,"MEM",14,PINK); s.label(391,269,"WB",14,GREEN)
    return s


def cache_miss_comparison(perspective: bool) -> Scene:
    s=Scene()
    positions=(44,123,202,281,360)
    colors=(BLUE,CYAN,GOLD,PINK,GREEN)
    labels=("Cœur","L1","L2","L3 / LLC","RAM")
    for i,(x,col,name) in enumerate(zip(positions,colors,labels)):
        scale=1-.045*i if perspective else 1
        if i==0:
            package(s,x+27,226,57*scale,col,True,False,perspective)
        elif i<4:
            w=55*scale; h=72*scale
            s.cube(x,219,w,h,20*scale,col,perspective,(240,34),scale=1)
            # Cache SRAM: visible cell array and tag comparator.
            for row in range(3):
                for c in range(3): s.rect(x+7+c*(w*.25),163+row*14,w*.18,9,(GOLD if (row,c)==(1,1) else "#17424e"),col,.7,rx=1)
            for n in range(i+1): s.circle(x+10+n*8,139,2.2,col,WHITE,.4,.9)
        else:
            dimm(s,x+1,119,36*scale,110*scale,col,5)
        s.label(x+27,126,name,16,col)
        if i<4:
            x0=x+(57*scale if i==0 else 55*scale)+3
            x1=positions[i+1]-2
            s.trace([(x0,190),(x1,190)],col,2.5)
    # The request descends rightward; the fetched cache line returns to the core.
    s.path([(393,229),(393,251),(76,251),(67,230)],PINK,2.4,"7 8",.9,True)
    s.circle(241,251,4,GOLD,WHITE,.5,1,"atlas-motion bit")
    s.label(239,67,"Défaut L1 : chercher plus loin",15,WHITE)
    s.label(239,267,"Demande RAM · retour vers le cœur",14,GOLD)
    return s


ORDINARY = [
    ("cpu-001-system-overview", "CPU-001 — Processeur dans un ordinateur", "Le package carré du processeur, ses contacts, une barrette de RAM, une carte graphique à ventilateurs et un SSD M.2 sont reliés sur une carte mère.", "processeur ordinateur RAM GPU SSD", cpu_overview),
    ("cpu-013-alu-addition", "CPU-013 — ALU et addition entière", "Les bits de deux opérandes circulent dans un additionneur à quatre colonnes; les retenues passent entre les colonnes et le résultat apparaît à la sortie.", "ALU addition bits retenue resultat", alu_scene),
    ("cpu-019-simd-lanes", "CPU-019 — Unité vectorielle SIMD", "Une instruction unique distribue plusieurs paires de valeurs vers quatre voies SIMD parallèles.", "SIMD instruction voies vectorielles", simd_scene),
    ("cpu-029-branch-prediction", "CPU-029 — Prédiction de branchement", "Le prédicteur consulte ses compteurs et sa table de cibles, puis anticipe une voie; la décision réelle peut confirmer ou corriger ce choix.", "prediction branchement BTB", branch_scene),
    ("cpu-032-l1-data-cache", "CPU-032 — Cache L1 de données", "Le cœur compare l'étiquette d'adresse puis lit la ligne correspondante dans le tableau de données L1.", "cache L1 donnees hit ligne", l1_cache_scene),
    ("cpu-039-mesi-coherence", "CPU-039 — Cohérence MESI entre caches", "Chaque cœur détient une ligne en état Modified, Exclusive, Shared ou Invalid; les messages d'invalidation gardent les copies cohérentes.", "MESI Modified Exclusive Shared Invalid", mesi_scene),
    ("cpu-042-smt-threads", "CPU-042 — SMT et partage des ressources", "Deux contextes de threads alimentent un seul cœur physique et partagent certaines unités d'exécution.", "SMT threads coeur ressources partagees", smt_scene),
    ("cpu-064-memory-channels", "CPU-064 — Contrôleur mémoire et canaux DDR", "Le contrôleur mémoire dessert deux canaux DDR reliés à des barrettes DIMM distinctes.", "controleur memoire canaux DDR DIMM", memory_scene),
    ("cpu-073-turbo-boost", "CPU-073 — Turbo et boost par cœur", "Un cœur peut recevoir un boost de fréquence lorsque les limites de puissance et de température le permettent.", "turbo boost coeur frequence", boost_scene),
    ("cpu-087-thermal-throttling", "CPU-087 — Throttling thermique", "Une sonde surveille la chaleur; après le seuil, la gestion thermique réduit la fréquence pour protéger le processeur.", "throttling thermique sonde frequence", throttling_scene),
]

COMPARISONS = [
    ("cpu-002-package", "CPU-002 — Boîtier et couches internes", "Vue éclatée schématique d'un package : dissipateur, die silicium, substrat et contacts, en isométrie.", "package die substrat dissipateur isometrique", package_comparison, False, "isometrique"),
    ("cpu-002-package", "CPU-002 — Boîtier et couches internes", "Même vue éclatée et mêmes pièces en perspective légère à un point de fuite; les objets éloignés paraissent plus petits.", "package die substrat dissipateur perspective", package_comparison, True, "perspective"),
    ("cpu-025-pipeline", "CPU-025 — Pipeline classique en cinq étapes", "Modèle pédagogique IF, ID, EX, MEM et WB; plusieurs instructions occupent des étages différents en parallèle, en isométrie.", "pipeline cinq etapes isometrique", pipeline_comparison, False, "isometrique"),
    ("cpu-025-pipeline", "CPU-025 — Pipeline classique en cinq étapes", "Même modèle pédagogique à cinq étapes, en perspective légère avec un point de fuite.", "pipeline cinq etapes perspective", pipeline_comparison, True, "perspective"),
    ("cpu-035-cache-miss", "CPU-035 — Parcours d'un défaut de cache", "Une demande manque dans L1, cherche L2 puis L3/LLC et la RAM; la ligne revient vers le cœur, en isométrie.", "defaut cache L1 L2 L3 RAM isometrique", cache_miss_comparison, False, "isometrique"),
    ("cpu-035-cache-miss", "CPU-035 — Parcours d'un défaut de cache", "Même parcours de L1 vers la RAM et retour, en perspective légère à un point de fuite.", "defaut cache L1 L2 L3 RAM perspective", cache_miss_comparison, True, "perspective"),
]


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    entries: list[dict[str, str]] = []
    for ident,title,desc,trigger,build in ORDINARY:
        svg=document(ident,title,desc,build())
        (OUT/f"{ident}.svg").write_text(svg,encoding="utf-8")
        meta={"id":ident,"title_fr":title,"domain_id":"processor","description_fr":desc,
              "triggers":[trigger],"svg":f"holograms/{ident}.svg",
              "research_report":"../../../docs/reports/PHASE-3-REDESIGN-RESEARCH.md"}
        (OUT/f"{ident}.json").write_text(json.dumps(meta,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
        entries.append({"metadata":f"holograms/{ident}.json","svg":f"holograms/{ident}.svg"})
    for base_id,title,desc,trigger,build,perspective,projection in COMPARISONS:
        ident=f"{base_id}-{projection}"
        svg=document(ident,title+((" — perspective" if perspective else " — isométrie")),desc,build(perspective))
        (OUT/f"{ident}.svg").write_text(svg,encoding="utf-8")
        meta={"id":ident,"title_fr":title+(" (perspective)" if perspective else " (isométrie)"),
              "domain_id":"processor","description_fr":desc,"triggers":[trigger],
              "svg":f"holograms/{ident}.svg",
              "research_report":"../../../docs/reports/PHASE-3-REDESIGN-RESEARCH.md"}
        (OUT/f"{ident}.json").write_text(json.dumps(meta,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
        entries.append({"metadata":f"holograms/{ident}.json","svg":f"holograms/{ident}.svg"})
    manifest={"domain_id":"processor","version":"0.3.0","redesign_research":"../../docs/reports/PHASE-3-REDESIGN-RESEARCH.md","holograms":entries}
    (ROOT/"domains"/"001-processeur"/"manifest.json").write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(f"Generated {len(entries)} labelled pilot visuals in {OUT}")


if __name__ == "__main__":
    main()
