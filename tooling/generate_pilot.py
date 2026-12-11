#!/usr/bin/env python3
"""Generate the original, deterministic 16-visual processor pilot SVG set."""
from __future__ import annotations

import json
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "domains" / "001-processeur" / "holograms"

CYAN = "#54e6e8"
BLUE = "#4f91ff"
GOLD = "#ffbf69"
PINK = "#ff70b5"
INK = "#09212c"
FRONT = "#0c4051"
SIDE = "#082d3b"
TOP = "#2cb6c2"
PALE = "#c8faff"


class Scene:
    def __init__(self) -> None:
        self.parts: list[str] = []

    @staticmethod
    def _attrs(attrs: dict[str, object]) -> str:
        return " ".join(f'{key.replace("_", "-")}="{escape(str(value), {chr(34): "&quot;"})}"' for key, value in attrs.items() if value is not None)

    def raw(self, markup: str) -> None:
        self.parts.append(markup)

    def polygon(self, points: list[tuple[float, float]], fill: str, stroke: str = "#79eaf0", width: float = 1.3, opacity: float = 1.0, extra: str = "") -> None:
        points_text = " ".join(f"{x:g},{y:g}" for x, y in points)
        self.parts.append(f'<polygon points="{points_text}" fill="{fill}" stroke="{stroke}" stroke-width="{width:g}" opacity="{opacity:g}" {extra}/>')

    def path(self, points: list[tuple[float, float]], stroke: str = CYAN, width: float = 2.0, dash: str | None = None, opacity: float = 1.0, motion: bool = False, fill: str = "none", close: bool = False) -> None:
        if not points:
            return
        d = f"M {points[0][0]:g} {points[0][1]:g} " + " ".join(f"L {x:g} {y:g}" for x, y in points[1:]) + (" Z" if close else "")
        dash_attr = f' stroke-dasharray="{dash}"' if dash else ""
        cls = ' class="atlas-motion"' if motion else ""
        self.parts.append(f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{width:g}" stroke-linecap="round" stroke-linejoin="round" opacity="{opacity:g}"{dash_attr}{cls}/>')

    def line(self, x1: float, y1: float, x2: float, y2: float, stroke: str = CYAN, width: float = 1.5, dash: str | None = None, opacity: float = 1.0, motion: bool = False) -> None:
        dash_attr = f' stroke-dasharray="{dash}"' if dash else ""
        cls = ' class="atlas-motion"' if motion else ""
        self.parts.append(f'<line x1="{x1:g}" y1="{y1:g}" x2="{x2:g}" y2="{y2:g}" stroke="{stroke}" stroke-width="{width:g}" stroke-linecap="round" opacity="{opacity:g}"{dash_attr}{cls}/>')

    def rect(self, x: float, y: float, w: float, h: float, fill: str = "none", stroke: str = CYAN, width: float = 1.2, rx: float = 0, opacity: float = 1.0, cls: str = "") -> None:
        class_attr = f' class="{cls}"' if cls else ""
        self.parts.append(f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{rx:g}" fill="{fill}" stroke="{stroke}" stroke-width="{width:g}" opacity="{opacity:g}"{class_attr}/>')

    def circle(self, cx: float, cy: float, r: float, fill: str = CYAN, stroke: str = "#c8faff", width: float = 1.0, opacity: float = 1.0, motion: bool = False) -> None:
        cls = ' class="atlas-motion"' if motion else ""
        self.parts.append(f'<circle cx="{cx:g}" cy="{cy:g}" r="{r:g}" fill="{fill}" stroke="{stroke}" stroke-width="{width:g}" opacity="{opacity:g}"{cls}/>')

    def ellipse(self, cx: float, cy: float, rx: float, ry: float, fill: str, opacity: float = 1.0) -> None:
        self.parts.append(f'<ellipse cx="{cx:g}" cy="{cy:g}" rx="{rx:g}" ry="{ry:g}" fill="{fill}" opacity="{opacity:g}"/>')

    def simple_cube(self, x: float, y: float, w: float, h: float, depth: float, accent: str = CYAN, alpha: float = 1.0) -> None:
        dx, dy = depth * .48, depth * .27
        flt, frt = (x, y - h), (x + w, y - h)
        brt, blt = (x + w + dx, y - h - dy), (x + dx, y - h - dy)
        flb, frb = (x, y), (x + w, y)
        brb = (x + w + dx, y - dy)
        self.polygon([flt, frt, brt, blt], TOP, accent, 1.05, alpha)
        self.polygon([frt, frb, brb, brt], SIDE, accent, 1.05, alpha)
        self.polygon([flt, frt, frb, flb], FRONT, accent, 1.1, alpha)

    def cube(self, x: float, y: float, w: float, h: float, depth: float, accent: str = CYAN, alpha: float = 1.0, perspective: bool = False, vanishing: tuple[float, float] = (240, 65)) -> None:
        """Draw one shaded cuboid; x,y is the lower-left front corner."""
        if perspective:
            vx, vy = vanishing
            strength = min(.18, depth / 320)
            def back(px: float, py: float) -> tuple[float, float]:
                return (px + (vx - px) * strength, py + (vy - py) * strength)
            flt, frt = (x, y - h), (x + w, y - h)
            blt, brt = back(*flt), back(*frt)
            flb, frb = (x, y), (x + w, y)
            blb, brb = back(*flb), back(*frb)
            self.polygon([flt, frt, brt, blt], TOP, accent, 1.2, alpha)
            self.polygon([frt, frb, brb, brt], SIDE, accent, 1.25, alpha)
            self.polygon([flt, frt, frb, flb], FRONT, accent, 1.35, alpha)
            self.line(*flt, *blt, stroke=PALE, width=1, opacity=.65 * alpha)
            self.line(*frt, *brt, stroke=PALE, width=1, opacity=.65 * alpha)
        else:
            dx, dy = depth * .48, depth * .27
            flt, frt = (x, y - h), (x + w, y - h)
            brt, blt = (x + w + dx, y - h - dy), (x + dx, y - h - dy)
            flb, frb = (x, y), (x + w, y)
            brb, blb = (x + w + dx, y - dy), (x + dx, y - dy)
            self.polygon([flt, frt, brt, blt], TOP, accent, 1.2, alpha)
            self.polygon([frt, frb, brb, brt], SIDE, accent, 1.25, alpha)
            self.polygon([flt, frt, frb, flb], FRONT, accent, 1.35, alpha)
            self.line(*flt, *blt, stroke=PALE, width=1, opacity=.65 * alpha)
            self.line(*frt, *brt, stroke=PALE, width=1, opacity=.65 * alpha)
        # A compact illuminated inset separates the volume from a flat icon.
        ix = x + w * .16
        iy = y - h * .69
        self.rect(ix, iy, w * .54, max(4, h * .12), accent, accent, .5, rx=2, opacity=.66 * alpha)
        self.circle(x + w * .82, y - h * .36, max(2, min(4, w * .045)), GOLD, PALE, .6, .86 * alpha)

    def ground(self, cx: float = 240, cy: float = 244, rx: float = 174, ry: float = 21) -> None:
        self.ellipse(cx, cy, rx, ry, "#123f50", .42)
        self.ellipse(cx, cy + 1, rx * .72, ry * .55, "#040e16", .46)

    def cable(self, points: list[tuple[float, float]], color: str = CYAN, width: float = 2.0, motion: bool = True, opacity: float = 1.0) -> None:
        self.path(points, stroke=color, width=width, dash="8 8", opacity=opacity, motion=motion)
        for x, y in (points[0], points[-1]):
            self.circle(x, y, 2.2, color, color, .4, .9)

    def output(self) -> str:
        return "\n".join(self.parts)


def defs() -> str:
    return '''<defs>
<linearGradient id="board" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#163d4b"/><stop offset="1" stop-color="#071822"/></linearGradient>
<linearGradient id="die" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#a8ffff"/><stop offset=".45" stop-color="#38d7df"/><stop offset="1" stop-color="#176278"/></linearGradient>
<radialGradient id="halo"><stop stop-color="#31dbe4" stop-opacity=".36"/><stop offset="1" stop-color="#31dbe4" stop-opacity="0"/></radialGradient>
</defs>
<style>
@keyframes signal-flow { from { stroke-dashoffset: 0; opacity: .58; } to { stroke-dashoffset: -32; opacity: 1; } }
.atlas-motion { animation: signal-flow 2.2s linear infinite; }
.atlas-motion-off .atlas-motion { animation: none !important; }
</style>'''


def document(ident: str, title: str, description: str, scene: Scene) -> str:
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 300" preserveAspectRatio="xMidYMid meet" data-safe-margin="8%">
<title>{escape(title)}</title><desc>{escape(description)}</desc>
{defs()}
<ellipse cx="240" cy="154" rx="190" ry="120" fill="url(#halo)" opacity=".42"/>
{scene.output()}
</svg>
'''


def base_board(s: Scene) -> None:
    s.polygon([(74, 201), (326, 201), (388, 165), (136, 165)], "url(#board)", "#286879", 1.6)
    s.polygon([(74, 201), (326, 201), (326, 216), (74, 216)], "#071721", "#235a68", 1.2)
    s.polygon([(326, 201), (388, 165), (388, 180), (326, 216)], "#06131c", "#235a68", 1.2)
    for i in range(5):
        y = 174 + i * 6
        s.path([(96, y + 28), (133, y + 7), (160, y + 7)], stroke="#2c7685", width=1.2, opacity=.58)
    for x in (105, 130, 350, 370):
        s.circle(x, 195 if x < 200 else 177, 2.1, GOLD, GOLD, .5, .8)


def cpu_overview() -> Scene:
    s = Scene(); base_board(s); s.ground(242, 230, 154, 15)
    # socket and layered processor package
    s.cube(174, 180, 94, 28, 32, accent=GOLD)
    s.cube(185, 151, 72, 14, 22, accent=CYAN)
    s.cube(194, 135, 50, 10, 14, accent=PALE)
    # RAM, graphics block, storage and external IO are deliberately distinct silhouettes.
    s.cube(78, 152, 24, 73, 12, accent=BLUE)
    for yy in (94, 113, 132):
        s.rect(84, yy, 12, 5, "#89c7ff", "#c8faff", .5, rx=2)
    s.cube(297, 173, 54, 39, 25, accent=PINK)
    for k in range(3): s.rect(306 + 13*k, 146, 7, 5, GOLD, GOLD, .3, rx=1)
    s.cube(319, 110, 38, 22, 18, accent=GOLD)
    s.cube(105, 112, 34, 18, 15, accent=CYAN)
    s.cable([(138, 166), (158, 166), (176, 158)], CYAN, 2.2)
    s.cable([(267, 164), (282, 164), (296, 158)], PINK, 2.2)
    s.cable([(258, 140), (287, 132), (318, 120)], GOLD, 1.8)
    s.cable([(181, 172), (155, 154), (139, 128)], BLUE, 1.8)
    for j in range(6): s.circle(185+j*13, 188, 2.2, GOLD, GOLD, .3, .85, motion=(j%2==0))
    return s


def alu_scene() -> Scene:
    s=Scene(); s.ground(240, 240, 160, 20)
    s.cube(67, 150, 48, 40, 16, accent=BLUE)
    s.cube(67, 214, 48, 40, 16, accent=PINK)
    # four luminous bit cells on each operand
    for yy,col in ((126,BLUE),(190,PINK)):
        for i in range(4):
            x=75+i*9
            s.rect(x, yy, 6, 8, col, PALE, .65, rx=1, opacity=.9 if i in (0,2) else .45)
    s.cube(174, 178, 92, 62, 30, accent=CYAN)
    # carry ladder on the front face
    for i in range(4):
        x=186+i*17
        s.circle(x, 155, 4, GOLD if i==0 else "#196574", GOLD, .8)
        s.line(x, 159, x, 177, GOLD, 1.2, opacity=.72)
    s.cube(326, 167, 52, 48, 20, accent=GOLD)
    s.cable([(116,152),(145,152),(161,170),(174,178)], BLUE, 2.5)
    s.cable([(116,211),(145,211),(161,195),(174,190)], PINK, 2.5)
    s.cable([(266,185),(298,185),(326,183)], GOLD, 2.8)
    s.path([(289,203),(304,203),(304,225),(284,225)], stroke=GOLD, width=1.5, dash="3 5", motion=True)
    return s


def simd_scene() -> Scene:
    s=Scene(); s.ground(241, 247, 163, 16)
    s.cube(62, 172, 53, 48, 20, accent=GOLD)
    # one instruction fan-out to four visible parallel vector lanes
    for i,y in enumerate((83,124,165,206)):
        s.simple_cube(174, y+20, 31, 17, 9, accent=BLUE, alpha=.8)
        s.simple_cube(214, y+20, 31, 17, 9, accent=PINK, alpha=.78)
        s.simple_cube(270, y+20, 35, 17, 9, accent=CYAN, alpha=.92)
        s.path([(147,161),(158,161),(158,y+8),(173,y+8)], stroke=GOLD, width=1.5, opacity=.7)
        s.cable([(158,y+8),(170,y+8),(174,y+8)], BLUE if i%2==0 else PINK, 1.5)
        s.cable([(245,y+8),(258,y+8),(270,y+8)], CYAN, 1.6)
        s.rect(318, y+1, 13, 14, "#174353", "#68dce6", .8, rx=2)
        s.line(322,y+4,327,y+4,GOLD,1.1)
    s.cube(120, 173, 31, 18, 9, accent=GOLD)
    for x in (129,137,145): s.circle(x,155,2,GOLD,GOLD,.3,.8)
    return s


def branch_scene() -> Scene:
    s=Scene(); s.ground(241, 238, 158, 18)
    s.cube(63, 167, 55, 47, 22, accent=BLUE)
    s.cube(158, 143, 69, 43, 25, accent=GOLD)
    s.cube(286, 101, 49, 36, 18, accent=CYAN, alpha=.96)
    s.cube(286, 218, 49, 36, 18, accent=PINK, alpha=.45)
    s.path([(118,184),(140,184),(153,163),(158,163)], stroke=BLUE, width=2.4)
    s.cable([(227,163),(244,163),(255,116),(286,116)], CYAN, 3.0)
    s.path([(227,166),(245,166),(257,231),(286,231)], stroke="#a4517d", width=1.8, dash="4 6", opacity=.45)
    s.circle(250,163,7,GOLD,PALE,1.1,1,motion=True)
    s.circle(347,116,3,CYAN,CYAN,.5,.9,motion=True)
    s.circle(347,231,3,PINK,PINK,.5,.35)
    # prediction table: tiny history columns beside the predictor
    for i,h in enumerate((12,21,9,25,16)):
        s.rect(167+i*10, 119-h, 6, h, BLUE if i<3 else GOLD, "#a9eaff", .5, rx=1, opacity=.72)
    return s


def l1_cache_scene() -> Scene:
    s=Scene(); s.ground(242, 241, 163, 19)
    s.cube(56, 174, 52, 48, 20, accent=BLUE)
    s.cube(359, 179, 43, 39, 16, accent=GOLD, alpha=.76)
    # cache bank body and individual set/way cells
    s.cube(157, 196, 152, 70, 35, accent=CYAN)
    for row in range(3):
        for col in range(5):
            x=168+col*24; y=143+row*13
            fill=GOLD if (row,col)==(1,3) else ("#154d5c" if (row+col)%2 else "#0d3543")
            s.rect(x,y,19,9,fill, "#72cdd5", .65, rx=1, opacity=.94)
    s.path([(110,174),(131,174),(148,161),(160,161)], stroke=BLUE, width=2)
    s.cable([(309,168),(331,168),(345,177),(359,177)], GOLD, 2.4)
    s.path([(198,218),(198,231),(266,231),(266,218)], stroke=CYAN, width=1.3, dash="3 4", opacity=.85)
    for x in (250,257,264): s.circle(x,158,2,CYAN,CYAN,.3,.9,motion=True)
    return s


def mesi_scene() -> Scene:
    s=Scene(); s.ground(241, 241, 156, 17)
    # four physically separate private caches around a shared memory fabric
    positions=[(78,103),(290,103),(78,218),(290,218)]
    colors=[GOLD,CYAN,BLUE,PINK]
    for i,((x,y),col) in enumerate(zip(positions,colors)):
        s.cube(x,y,48,35,17,accent=col,alpha=.92)
        # state tiles are unique state markers, not text glyphs
        for j in range(3): s.rect(x+8+j*10,y-18,7,8,col if j==(i%3) else "#1a4350",PALE,.45,rx=1,opacity=.9 if j==(i%3) else .58)
    s.cube(185, 173, 77, 51, 24, accent=GOLD)
    for x,y in ((125,122),(286,123),(126,203),(286,202)):
        s.path([(x,y),(162,148),(185,159)],stroke="#318c9d",width=1.4,opacity=.75)
    s.cable([(127,122),(162,145),(185,159),(223,154),(287,122)], GOLD, 2)
    s.cable([(126,202),(161,180),(185,170),(223,177),(287,202)], CYAN, 1.8, opacity=.8)
    s.circle(223,158,5,GOLD,PALE,.8,1,motion=True)
    return s


def smt_scene() -> Scene:
    s=Scene(); s.ground(241, 244, 155, 17)
    # one core shell encloses two thread contexts and shared execution resources
    s.polygon([(91,202),(322,202),(377,171),(146,171)],"#0a2532","#55b9c4",1.5,.92)
    s.polygon([(91,202),(322,202),(322,216),(91,216)],"#071720","#245864",1.1,.92)
    s.simple_cube(174, 187, 107, 47, 25, accent=CYAN)
    for i,col in enumerate((BLUE,PINK)):
        y=91+i*54
        s.cube(72,y+27,44,25,12,accent=col,alpha=.9)
        s.path([(116,y+17),(139,y+17),(154,y+27),(174,y+27)],stroke=col,width=2,dash="5 5",opacity=.88,motion=True)
    for row,col in enumerate((BLUE,PINK)):
        for j in range(3): s.rect(190+j*23,147+row*16,15,8,col,PALE,.6,rx=2,opacity=.82)
    s.cube(315, 140, 48, 38, 18, accent=GOLD)
    s.cable([(281,164),(299,164),(315,157)], GOLD, 2.3)
    s.path([(207,146),(207,173)],stroke=BLUE,width=1.5,opacity=.8)
    s.path([(237,146),(237,173)],stroke=PINK,width=1.5,opacity=.8)
    return s


def memory_scene() -> Scene:
    s=Scene(); s.ground(239, 244, 162, 19)
    s.cube(61, 176, 58, 47, 20, accent=GOLD)
    # two wide channels with tall DDR sticks; ribs and contacts are individually drawn
    for chan,y,col in ((0,103,BLUE),(1,198,CYAN)):
        s.cube(158,y+16,38,24,13,accent=col)
        for idx,x in enumerate((232,294,356)):
            s.simple_cube(x,y+54,24,63,13,accent=col,alpha=.87 if idx<2 else .72)
            for k in range(5): s.line(x+5+k*3,y+3,x+5+k*3,y+45,col,1,opacity=.55)
            for k in range(4): s.rect(x+4+k*5,y+55,3,5,GOLD,GOLD,.4,rx=1,opacity=.85)
        s.path([(119,182),(140,182),(151,y+25),(158,y+25)],stroke=col,width=2)
        s.cable([(196,y+26),(214,y+26),(224,y+50),(232,y+50)],col,2.3)
        s.path([(196,y+31),(217,y+31),(225,y+64),(356,y+64)],stroke=col,width=1.1,dash="3 6",opacity=.56)
    s.cube(157, 151, 38, 24, 13, accent=PINK, alpha=.75)
    return s


def boost_scene() -> Scene:
    s=Scene(); s.ground(240, 242, 160, 17)
    # four cores on one package, one core enters a visible higher power state
    s.polygon([(72,203),(331,203),(388,171),(129,171)],"url(#board)","#397e88",1.3)
    for i,(x,y) in enumerate(((111,155),(183,155),(255,155),(327,155))):
        col=GOLD if i==1 else CYAN
        s.cube(x,y,34,39 if i==1 else 31,16,accent=col,alpha=1 if i==1 else .66)
        s.ellipse(x+22,y-54 if i==1 else y-44,18,22,"none",.85)
        s.circle(x+22,y-54 if i==1 else y-44,16,"none",col,1.6,.78,motion=(i==1))
        for k in range(3):
            yy=y-68+k*8 if i==1 else y-52+k*6
            s.line(x+16,yy,x+28,yy,col,1.4,opacity=.7)
    s.cube(178, 219, 95, 21, 25, accent=GOLD, alpha=.82)
    s.cable([(194,102),(216,88),(238,101)],GOLD,2.4)
    s.path([(216,87),(236,74),(248,90)],stroke=GOLD,width=2.1,motion=True)
    for a in range(5):
        s.circle(128+a*12,220,2,GOLD,GOLD,.3,.6)
    return s


def throttling_scene() -> Scene:
    s=Scene(); s.ground(241, 244, 160, 18)
    s.cube(151, 196, 149, 53, 37, accent=CYAN)
    # heat plume rises from the die; airflow and speed reduce after the thermal limit
    for i in range(4):
        x=180+i*31
        s.path([(x,134),(x-6,121),(x+3,108),(x-2,94)],stroke=GOLD,width=2.2,opacity=.72,motion=(i==1))
    s.circle(224,91,23,"url(#halo)",GOLD,1,.7)
    s.circle(224,91,8,GOLD,PALE,.8,.95,motion=True)
    # throttle gate with a stepped opening
    s.cube(66, 153, 47, 41, 17, accent=PINK)
    s.cube(357, 161, 42, 34, 16, accent=BLUE)
    s.path([(113,174),(145,174),(160,174)],stroke=PINK,width=3,dash="6 5",motion=True)
    s.path([(300,179),(329,179),(357,179)],stroke=BLUE,width=1.7,dash="2 8",opacity=.65,motion=True)
    s.rect(157,169,13,28,GOLD,GOLD,.8,rx=3)
    s.line(163,174,163,192,INK,2)
    s.cable([(190,226),(214,226),(231,231),(263,231)],CYAN,1.6,opacity=.8)
    return s


def package_comparison(perspective: bool) -> Scene:
    s=Scene(); s.ground(240, 244, 145, 16)
    cube=lambda x,y,w,h,d,col,alpha=1: s.cube(x,y,w,h,d,col,alpha,perspective,(240,58))
    # Same four exploded layers in both projections: lid, silicon die, substrate, contacts.
    cube(143,91,145,22,42,BLUE,.84)
    for i in range(5): s.line(156+i*25,71,156+i*25,58,GOLD,1.2,opacity=.72)
    cube(164,143,103,18,32,CYAN,.96)
    s.rect(185,119,61,7,"url(#die)",PALE,.9,rx=2)
    for i in range(4): s.circle(193+i*15,122,2.3,GOLD,GOLD,.4,.85)
    cube(126,202,174,22,52,GOLD,.88)
    for i in range(7): s.rect(140+i*21,181,11,7,BLUE,PALE,.6,rx=1)
    # tiny contact balls suggest the underside without turning it into a flat label.
    for row in range(2):
        for col in range(7): s.circle(147+col*22,row*9+211,2.5,GOLD,PALE,.4,.82)
    s.cable([(219,88),(219,119),(214,140),(214,168),(218,198)],CYAN,2.2)
    s.path([(251,140),(272,165),(272,190)],stroke=GOLD,width=1.4,dash="3 5",opacity=.82,motion=True)
    return s


def pipeline_comparison(perspective: bool) -> Scene:
    s=Scene(); s.ground(239, 238, 166, 17)
    labels=[BLUE,CYAN,GOLD,PINK,"#7df0b7"]
    # Five distinct, ordered stations; the traveling pulse makes overlap explicit.
    for i,col in enumerate(labels):
        scale=1-.035*i if perspective else 1
        w=48*scale; h=35*scale; d=18*scale
        x=48+i*75+(1-scale)*20
        y=165+i*8
        s.cube(x,y,w,h,d,col,.94,perspective,(240,62))
        for k in range(3): s.circle(x+12+k*12,y-h-8,2.1,col,PALE,.4,.85)
        if i<4:
            s.cable([(x+w+8,y-18),(x+w+19,y-18),(x+w+28,y-13)],labels[i],1.8,opacity=.82)
    # backward paths show simultaneous in-flight work in adjacent stages
    s.path([(83,217),(150,224),(225,231),(301,238),(372,245)],stroke="#b6f6f5",width=1.2,dash="3 7",opacity=.48)
    s.circle(135,222,3,CYAN,CYAN,.4,.85,motion=True)
    return s


def cache_miss_comparison(perspective: bool) -> Scene:
    s=Scene(); s.ground(240, 241, 165, 17)
    specs=[(48,143,58,42,18,BLUE),(132,157,58,42,22,CYAN),(218,172,58,42,27,GOLD),(304,188,58,42,32,PINK)]
    names=["core","L1","L2","L3/RAM"]
    for i,(x,y,w,h,d,col) in enumerate(specs):
        scale=1-.045*i if perspective else 1
        xx=x+(1-scale)*20; yy=y+(1-scale)*10
        s.cube(xx,yy,w*scale,h*scale,d*scale,col,.9,perspective,(236,63))
        # level-depth markers: one, two, three, then a wider row of memory cells
        for dot in range(i+1): s.circle(xx+9+dot*8,yy-h*scale-8,2,col,PALE,.3,.82)
        if i<3:
            nx,ny,nw,nh,nd,_=specs[i+1]
            nscale=1-.045*(i+1) if perspective else 1
            s.cable([(xx+w*scale+3,yy-h*scale*.5),(nx+(1-nscale)*20,ny-h*scale*.5)],col,2.1,opacity=.88)
    s.cable([(82,203),(101,203),(113,180),(127,180)],CYAN,2.2)
    s.path([(183,185),(199,185),(207,188),(219,188)],GOLD,1.6,dash="3 5",opacity=.9,motion=True)
    # RAM response travels back toward the core on a separate lower path.
    s.path([(390,211),(391,244),(111,244),(91,215)],PINK,2,dash="6 7",opacity=.75,motion=True)
    s.circle(257,244,3,GOLD,GOLD,.4,.9,motion=True)
    return s


ORDINARY = [
    ("cpu-001-system-overview", "CPU-001 — Le processeur dans un ordinateur complet", "Vue en volume du processeur relié à la mémoire, au GPU, au stockage et aux entrées-sorties; les lignes lumineuses suivent les échanges.", "processeur dans un ordinateur", cpu_overview),
    ("cpu-013-alu-addition", "CPU-013 — ALU et addition entière", "Deux opérandes entrent dans l'ALU; les cellules figurent les bits, la retenue circule vers le résultat.", "ALU addition entiere", alu_scene),
    ("cpu-019-simd-lanes", "CPU-019 — Unité vectorielle SIMD", "Une instruction est distribuée simultanément vers quatre voies de calcul qui traitent plusieurs valeurs.", "unite vectorielle SIMD", simd_scene),
    ("cpu-029-branch-prediction", "CPU-029 — Prédiction de branchement", "Le prédicteur choisit une route probable; le chemin lumineux est anticipé et l'autre reste atténué.", "prediction de branchement", branch_scene),
    ("cpu-032-l1-data-cache", "CPU-032 — Cache L1 de données", "La petite mémoire proche du cœur conserve une ligne de données et la renvoie rapidement à l'unité de calcul.", "cache L1 donnees", l1_cache_scene),
    ("cpu-039-mesi-coherence", "CPU-039 — Cohérence MESI entre caches", "Quatre caches privés échangent des états et des signaux autour d'une interconnexion partagée.", "coherence MESI caches", mesi_scene),
    ("cpu-042-smt-threads", "CPU-042 — SMT et partage des ressources", "Deux contextes de threads traversent le même cœur et se relaient sur des unités d'exécution communes.", "SMT threads coeur", smt_scene),
    ("cpu-064-memory-channels", "CPU-064 — Contrôleur mémoire et canaux DDR", "Le contrôleur relie deux canaux parallèles à plusieurs barrettes DDR; les voies parallèles augmentent le débit.", "controleur memoire canaux DDR", memory_scene),
    ("cpu-073-turbo-boost", "CPU-073 — Turbo et boost par cœur", "Un cœur accélère davantage que ses voisins lorsque les limites de température et de puissance le permettent.", "turbo boost par coeur", boost_scene),
    ("cpu-087-thermal-throttling", "CPU-087 — Throttling thermique", "La chaleur monte depuis le die; une limite réduit le débit des signaux pour protéger le processeur.", "throttling thermique", throttling_scene),
]

COMPARISONS = [
    ("cpu-002-package", "CPU-002 — Boîtier et couches internes", "Vue éclatée du couvercle, du die, du substrat et des contacts, en projection isométrique.", "boitier couches processeur isometrique", package_comparison, False, "isometrique"),
    ("cpu-002-package", "CPU-002 — Boîtier et couches internes", "Même vue éclatée du couvercle, du die, du substrat et des contacts, en perspective légère à un point de fuite.", "boitier couches processeur perspective", package_comparison, True, "perspective"),
    ("cpu-025-pipeline", "CPU-025 — Pipeline en cinq étapes", "Cinq étages en volume montrent plusieurs instructions en cours d'avancement dans le pipeline, en projection isométrique.", "pipeline cinq etapes isometrique", pipeline_comparison, False, "isometrique"),
    ("cpu-025-pipeline", "CPU-025 — Pipeline en cinq étapes", "Même pipeline en cinq étapes et même contenu, en perspective légère à un point de fuite.", "pipeline cinq etapes perspective", pipeline_comparison, True, "perspective"),
    ("cpu-035-cache-miss", "CPU-035 — Parcours d'un défaut de cache", "Une requête descend de L1 vers L2, L3 et la mémoire, puis la réponse repart vers le cœur; projection isométrique.", "defaut cache L1 L2 L3 RAM isometrique", cache_miss_comparison, False, "isometrique"),
    ("cpu-035-cache-miss", "CPU-035 — Parcours d'un défaut de cache", "Même parcours de défaut de L1 à L2, L3 et RAM, en perspective légère à un point de fuite.", "defaut cache L1 L2 L3 RAM perspective", cache_miss_comparison, True, "perspective"),
]


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    entries: list[dict[str, str]] = []
    for ident, title, desc, trigger, build in ORDINARY:
        scene = build()
        svg = document(ident, title, desc, scene)
        (OUT / f"{ident}.svg").write_text(svg, encoding="utf-8")
        meta = {"id": ident, "title_fr": title, "domain_id": "processor", "description_fr": desc,
                "triggers": [trigger], "svg": f"holograms/{ident}.svg"}
        (OUT / f"{ident}.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        entries.append({"metadata": f"holograms/{ident}.json", "svg": f"holograms/{ident}.svg"})
    for base_id, title, desc, trigger, build, perspective, projection in COMPARISONS:
        ident = f"{base_id}-{projection}"
        scene = build(perspective)
        svg = document(ident, title + (" — perspective" if perspective else " — isométrie"), desc, scene)
        (OUT / f"{ident}.svg").write_text(svg, encoding="utf-8")
        meta = {"id": ident, "title_fr": title + (" (perspective)" if perspective else " (isométrie)"),
                "domain_id": "processor", "description_fr": desc, "triggers": [trigger],
                "svg": f"holograms/{ident}.svg"}
        (OUT / f"{ident}.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        entries.append({"metadata": f"holograms/{ident}.json", "svg": f"holograms/{ident}.svg"})
    manifest = {"domain_id": "processor", "version": "0.1.0", "holograms": entries}
    (ROOT / "domains" / "001-processeur" / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Generated {len(entries)} pilot visuals in {OUT}")


if __name__ == "__main__":
    main()
