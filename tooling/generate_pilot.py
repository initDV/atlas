#!/usr/bin/env python3
"""Generate the corrected, French-labelled, isometric processor pilot."""
from __future__ import annotations

import json
import math
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "domains" / "001-processeur" / "holograms"
CYAN="#55e7ec"; BLUE="#69a7ff"; GOLD="#ffc36b"; PINK="#ff78bd"; GREEN="#88efbd"
WHITE="#e8fcff"; INK="#06141d"; DARK="#0a2632"; BOARD="#102f3a"


class Scene:
    def __init__(self) -> None: self.parts: list[str]=[]
    def polygon(self,points,fill,stroke=CYAN,width=1.4,opacity=1):
        pts=" ".join(f"{x:g},{y:g}" for x,y in points)
        self.parts.append(f'<polygon points="{pts}" fill="{fill}" stroke="{stroke}" stroke-width="{width:g}" opacity="{opacity:g}"/>')
    def path(self,points,stroke=CYAN,width=2,dash=None,opacity=1,motion=False,fill="none",extra_class=""):
        if not points:return
        d=f"M {points[0][0]:g} {points[0][1]:g} "+" ".join(f"L {x:g} {y:g}" for x,y in points[1:])
        da=f' stroke-dasharray="{dash}"' if dash else ""
        classes=" ".join(c for c in (("atlas-motion" if motion else ""),extra_class) if c)
        ca=f' class="{classes}"' if classes else ""
        self.parts.append(f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{width:g}" stroke-linecap="round" stroke-linejoin="round" opacity="{opacity:g}"{da}{ca}/>')
    def line(self,x1,y1,x2,y2,stroke=CYAN,width=1.5,opacity=1,dash=None,motion=False):
        da=f' stroke-dasharray="{dash}"' if dash else ""; ca=' class="atlas-motion"' if motion else ""
        self.parts.append(f'<line x1="{x1:g}" y1="{y1:g}" x2="{x2:g}" y2="{y2:g}" stroke="{stroke}" stroke-width="{width:g}" stroke-linecap="round" opacity="{opacity:g}"{da}{ca}/>')
    def rect(self,x,y,w,h,fill="none",stroke=CYAN,width=1.2,rx=0,opacity=1,cls=""):
        ca=f' class="{cls}"' if cls else ""
        self.parts.append(f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{rx:g}" fill="{fill}" stroke="{stroke}" stroke-width="{width:g}" opacity="{opacity:g}"{ca}/>')
    def circle(self,cx,cy,r,fill=CYAN,stroke=WHITE,width=1,opacity=1,cls=""):
        ca=f' class="{cls}"' if cls else ""
        self.parts.append(f'<circle cx="{cx:g}" cy="{cy:g}" r="{r:g}" fill="{fill}" stroke="{stroke}" stroke-width="{width:g}" opacity="{opacity:g}"{ca}/>')
    def ellipse(self,cx,cy,rx,ry,fill="none",stroke=CYAN,width=1.5,opacity=1):
        self.parts.append(f'<ellipse cx="{cx:g}" cy="{cy:g}" rx="{rx:g}" ry="{ry:g}" fill="{fill}" stroke="{stroke}" stroke-width="{width:g}" opacity="{opacity:g}"/>')
    def trace(self,points,color=CYAN,width=2.5):
        self.path(points,color,width,"8 8",.95,True)
        self.circle(*points[0],3,color,WHITE,.6,.95); self.circle(*points[-1],3,color,WHITE,.6,.95)
    def cube(self,x,y,w,h,depth,accent=CYAN):
        dx,dy=depth*.48,depth*.28
        tl,tr=(x,y-h),(x+w,y-h); lb,rb=(x,y),(x+w,y)
        btl,btr=(x+dx,y-h-dy),(x+w+dx,y-h-dy); bl,br=(x+dx,y-dy),(x+w+dx,y-dy)
        # Fixed upper-left light: top brightest, front medium, right face shaded.
        self.polygon([tl,tr,btr,btl],"#56bac2",WHITE,1.2,.98)
        self.polygon([tr,rb,br,btr],"#092631",accent,1.5,.98)
        self.polygon([tl,tr,rb,lb],"#155366",accent,1.6,.98)
        self.line(*tl,*btl,WHITE,1,.8); self.line(*tr,*btr,WHITE,1,.65)
    def render(self):return "\n".join(self.parts)


def package(s:Scene,cx:float,cy:float,size:float,accent=CYAN,contacts=True,fins=False):
    x0,x1=cx-size/2,cx+size/2; top=cy-size*.5; bottom=cy-size*.27; dx,dy=size*.18,size*.11
    tl,tr=(x0,top),(x1,top); bl,br=(x0,bottom),(x1,bottom)
    btl,btr=(x0+dx,top-dy),(x1+dx,top-dy); bbl,bbr=(x0+dx,bottom-dy),(x1+dx,bottom-dy)
    s.polygon([bl,br,bbr,bbl],"#0a2731",accent,1.8)
    s.polygon([tr,btr,bbr,br],"#071d27",accent,1.6)
    s.polygon([tl,tr,br,bl],"#155366",accent,1.8)
    s.polygon([tl,tr,btr,btl],"#55bac2",WHITE,1.3)
    a,b=x0+size*.22,x1-size*.22; yy=top-size*.045
    s.polygon([(a,yy),(b,yy),(b+dx*.5,yy-dy*.5),(a+dx*.5,yy-dy*.5)],"url(#die)",WHITE,1.2)
    for i in range(4): s.line(a+size*(.1+i*.14),yy-size*.015,a+size*(.12+i*.14),yy-dy*.35,WHITE,.8,.75)
    if contacts:
        for i in range(9):
            px=x0+size*(.045+i*.112); s.rect(px,bottom-size*.05,size*.055,size*.04,GOLD,"#ffe4a6",.5,1,.96)
        for i in range(6): s.circle(x1+size*.06,bottom-size*(.05+i*.075),size*.016,GOLD,"#ffe4a6",.4,.95)
    if fins:
        # Cooler fins are elevated above the package, with the same light direction.
        for i in range(7):
            xx=x0+size*(.10+i*.105)
            s.polygon([(xx,top-size*.15),(xx+size*.052,top-size*.15),(xx+size*.052+dx*.2,top-size*.15-dy*.2),(xx+dx*.2,top-size*.15-dy*.2)],"#8beef2",WHITE,.8,.96)


def dimm(s:Scene,x:float,y:float,w=38,h=118,accent=BLUE,chips=6):
    s.polygon([(x,y),(x+w,y),(x+w+7,y-5),(x+7,y-5)],"#22646e",WHITE,1.2)
    s.polygon([(x+w,y),(x+w,y+h),(x+w+7,y+h-5),(x+w+7,y-5)],"#092631",accent,1.1)
    s.rect(x,y,w,h,"#0c3943",accent,1.4,2)
    step=(h-29)/chips
    for i in range(chips):
        yy=y+7+i*step; s.rect(x+5,yy,w-10,step-3,"#142e3b","#8ce7ed",.8,2)
        s.rect(x+9,yy+3,w-18,3,accent,accent,.4,1,.82)
    for i in range(10):
        px=x+3+i*(w-6)/10
        if w*.42<px-x<w*.59:continue
        s.rect(px,y+h-8,(w-8)/12,7,GOLD,"#ffe3a3",.4,.5)
    s.rect(x+w*.43,y+h-5,w*.16,5,INK,INK,0)


def gpu(s:Scene,x:float,y:float,w=170,h=78):
    s.rect(x+12,y,w-12,h,"#123c48",PINK,1.8,7)
    s.rect(x,y+4,12,h-7,"#8299a5",WHITE,1,2)
    s.rect(x+5,y+12,4,h-20,"#182c35",GOLD,.7,1)
    for cx in (x+53,x+109):
        s.circle(cx,y+35,24,"#092633","#91f2f3",1.7); s.circle(cx,y+35,6,"#1c6471",WHITE,1.1)
        for k in range(6):
            a=math.radians(60*k); b=math.radians(60*k+35)
            s.path([(cx+9*math.cos(a),y+35+9*math.sin(a)),(cx+19*math.cos(b),y+35+19*math.sin(b))],CYAN,2)
    for i in range(7):s.line(x+144+i*3,y+13,x+144+i*3,y+61,GOLD,1,.8)
    for i in range(12):s.rect(x+22+i*9,y+h-8,5,7,GOLD,"#ffe4a7",.4,.4)


def m2(s:Scene,x:float,y:float,w=128,h=28):
    s.polygon([(x,y),(x+w-10,y),(x+w,y-5),(x+10,y-5)],"#19616b",CYAN,1.2)
    s.rect(x,y,w-10,h,"#0b3743",CYAN,1.3,3)
    for i in range(3):s.rect(x+14+i*28,y+6,20,16,"#15313e",WHITE,.8,2)
    s.circle(x+w-6,y+h/2,3.5,"none",GOLD,1.4)


def defs():
    return '''<defs>
<linearGradient id="die" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#e5ffff"/><stop offset=".45" stop-color="#38d7df"/><stop offset="1" stop-color="#176278"/></linearGradient>
<linearGradient id="board" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#235b65"/><stop offset="1" stop-color="#071822"/></linearGradient>
</defs>
<style>
@keyframes flow{from{stroke-dashoffset:0;opacity:.32}50%{opacity:1}to{stroke-dashoffset:-32;opacity:.42}}
@keyframes bit{0%{transform:translateX(0);opacity:0}12%{opacity:1}82%{transform:translateX(82px);opacity:1}100%{transform:translateX(100px);opacity:0}}
@keyframes result{0%,65%{opacity:.16}82%,100%{opacity:1}}
@keyframes gentle-parallax{0%,100%{transform:translateY(0px)}50%{transform:translateY(-1.5px)}}
.atlas-motion{animation:flow 2s linear infinite}
.atlas-motion.parallax{animation:gentle-parallax 8s ease-in-out infinite;transform-box:fill-box;transform-origin:center}
.atlas-motion.bit{animation:bit 2.1s ease-in-out infinite;transform-box:fill-box;transform-origin:center}
.atlas-motion.result{animation:result 2.5s ease-in-out infinite}
.atlas-motion-off .atlas-motion{animation:none!important}
</style>'''

PILOT_LABELS={
"cpu-001-system-overview":("Ordinateur","CPU · RAM","GPU · SSD"),
"cpu-013-alu-addition":("ALU","Deux opérandes","Somme binaire"),
"cpu-019-simd-lanes":("SIMD","Une instruction","Voies parallèles"),
"cpu-029-branch-prediction":("Branchement","Prédiction","Résolution"),
"cpu-032-l1-data-cache":("Cache L1","Étiquette","Ligne de données"),
"cpu-039-mesi-coherence":("Cohérence","M · E · S · I","Ligne partagée"),
"cpu-042-smt-threads":("SMT","Deux threads","Un cœur partagé"),
"cpu-064-memory-channels":("Mémoire DDR","Contrôleur","Deux canaux"),
"cpu-073-turbo-boost":("Boost","Cœur actif","Limites thermiques"),
"cpu-087-thermal-throttling":("Thermique","Sonde","Fréquence réduite"),
"cpu-002-package-isometrique":("Package CPU","Die · substrat","Contacts"),
"cpu-002-package-isometrique-detail":("Package CPU","Die en coupe","Dissipateur"),
"cpu-025-pipeline-isometrique":("Pipeline","Cinq étapes","Instructions en vol"),
"cpu-025-pipeline-isometrique-detail":("Pipeline","Aléas de données","Transfert direct"),
"cpu-035-cache-miss-isometrique":("Défaut de cache","L1 · L2 · L3","Retour de ligne"),
"cpu-035-cache-miss-isometrique-detail":("Défaut de cache","Requête RAM","Ligne chargée"),
}


def document(ident,title,description,scene):
    scene.parts=[part for part in scene.parts if not part.startswith("<text ")]
    lab=PILOT_LABELS[ident]
    annotations="\n".join((
      f'<text x="240" y="43" font-family="Arial, Helvetica, sans-serif" font-size="16" font-weight="700" text-anchor="middle" fill="{WHITE}" stroke="{INK}" stroke-width="2" paint-order="stroke">{escape(lab[0])}</text>',
      f'<text x="145" y="267" font-family="Arial, Helvetica, sans-serif" font-size="16" font-weight="700" text-anchor="middle" fill="{BLUE}" stroke="{INK}" stroke-width="2" paint-order="stroke">{escape(lab[1])}</text>',
      f'<text x="335" y="267" font-family="Arial, Helvetica, sans-serif" font-size="16" font-weight="700" text-anchor="middle" fill="{GOLD}" stroke="{INK}" stroke-width="2" paint-order="stroke">{escape(lab[2])}</text>'))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 300" preserveAspectRatio="xMidYMid meet" data-safe-margin="8%">
<title>{escape(title)}</title><desc>{escape(description)}</desc>{defs()}
<ellipse cx="240" cy="235" rx="140" ry="5" fill="#01080d" opacity=".34"/>
<g class="atlas-motion parallax" data-safe-bounds="42 32 396 234">{scene.render()}</g>
{annotations}</svg>'''


def board(s:Scene,top=218):
    s.polygon([(48,top),(355,top),(432,top-45),(125,top-45)],"url(#board)","#39828d",1.8)
    s.polygon([(48,top),(355,top),(355,top+11),(48,top+11)],"#071720","#2d6570",1.2)
    s.polygon([(355,top),(432,top-45),(432,top-34),(355,top+11)],"#081b24","#2d6570",1.2)
    for i in range(6):
        yy=top-36+i*5;s.path([(69,yy+33),(115,yy+8),(150,yy+8)],"#2f7480",1.1,opacity=.55)


def cpu_overview():
    s=Scene();board(s,218)
    s.polygon([(166,202),(267,202),(288,189),(187,189)],"#223843",GOLD,1.6)
    for i in range(8):s.rect(175+i*11,199,6,5,GOLD,"#ffe2a1",.4)
    package(s,220,204,94,CYAN,True,True)
    dimm(s,75,83,40,124,BLUE,6);dimm(s,125,88,36,119,CYAN,6)
    gpu(s,264,90,160,77);m2(s,74,195,128,28)
    s.trace([(172,190),(151,169),(133,169),(119,145)],BLUE,2.4)
    s.trace([(265,184),(283,174),(306,174)],PINK,2.4)
    s.trace([(230,214),(249,224),(275,224)],GOLD,2)
    return s


def alu_scene():
    s=Scene()
    s.rect(48,82,88,44,"#0d3442",BLUE,1.8,5);s.rect(48,181,88,44,"#0d3442",PINK,1.8,5)
    for yy,col,bits in ((94,BLUE,(1,0,1,1)),(193,PINK,(0,1,1,0))):
        for i,b in enumerate(bits):s.rect(57+i*18,yy,13,21,col,WHITE,.8,2,1 if b else .55)
    package(s,228,225,110,CYAN,True,False)
    for i in range(4):
        x=181+i*23;s.rect(x,146,19,42,"#12424e",CYAN,1.4,3)
        s.circle(x+9.5,155,2.7,GOLD,WHITE,.5);s.line(x+4,168,x+15,168,GOLD,1.3)
        if i<3:s.trace([(x+19,176),(x+23,176)],GOLD,1.6)
    s.trace([(136,104),(157,104),(171,153),(181,153)],BLUE,2.5)
    s.trace([(136,203),(157,203),(171,180),(181,180)],PINK,2.5)
    s.trace([(270,168),(305,168),(333,168)],GOLD,2.5)
    for i,b in enumerate((1,0,0,1)):
        x=344+i*19;s.rect(x,148,14,29,"#173c45",GOLD,1.1,3,1 if b else .45,cls="atlas-motion result")
        # Render each result bit explicitly; a dark slot alone reads as an empty box.
        s.rect(x+4,157,6,11,GOLD if b else "#47656b","none",0,1,1 if b else .75)
        s.line(x+3,173,x+11,173,CYAN,.7,.8)
    s.circle(145,104,4,BLUE,WHITE,.6,1,"atlas-motion bit");s.circle(145,203,4,PINK,WHITE,.6,1,"atlas-motion bit")
    return s


def simd_scene():
    s=Scene();board(s,218);package(s,92,195,72,GOLD,True,False)
    for i,y in enumerate((73,110,147,184)):
        col=(BLUE,CYAN,PINK,GREEN)[i];s.rect(157,y,257,31,"#0b202b",col,1.4,5)
        for j in range(3):s.rect(218+j*20,y+7,14,17,"#123b47",col,.9,2);s.rect(287+j*20,y+7,14,17,"#15343e",GOLD,.8,2)
        s.trace([(167,y+15),(202,y+15),(215,y+15)],col,1.8)
        s.trace([(350,y+15),(382,y+15),(400,y+15)],GOLD,1.7)
        s.circle(198,y+15,2.8,col,WHITE,.5,1,"atlas-motion bit")
    s.trace([(128,169),(144,169),(144,88),(157,88)],GOLD,2)
    return s


def branch_scene():
    s=Scene();board(s,218);package(s,91,203,74,BLUE,True,False)
    s.rect(151,78,153,96,"#0a202b",GOLD,1.7,6)
    for r in range(3):
      for c in range(4):
        x=162+c*31;y=90+r*24;s.rect(x,y,25,17,"#123743",CYAN,.8,2)
        for n in range((r+c)%4+1):s.rect(x+4+n*5,y+5,3,7,(GOLD,CYAN,BLUE,PINK)[n],"none",0,1)
    s.rect(322,101,87,54,"#103845",CYAN,1.4,5)
    # Show the actual target-instruction payload instead of an empty fetch node.
    for row in range(3):
        s.rect(331,108+row*13,69,9,"#153f4b",BLUE,.8,2)
        for bit in range(5):s.rect(335+bit*12,110+row*13,7,5,(CYAN,GOLD,PINK,BLUE,GREEN)[(row+bit)%5],"none",0,.7)
    s.circle(318,192,12,GOLD,WHITE,1.2)
    s.trace([(128,203),(151,203),(164,192),(305,192),(318,192)],BLUE,2.6)
    s.trace([(318,192),(343,166),(374,166),(400,147)],CYAN,2.6)
    s.path([(318,192),(343,219),(374,219),(400,242)],PINK,2,"5 7",.58,True)
    return s


def l1_cache_scene():
    s=Scene();board(s,218);package(s,76,202,64,BLUE,True,False)
    s.rect(132,79,217,140,"#0a202b",CYAN,1.7,5)
    s.rect(145,92,68,111,"#102f3b",GOLD,1.1,3);s.rect(226,92,109,111,"#102f3b",CYAN,1.1,3)
    for r in range(4):
        y=117+r*19;s.rect(153,y,52,14,"#143e49",GOLD,.7,1)
        for c,col in enumerate((CYAN,BLUE,GOLD)):s.rect(158+c*15,y+4,8,6,col,"none",0,1)
    for r in range(5):
        y=114+r*16;s.rect(235,y,92,11,"#123944",CYAN,.6,1)
        for c in range(6):s.rect(240+c*13,y+3,8,5,GOLD if (r,c)==(2,3) else BLUE,"none",0,1)
    s.trace([(108,202),(128,202),(140,174),(151,174)],BLUE,2.4)
    s.trace([(208,163),(223,163),(327,163)],GOLD,2.3);s.circle(254,163,4,GOLD,WHITE,.6,1,"atlas-motion bit")
    return s


def mesi_scene():
    s=Scene();board(s,218)
    configs=[(48,72,PINK),(260,72,GOLD),(48,166,CYAN),(260,166,BLUE)]
    for i,(x,y,col) in enumerate(configs):
        package(s,x+61,y+48,77,col,True,False)
        s.rect(x+8,y+3,106,23,"#0a202b",col,1.2,4)
        # Turn the state header into a populated coherence-controller panel.
        s.rect(x+16,y+8,18,12,col,"#143b47",.8,2)
        for j in range(4):s.rect(x+41+j*15,y+9,10,8,(CYAN,GOLD,PINK,BLUE)[(i+j)%4],"#193e48",.5,1)
        s.rect(x+21,y+61,80,14,"#132f3a",col,.9,2)
        for k in range(4):s.rect(x+27+k*17,y+65,12,6,col if k==i%4 else "#34535a","none",0,1)
    s.rect(181,124,116,37,"#122f39",GOLD,1.5,8)
    # Populate the shared directory/controller: state bits and queued coherence messages.
    s.rect(190,127,98,8,"#173b46",CYAN,.7,2)
    for i,col in enumerate((PINK,GOLD,BLUE,GREEN)):
        s.rect(194+i*22,129,15,4,col,"#234954",.5,1)
    s.rect(190,147,98,8,"#173b46",GOLD,.7,2)
    for i,col in enumerate((CYAN,BLUE,PINK,GOLD,GREEN)):
        s.rect(194+i*17,149,10,4,col,"#234954",.5,1)
    for px,py in ((116,117),(324,117),(116,201),(324,201)):s.path([(px,py),(159,py),(181,143)],"#5aaab3",1.6,"3 5",.8,True)
    s.trace([(120,117),(160,117),(183,139),(296,139),(322,117)],PINK,2)
    return s


def smt_scene():
    s=Scene();board(s,218);package(s,240,224,184,CYAN,True,True)
    for thread,y,col in ((0,71,BLUE),(1,105,PINK)):
        s.rect(50,y,118,25,"#0b202b",col,1.4,5)
        # Populate each hardware-thread context with visible instruction/operand slots.
        for j in range(5):
            x=59+j*20
            s.rect(x,y+6,15,13,"#123744",col,.7,2)
            s.rect(x+3,y+9,4,7,(GOLD,CYAN,GREEN,PINK,BLUE)[(j+thread)%5],"none",0,1)
            s.rect(x+9,y+9,3,7,(CYAN,GOLD,BLUE,GREEN,PINK)[(j+2*thread)%5],"none",0,1)
        for j in range(4):s.rect(61+j*20,y+31,14,11,col,WHITE,.6,2)
        s.trace([(168,y+13),(192,y+13),(207,143+(y-71)//2)],col,2.3)
    s.rect(201,151,78,18,"#0c303c",GOLD,1.1,4);s.rect(201,178,78,18,"#0c303c",CYAN,1.1,4)
    # Fill the physical core face with shared decode, issue, and execution units.
    for i,(x,col) in enumerate(((167,BLUE),(202,GOLD),(237,CYAN),(272,PINK))):
        s.rect(x,137,28,25,"#0b2d39",col,1,3)
        s.rect(x+4,141,20,6,(CYAN,GOLD,BLUE,GREEN)[i],"#153d49",.6,1)
        for j in range(3):s.rect(x+4+j*7,151,5,7,(GOLD,CYAN,PINK)[(i+j)%3],"none",0,1)
    # The shared-resource queue below the core is also a populated bank, not a blank box.
    for i in range(4):
        s.rect(207+i*17,183,12,8,(BLUE,GOLD,CYAN,PINK)[i],"#153d49",.7,1)
        s.rect(210+i*17,185,6,4,(CYAN,PINK,GOLD,GREEN)[i],"none",0,.6)
    s.circle(213,160,3.5,GOLD,WHITE,.5,1,"atlas-motion bit")
    return s


def memory_scene():
    s=Scene();board(s,218);package(s,101,211,80,GOLD,True,False)
    s.rect(157,104,107,82,"#0b2631",CYAN,1.7,8);s.rect(175,121,72,48,"#123c48",CYAN,1,3)
    for k in range(4):s.rect(183+k*14,132,9,23,(BLUE,CYAN,PINK,GOLD)[k],WHITE,.4,1)
    dimm(s,298,71,38,119,BLUE,6);dimm(s,361,71,38,119,PINK,6)
    s.trace([(142,189),(164,189),(173,173),(180,157),(290,157),(302,145)],BLUE,2.4)
    s.trace([(247,168),(273,168),(284,207),(352,207),(365,190)],PINK,2.4)
    return s


def boost_scene():
    s=Scene();board(s,218);package(s,227,223,180,CYAN,True,True)
    for i,cx in enumerate((166,207,248,289)):
        col=GOLD if i==1 else (BLUE,CYAN,PINK)[i%3]
        s.rect(cx-16,145,32,36,"#0a2430",col,1.2,3);s.rect(cx-9,153,18,19,"url(#die)",col,.9,2)
        if i==1:s.ellipse(cx,139,24,14,"none",GOLD,1.5,.9);s.circle(cx,139,17,"none",GOLD,1.8,.9,"atlas-motion")
    s.rect(61,75,115,38,"#0c2530",GOLD,1.4,5);s.rect(304,75,117,38,"#0c2530",BLUE,1.4,5)
    # Populate power and thermal budget telemetry feeding the boost decision.
    for i,h in enumerate((12,18,24,15)):
        s.rect(72+i*19,102-h,11,h,(GOLD,CYAN,GREEN,PINK)[i],"#153844",.7,2)
    for i,w in enumerate((34,45,27)):
        s.rect(365,83+i*9,w,4,(BLUE,CYAN,GOLD)[i],"#173b45",.6,1)
    s.circle(167,86,3,GOLD,WHITE,.5,1,"atlas-motion bit")
    s.trace([(176,94),(198,94),(218,124)],GOLD,2.3);s.trace([(304,94),(280,94),(257,124)],BLUE,2.2)
    return s


def throttling_scene():
    s=Scene();board(s,218);package(s,208,224,150,CYAN,True,False)
    s.rect(120,105,177,20,"url(#die)",WHITE,1.3,3)
    for i in range(9):
        x=128+i*19;s.rect(x,62,8,44,"#1c6571",CYAN,1,2);s.line(x+2,68,x+2,99,WHITE,.7,.7)
    for i in range(4):
        x=154+i*35;s.path([(x,139),(x-6,128),(x+4,117),(x-2,107)],GOLD,2,"4 4",.82,True)
    s.circle(77,151,11,"#173c49",GOLD,1.4);s.rect(326,121,89,52,"#0c2632",PINK,1.5,5)
    for i,h in enumerate((29,23,16)):s.rect(340+i*24,164-h,12,h,(GOLD,PINK,BLUE)[i],"none",0,2)
    s.trace([(297,150),(316,150),(327,147)],GOLD,2.5);s.path([(415,150),(432,150)],BLUE,1.7,"3 8",.4,True)
    return s


def package_comparison(alternate:bool):
    s=Scene()
    if not alternate:
        s.cube(178,115,124,25,36,BLUE);s.cube(192,163,94,18,26,CYAN);package(s,240,227,186,GOLD,True,False)
        for i in range(7):s.rect(202+i*11,120,7,24,"#236b75",WHITE,.7,1)
    else:
        package(s,240,220,172,GOLD,True,False)
        s.cube(184,104,112,22,32,BLUE)
        s.rect(200,154,77,22,"#39a8b2",WHITE,1,2)
        for i in range(6):s.line(207+i*12,154,210+i*12,144,CYAN,1,.8)
    s.trace([(240,119),(240,151),(240,177),(240,198)],CYAN,2.1)
    return s


def pipeline_comparison(alternate:bool):
    s=Scene()
    if not alternate:
        xs=(48,127,206,285,364); colors=(BLUE,CYAN,GOLD,PINK,GREEN)
        for i,x in enumerate(xs):
            s.cube(x,218,47,64,18,colors[i])
            for j in range(3):s.rect(x+8+j*11,171,7,13,colors[(i+j)%5],WHITE,.6,1)
            if i<4:s.trace([(x+57,184),(xs[i+1]-4,184)],colors[i],2)
        s.path([(67,232),(142,235),(220,238),(298,241),(388,244)],WHITE,1.2,"3 7",.5,True)
    else:
        xs=(70,166,262,358); colors=(BLUE,CYAN,GOLD,GREEN)
        for i,x in enumerate(xs):
            s.cube(x,217,48,67,20,colors[i])
            for j in range(3):s.rect(x+8+j*11,169,7,14,colors[j],WHITE,.6,1)
        # A bypass around the blocked stage makes forwarding explicit.
        s.path([(286,150),(286,95),(390,95),(390,145)],GOLD,2.8,"8 7",1,True)
        s.circle(286,150,4,GOLD,WHITE,.6,1,"atlas-motion bit")
    return s


def cache_miss_comparison(alternate:bool):
    s=Scene();xs=(52,132,212,292,372);colors=(BLUE,CYAN,GOLD,PINK,GREEN)
    for i,(x,col) in enumerate(zip(xs,colors)):
        if i==0:package(s,x+25,217,58,col,True,False)
        elif i<4:
            s.cube(x,214,47,66,18,col)
            for r in range(3):
                for c in range(3):s.rect(x+7+c*11,164+r*12,7,7,GOLD if (r,c)==(1,1) else "#17424e",col,.5,1)
        else:dimm(s,x+1,111,34,104,col,5)
        if i<4:
            s.trace([(x+57,184),(xs[i+1]-4,184)],col,2.1)
    if alternate:
        # A return path highlights the cache-line fill from DRAM to L1.
        s.path([(392,225),(392,238),(160,238),(157,218)],GREEN,2.5,"7 7",.9,True)
        s.circle(276,238,4,GREEN,WHITE,.6,1,"atlas-motion bit")
    else:
        s.path([(392,217),(392,235),(75,235),(77,219)],PINK,2.2,"7 8",.8,True)
    return s


ORDINARY=[
("cpu-001-system-overview","CPU-001 — Processeur dans un ordinateur","Package CPU, DIMM, carte graphique à ventilateurs, SSD M.2 et carte mère reliés par leurs chemins de données.","processeur ordinateur RAM GPU SSD",cpu_overview),
("cpu-013-alu-addition","CPU-013 — ALU et addition entière","Deux opérandes binaires traversent un additionneur à quatre colonnes; retenues et résultat apparaissent sur les bus.","ALU addition bits retenue resultat",alu_scene),
("cpu-019-simd-lanes","CPU-019 — Unité vectorielle SIMD","Une instruction distribue plusieurs paires de valeurs dans quatre voies parallèles.","SIMD instruction voies vectorielles",simd_scene),
("cpu-029-branch-prediction","CPU-029 — Prédiction de branchement","Compteurs et table de cibles guident une anticipation; la résolution confirme ou corrige la voie.","prediction branchement BTB",branch_scene),
("cpu-032-l1-data-cache","CPU-032 — Cache L1 de données","Le cœur compare une étiquette d'adresse puis lit une ligne dans le tableau de données L1.","cache L1 donnees hit ligne",l1_cache_scene),
("cpu-039-mesi-coherence","CPU-039 — Cohérence MESI entre caches","Les états M, E, S et I appartiennent à des lignes de cache; les messages gardent les copies cohérentes.","MESI Modified Exclusive Shared Invalid",mesi_scene),
("cpu-042-smt-threads","CPU-042 — SMT et partage des ressources","Deux contextes de threads alimentent un cœur physique et partagent des unités d'exécution.","SMT threads coeur ressources partagees",smt_scene),
("cpu-064-memory-channels","CPU-064 — Contrôleur mémoire et canaux DDR","Un contrôleur mémoire dessert deux canaux distincts allant vers des modules DIMM.","controleur memoire canaux DDR DIMM",memory_scene),
("cpu-073-turbo-boost","CPU-073 — Turbo et boost par cœur","Un cœur peut recevoir un boost si la charge, la puissance et la température le permettent.","turbo boost coeur frequence",boost_scene),
("cpu-087-thermal-throttling","CPU-087 — Throttling thermique","Sonde et dissipateur surveillent la chaleur; la protection peut réduire la fréquence.","throttling thermique sonde frequence",throttling_scene),
]
COMPARISONS=[
("cpu-002-package","CPU-002 — Boîtier et couches internes","Vue éclatée isométrique du capot thermique, du die, du substrat et des contacts.","package die substrat dissipateur isometrique",package_comparison,False,"isometrique"),
("cpu-002-package","CPU-002 — Package en coupe","Coupe isométrique du package : die, connexions, substrat et dissipateur sont séparés pour être lisibles.","package die substrat coupe",package_comparison,True,"isometrique-detail"),
("cpu-025-pipeline","CPU-025 — Pipeline classique en cinq étapes","Modèle pédagogique IF, ID, EX, MEM et WB en projection isométrique.","pipeline cinq etapes isometrique",pipeline_comparison,False,"isometrique"),
("cpu-025-pipeline","CPU-025 — Aléas et transfert direct","Une voie de bypass transmet un résultat à l'étape dépendante; le pipeline reste un modèle pédagogique.","pipeline alea transfert direct isometrique",pipeline_comparison,True,"isometrique-detail"),
("cpu-035-cache-miss","CPU-035 — Parcours d'un défaut de cache","La requête manquante progresse de L1 vers les niveaux lointains et la RAM.","defaut cache L1 L2 L3 RAM isometrique",cache_miss_comparison,False,"isometrique"),
("cpu-035-cache-miss","CPU-035 — Retour de ligne après défaut","Une ligne est transférée de la mémoire vers les niveaux de cache proches du cœur.","defaut cache retour ligne isometrique",cache_miss_comparison,True,"isometrique-detail"),
]


def main():
    OUT.mkdir(parents=True,exist_ok=True);entries=[]
    for ident,title,desc,trigger,build in ORDINARY:
        (OUT/f"{ident}.svg").write_text(document(ident,title,desc,build()),encoding="utf-8")
        meta={"id":ident,"title_fr":title,"domain_id":"processor","description_fr":desc,"triggers":[trigger],"svg":f"holograms/{ident}.svg","research_report":"../../../docs/reports/PHASE-3-REDESIGN-RESEARCH.md"}
        (OUT/f"{ident}.json").write_text(json.dumps(meta,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
        entries.append({"metadata":f"holograms/{ident}.json","svg":f"holograms/{ident}.svg"})
    for base,title,desc,trigger,build,alt,suffix in COMPARISONS:
        ident=f"{base}-{suffix}"
        (OUT/f"{ident}.svg").write_text(document(ident,title,desc,build(alt)),encoding="utf-8")
        meta={"id":ident,"title_fr":title,"domain_id":"processor","description_fr":desc,"triggers":[trigger],"svg":f"holograms/{ident}.svg","research_report":"../../../docs/reports/PHASE-3-REDESIGN-RESEARCH.md"}
        (OUT/f"{ident}.json").write_text(json.dumps(meta,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
        entries.append({"metadata":f"holograms/{ident}.json","svg":f"holograms/{ident}.svg"})
    manifest={"domain_id":"processor","version":"0.4.0","redesign_research":"../../docs/reports/PHASE-3-REDESIGN-RESEARCH.md","holograms":entries}
    (ROOT/"domains/001-processeur/manifest.json").write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(f"Generated {len(entries)} corrected isometric pilot drawings")

if __name__=="__main__":main()
