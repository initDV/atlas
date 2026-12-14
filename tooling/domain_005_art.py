"""Topic-specific illustrations for domain 005; each topic has its own visual grammar."""
from __future__ import annotations

import re


def draw(s, n: int) -> None:
    # SVG-space primitives keep each composition independently art-directed.
    cyan=s.accent; gold="#ffc36b"; mint="#88efbd"; blue="#69a7ff"; white="#eafaff"; coral="#ff837a"; ink="#0b1f2d"
    palette=(cyan,gold,mint,blue,white,coral)
    def line(points,color=cyan,width=2,dash=None,motion=False):
        d="M "+" L ".join(f"{x:.1f} {y:.1f}" for x,y in points)
        extra=f' stroke-dasharray="{dash}"' if dash else ""
        cls=' class="atlas-motion"' if motion else ""
        if motion: s.motion_count+=1
        s.parts.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"{extra}{cls}/>')
    def path(d,color=cyan,width=2,fill="none",dash=None,motion=False):
        # Reduce authored curves/arcs to a clean absolute polyline so the SVG stays
        # inside Atlas' deliberately restricted, auditable path grammar.
        tokens=re.findall(r"[AaCcHhLlMmQqSsTtVvZz]|[-+]?(?:\d*\.\d+|\d+\.?\d*)(?:[eE][-+]?\d+)?",d)
        cmds={"M":2,"L":2,"H":1,"V":1,"C":6,"S":4,"Q":4,"T":2,"A":7}
        pts=[]; cur=(0.0,0.0); start=cur; i=0; cmd=None; closed=False
        while i<len(tokens):
            if tokens[i].isalpha():
                cmd=tokens[i];i+=1
                if cmd in "Zz":
                    cur=start;closed=True;continue
            if cmd is None: raise ValueError(f"bad path data: {d}")
            count=cmds[cmd.upper()]; nums=[float(v) for v in tokens[i:i+count]];i+=count
            if len(nums)!=count: raise ValueError(f"bad path data: {d}")
            u=cmd.upper(); rel=cmd.islower()
            if u=="H": end=(nums[0]+(cur[0] if rel else 0),cur[1])
            elif u=="V": end=(cur[0],nums[0]+(cur[1] if rel else 0))
            else:
                end=(nums[-2]+(cur[0] if rel else 0),nums[-1]+(cur[1] if rel else 0))
            if u=="M": start=end
            if not pts or end!=cur: pts.append(end)
            cur=end
            if u=="M": cmd="l" if rel else "L"
        if pts and closed: pts.append(start)
        if fill!="none" and pts and not closed: pts.append(pts[0])
        d="M "+" L ".join(f"{x:.1f} {y:.1f}" for x,y in pts)
        extra=f' stroke-dasharray="{dash}"' if dash else ""
        cls=' class="atlas-motion"' if motion else ""
        if motion: s.motion_count+=1
        s.parts.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"{extra}{cls}/>')
    def circle(x,y,r,fill="none",stroke=cyan,width=2):
        s.parts.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{width}"/>')
    def ellipse(x,y,rx,ry,fill="none",stroke=cyan,width=2,dash=None):
        extra=f' stroke-dasharray="{dash}"' if dash else ""
        s.parts.append(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{stroke}" stroke-width="{width}"{extra}/>')
    def rect(x,y,w,h,fill="none",stroke=cyan,width=2,r=4,dash=None):
        extra=f' stroke-dasharray="{dash}"' if dash else ""
        s.parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{width}"{extra}/>')
    def poly(points,fill="none",stroke=cyan,width=2):
        ps=" ".join(f"{x},{y}" for x,y in points)
        s.parts.append(f'<polygon points="{ps}" fill="{fill}" stroke="{stroke}" stroke-width="{width}" stroke-linejoin="round"/>')
    def checkbox(x,y,k=0,checked=True):
        rect(x,y,16,16,ink,palette[k%6],1.5,3)
        if checked: path(f"M{x+3} {y+8} l4 4 7 -9",palette[k%6],1.8)
    def lock(x,y,k=0,scale=1):
        col=palette[k%6]
        path(f"M{x+5*scale} {y+14*scale} v{-6*scale} a{7*scale} {7*scale} 0 0 1 {14*scale} 0 v{6*scale}",col,2)
        rect(x,y+14*scale,24*scale,19*scale,"#102c3d",col,2,3)
        circle(x+12*scale,y+22*scale,2*scale,col,col,1)
    def person(x,y,k=0):
        col=palette[k%6];circle(x,y,7,"#102c3d",col,2);path(f"M{x-12} {y+26} q2 -14 12 -14 q10 0 12 14",col,2)
    def arrow(x1,y1,x2,y2,k=0):
        col=palette[k%6];line([(x1,y1),(x2,y2)],col,1.8)
        import math
        a=math.atan2(y2-y1,x2-x1); p=5
        poly([(x2,y2),(x2-p*math.cos(a-.55),y2-p*math.sin(a-.55)),(x2-p*math.cos(a+.55),y2-p*math.sin(a+.55))],col,col,1)
    def bars(x,y,heights,k=0,gap=13):
        for i,h in enumerate(heights): rect(x+i*(gap+8),y-h,8,h,palette[(k+i)%6],palette[(k+i)%6],.8,2)
    def card(x,y,w,h,k=0,rows=3):
        col=palette[k%6];rect(x,y,w,h,"#102b3a",col,1.5,5)
        for j in range(rows):
            yy=y+12+j*11
            line([(x+9,yy),(x+w*(.55+.1*(j%2)),yy)],palette[(k+j+1)%6],1.5)
    # Flat, topic-specific technical illustration; this deliberately contrasts with
    # the block-centric isometric language used by neighbouring domains.
    # 001 — CIA: three distinct security properties orbit one service asset.
    if n==1:
        for i,(x,y) in enumerate(((132,111),(240,82),(348,111))):
            circle(x,y,27,"#102c3d",palette[i],2);circle(x,y,8,palette[i],palette[i],1)
            if i==0: path(f"M{x-10} {y-2} q10 -18 20 0 q-10 19 -20 0",white,1.4)
            elif i==1: poly([(x,y-12),(x+11,y-6),(x+9,y+8),(x,y+14),(x-9,y+8),(x-11,y-6)],"none",white,1.5)
            else: path(f"M{x-12} {y+6} v-8 q12 -18 24 0 v8 M{x-9} {y+6} h18",white,1.6)
        line([(158,108),(212,91),(266,91),(322,108)],white,1.4)

    # 002 — inventory: a rack of individually tracked assets with owner tags.
    elif n==2:
        rect(92,72,296,145,"#0a2230",cyan,2,10)
        for y in (112,157,202):
            line([(105,y),(375,y)],"#46707c",1.4)
        for i,(x,y) in enumerate(((119,82),(177,82),(245,82),(313,82),(128,126),(207,126),(286,126),(151,172),(240,172),(329,172))):
            rect(x,y,35,22,"#123447",palette[i%5],1.2,4)
            circle(x+7,y+7,2,palette[i%5],palette[i%5],1)
        person(91,182,2);line([(103,204),(126,189)],mint,1.7,dash="3 4",motion=True)

    # 003 — classification: nested data envelopes show increasing sensitivity.
    elif n==3:
        for i,(x,y,w,h) in enumerate(((98,88,284,132),(131,105,218,99),(166,123,148,67))):
            poly([(x+18,y),(x+w-18,y),(x+w,y+20),(x+w-16,y+h),(x+16,y+h),(x,y+20)],"#102b3a",palette[i],2)
            line([(x+23,y+25),(x+w-23,y+25)],palette[i],1.4)
        lock(219,143,4,.8)
    # 004 — risk: likelihood-impact field with a threat crossing into consequence.
    elif n==4:
        line([(102,214),(102,82),(379,82)],white,1.5)
        for i in range(1,4):
            line([(102,214-i*31),(379,214-i*31)],"#8fb9c4",1,"3 5")
            line([(102+i*69,82),(102+i*69,214)],"#8fb9c4",1,"3 5")
        poly([(318,100),(342,142),(294,142)],"#371f2b",coral,2);path("M318 112 v14 m0 7 v2",coral,2)
        circle(154,183,6,mint,mint,1);circle(223,151,8,gold,gold,1);circle(285,115,10,coral,coral,1)
        arrow(156,180,279,119,3)
    # 005 — risk treatment: one assessment branches to four explicit decisions.
    elif n==5:
        circle(240,100,26,"#102b3a",gold,2);path("M240 84 l12 12 -12 12 -12 -12z",gold,1.5)
        line([(240,126),(240,150),(117,150),(117,178)],white,1.5)
        line([(240,150),(204,150),(204,178)],white,1.5);line([(240,150),(276,150),(276,178)],white,1.5);line([(240,150),(363,150),(363,178)],white,1.5)
        for i,x in enumerate((117,204,276,363)):
            circle(x,188,10,"#102b3a",palette[i],2);line([(x,198),(x,211)],palette[i],1.4)

    # 006 — threat model: trust zone, protected service and adversary at perimeter.
    elif n==6:
        rect(151,82,184,124,"#0c2938",mint,2,18,"6 5")
        rect(196,116,93,60,"#15364a",blue,2,8);lock(229,126,3,.7)
        poly([(89,97),(111,79),(133,97),(111,115)],"#302431",coral,2)
        path("M133 97 C150 97 150 110 168 110",coral,2,"none","4 4",True)
        for i,y in enumerate((101,128,155,182)):
            circle(350,y,4,palette[i],palette[i],1);line([(335,y),(346,y)],palette[i],1.3)

    # 007 — attack surface: rotating radar with exposed interface pips.
    elif n==7:
        for r in (34,65,96): circle(240,148,r,"none","#91c4d0",1.2)
        line([(240,50),(240,246)],"#91c4d0",1,"4 5");line([(142,148),(338,148)],"#91c4d0",1,"4 5")
        path("M240 148 L322 91 A99 99 0 0 1 335 180 Z",blue,.8,"#69a7ff22")
        line([(240,148),(328,102)],mint,2,"7 4",True)
        for x,y,k in ((180,83,0),(302,109,1),(333,171,2),(204,219,3),(157,166,4)):
            circle(x,y,6,palette[k],"#eafaff",2);line([(x,y),(240,148)],palette[k],1,"2 5")

    # 008 — defense in depth: nested rings, each with a separate gate.
    elif n==8:
        for r,k in ((88,0),(64,1),(39,2)): circle(240,146,r,"none",palette[k],3)
        circle(240,146,17,"#1c4050",white,1.5)
        for ang,k in ((-90,0),(-35,1),(36,2)):
            import math
            x=240+88*math.cos(math.radians(ang));y=146+88*math.sin(math.radians(ang))
            rect(x-7,y-7,14,14,palette[k],palette[k],1,3)
        path("M82 146 H118 M362 146 H398",gold,2,"none","5 4",True)

    # 009 — secure design: a circular life-cycle wheel around a blueprint core.
    elif n==9:
        circle(240,146,80,"none","#91bdc9",2);circle(240,146,50,"#102a39",blue,1.5)
        rect(202,118,76,56,"#102b3a",blue,1.5,3)
        for i in range(4): line([(211,130+i*10),(264-(i%2)*15,130+i*10)],palette[i],1.6)
        for i,(x,y) in enumerate(((240,82),(322,146),(240,214),(158,146))):
            circle(x,y,15,"#0d2532",palette[i],2);circle(x,y,3,palette[i],palette[i],1)
        path("M179 94 A83 83 0 0 1 292 76 M307 185 A82 82 0 0 1 190 218",mint,1.8,"none","5 5",True)

    # 010 — suppliers: a tiered provenance river converging on a product.
    elif n==10:
        for i,(x,y) in enumerate(((93,92),(93,150),(93,207))):
            card(x,y,86,35,i,2)
        rect(303,121,88,67,"#143348",gold,2,7);poly([(347,133),(366,145),(347,157),(328,145)],"none",gold,1.5)
        for i,y in enumerate((110,167,224)):
            path(f"M179 {y} C230 {y} 226 155 303 155",palette[i],1.7,"none","4 4",True)

    # 011 — identity lifecycle: join, role change, suspend, offboard on a timeline.
    elif n==11:
        line([(83,144),(397,144)],white,2)
        for i,x in enumerate((103,194,286,377)):
            circle(x,144,20,"#102d3b",palette[i],2)
            if i==0: person(x,129,i)
            elif i==1: path(f"M{x-9} 137 h18 M{x} 130 v15",palette[i],2)
            elif i==2: path(f"M{x-8} 136 v16 M{x} 136 v16 M{x+8} 136 v16",palette[i],2)
            else: path(f"M{x-8} 136 l16 16 M{x+8} 136 l-16 16",coral,2)
            circle(x,177,4,palette[i],palette[i],1)
        arrow(105,203,375,203,2)
    # 012 — MFA: physically different factor icons combine at the lock.
    elif n==12:
        rect(91,85,64,117,"#0b2634",blue,2,10);rect(100,96,46,82,ink,blue,1,5)
        circle(123,189,4,blue,blue,1)
        path("M209 131 a31 31 0 1 1 0 1 M237 132 l20 20 M253 148 l9 -9 M247 142 l-8 8",gold,3)
        lock(335,128,2,1.25);arrow(159,140,206,140,3);arrow(281,148,325,148,1)

    # 013 — passkey: origin-bound challenge answered with a hardware key.
    elif n==13:
        rect(82,79,123,125,"#102a39",blue,2,10);line([(82,101),(205,101)],blue,1.6)
        circle(94,90,2,coral,coral,1);circle(102,90,2,gold,gold,1);circle(110,90,2,mint,mint,1)
        poly([(117,127),(151,127),(151,160),(134,177),(117,160)],"#12394a",mint,2)
        path("M127 151 v-8 a7 7 0 0 1 14 0 v8 m-16 0 h18",white,1.5)
        circle(282,137,17,"none",gold,3);line([(298,137),(356,137)],gold,4);line([(337,137),(337,150)],gold,3);line([(349,137),(349,146)],gold,3)
        arrow(206,142,252,142,1)
    # 014 — federation: two domains linked by a signed assertion bridge.
    elif n==14:
        ellipse(143,148,60,74,"#0b2634",blue,2);ellipse(337,148,60,74,"#0b2634",mint,2)
        person(143,118,3);rect(105,173,76,24,"#102c3a",blue,1,4)
        rect(299,173,76,24,"#102c3a",mint,1,4);lock(325,118,2,.65)
        poly([(198,125),(278,125),(292,148),(278,171),(198,171),(184,148)],"#17384a",gold,2)
        path("M203 148 l12 10 25 -25",gold,2.3);arrow(183,148,164,148,0);arrow(296,148,318,148,2)

    # 015 — access models: policy matrix checked against live attributes.
    elif n==15:
        rect(76,76,188,141,"#0a2634",blue,2,6)
        for x in (123,170,217):line([(x,76),(x,217)],"#9bc6ce",1)
        for y in (111,146,181):line([(76,y),(264,y)],"#9bc6ce",1)
        for i,(x,y) in enumerate(((94,91),(142,126),(236,160),(190,195))):circle(x,y,5,palette[i],palette[i],1)
        path("M289 104 h80 l19 42 -19 42 h-80 l-19 -42z","none",2,"#102b39")
        lock(316,128,2,.8);arrow(264,146,284,146,0)

    # 016 — PAM: privileged operator passes a hardened vault gateway.
    elif n==16:
        person(96,148,0);circle(96,142,24,"none",cyan,1.3)
        rect(190,79,101,138,"#123044",gold,2,14)
        circle(240,148,29,"#091b28",gold,2);circle(240,148,19,"none",gold,2);circle(240,148,4,gold,gold,1)
        for i in range(5):line([(207+i*16,91),(207+i*16,107)],gold,1)
        rect(325,109,71,77,"#0c2837",mint,2,6);lock(348,128,2,.7)
        arrow(122,161,185,161,1);path("M291 147 H325",mint,2,"none","5 4",True)

    # 017 — JIT: an expiring access permit drains through an hourglass.
    elif n==17:
        circle(130,142,49,"none",blue,3);line([(130,142),(130,112)],white,2.5);line([(130,142),(153,154)],white,2.5)
        path("M217 99 h53 l-18 36 18 40 h-53 l18 -40z",gold,2,"#173a4b")
        poly([(225,142),(261,142),(243,164)],gold,gold,1)
        rect(319,111,65,62,"#102c3a",mint,1.7,6);lock(339,124,2,.7)
        arrow(180,143,215,143,0);arrow(272,143,316,143,2)
        path("M110 214 h260",coral,1.7,"none","5 4",True)
    # 018 — workload identity: service-specific tokens, no shared human account.
    elif n==18:
        for x,k in ((112,0),(240,2),(368,3)):
            rect(x-42,100,84,103,"#0c2937",palette[k],2,10)
            path(f"M{x-18} 122 h36 v28 h-36z",palette[k],2,"#13384a")
            for i in range(3):circle(x-10+i*10,162,2,palette[k],palette[k],1)
        arrow(155,143,194,143,0);arrow(282,143,322,143,2)
        circle(193,187,10,"#102b38",gold,1.5);circle(287,187,10,"#102b38",blue,1.5)

    # 019 — secrets management: sealed cabinet, masked values, audited retrieval.
    elif n==19:
        rect(91,74,190,146,"#102c3b",gold,2,10);rect(108,92,155,108,"#0a202e",gold,1.4,5)
        for i,y in enumerate((111,139,167)):
            lock(119,y-6,i,.45);line([(149,y+7),(224-(i%2)*22,y+7)],palette[i],2)
            for x in range(229,251,7):circle(x,y+7,1.3,palette[i],palette[i],1)
        rect(318,110,65,66,"#102c3b",mint,2,8);circle(350,141,14,"none",mint,2)
        path("M350 127 v14 l9 6",mint,2);arrow(282,145,315,145,2)

    # 020 — access review: reviewer confirms legitimate grants and removes excess.
    elif n==20:
        card(93,77,190,139,1,1)
        for i,y in enumerate((107,139,171,203)):
            checkbox(107,y,i,i!=2);line([(133,y+8),(250-(i%2)*24,y+8)],palette[i],1.6)
        circle(332,145,31,"none",gold,4);line([(354,168),(386,200)],gold,5)
        path("M314 145 l12 11 22 -25",mint,2.5)
    # 021 — secure SDLC: six life-cycle gates, each with a security checkpoint.
    elif n==21:
        line([(76,150),(404,150)],white,2)
        labels=((99,0),(158,1),(217,2),(276,3),(335,4),(394,5))
        for i,(x,k) in enumerate(labels):
            poly([(x,113),(x+17,125),(x+17,175),(x,187),(x-17,175),(x-17,125)],"#102d3d",palette[k],1.7)
            circle(x,150,5,palette[k],palette[k],1)
        for x in (128,187,246,305,364):line([(x,139),(x+13,139)],gold,2,"3 3",True)

    # 022 — abuse cases: intended path vs malicious branch ending at a control.
    elif n==22:
        rect(85,81,123,122,"#102b3a",blue,2,4);path("M101 103 h88 M101 120 h78 M101 137 h66 M101 154 h75",blue,1.5)
        circle(276,106,15,"#102b3a",mint,2);person(276,94,2)
        circle(276,176,15,"#302431",coral,2);poly([(269,170),(283,182),(283,170),(269,182)],"none",coral,1.6)
        arrow(208,107,252,107,2);path("M208 150 C235 150 229 176 252 176",coral,2,"none","4 4",True)
        lock(337,131,3,.85);arrow(291,176,337,158,1)
    # 023 — code review: peer annotation anchored to a changed line.
    elif n==23:
        rect(72,78,168,143,"#091f2d",blue,2,7)
        for i,yy in enumerate((101,122,143,164,185)):
            line([(88,yy),(96,yy)],palette[i],2);line([(106,yy),(220-(i%3)*17,yy)],palette[i],2)
        rect(84,134,146,18,"#153d37",mint,1,3);line([(88,143),(96,143)],mint,2)
        rect(271,91,128,92,"#102b3a",gold,1.7,7)
        circle(289,108,7,"#183e4a",gold,1.3);line([(303,105),(384,105)],gold,1.5)
        line([(286,127),(382,127)],blue,1.4);line([(286,140),(369,140)],blue,1.4);line([(286,153),(376,153)],blue,1.4)
        path("M240 143 L257 143 L271 127",gold,1.7,"none","4 4",True)
        arrow(338,185,338,204,2)
    # 024 — SAST: a scan beam traverses source text without running the app.
    elif n==24:
        rect(84,75,185,148,"#081e2b",blue,2,7)
        for i in range(6):
            y=96+i*19;line([(103,y),(109,y)],palette[i%5],2);line([(117,y),(230-(i%3)*16,y)],palette[(i+1)%5],1.7)
        path("M286 79 L355 79 L270 216 L201 216 Z",blue,1.5,"#69a7ff19")
        line([(301,87),(218,209)],mint,2,"7 5",True);circle(341,104,18,"none",mint,2)

    # 025 — DAST: an active browser receives tests and returns observed responses.
    elif n==25:
        rect(91,76,220,142,"#0a2533",mint,2,9);line([(91,102),(311,102)],mint,1.5)
        for i,k in enumerate((coral,gold,mint)):circle(105+i*12,89,3,k,k,1)
        rect(111,120,69,74,"#102d3b",blue,1.4,5);rect(195,120,97,26,"#102d3b",gold,1.4,4)
        line([(207,158),(280,158)],mint,1.5);line([(207,173),(268,173)],mint,1.5)
        for y,k in ((117,coral),(158,gold),(199,mint)):
            path(f"M59 {y} H82 l9 8",k,2,"none","4 4",True);poly([(91,y+8),(84,y+4),(86,y+13)],k,k,1)

    # 026 — SCA: dependency graph with one vulnerable transitive component.
    elif n==26:
        circle(107,145,21,"#102b3a",blue,2);rect(83,136,48,18,"#102b3a",blue,1.5,3)
        for x,y,k in ((213,97,1),(213,145,2),(213,193,3),(334,121,4),(334,173,5)):
            circle(x,y,17,"#102b3a",palette[k],2);rect(x-8,y-5,16,10,palette[k],palette[k],1,2)
        for a,b in (((128,133),(196,101)),((128,145),(196,145)),((128,157),(196,187)),((230,97),(317,121)),((230,145),(317,165))):line([a,b],"#aac4ca",1.5)
        circle(334,121,24,"none",coral,2);path("M334 108 v14 m0 7 v2",coral,2)

    # 027 — SBOM: human-readable component manifest, not a safety certificate.
    elif n==27:
        poly([(113,72),(307,72),(354,115),(354,220),(113,220)],"#102b3a",blue,2)
        poly([(307,72),(307,115),(354,115)],"#17384a",blue,1.5)
        for i,y in enumerate((132,154,176,198)):
            circle(132,y,4,palette[i],palette[i],1);line([(145,y),(326-(i%2)*35,y)],palette[i],1.7)
        rect(84,91,27,57,"#0d2634",gold,1.6,4);line([(91,104),(104,104)],gold,1.3);line([(91,114),(103,114)],gold,1.3)

    # 028 — CI/CD: guarded conveyor with independent build and release gates.
    elif n==28:
        line([(72,184),(402,184)],"#6d9099",3)
        for x in (108,185,262,339):circle(x,187,8,"none","#6d9099",1.5)
        for i,x in enumerate((103,180,257,334)):
            rect(x,112,53,61,"#102b39",palette[i],1.8,5);lock(x+14,124,i,.55)
        rect(74,80,52,26,"#16384a",blue,1.5,4);rect(349,77,46,30,"#16384a",mint,1.5,4)
        arrow(127,93,173,93,2);path("M233 84 v21 M310 84 v21",coral,2.2)

    # 029 — artifact provenance: sealed release, origin statement, verification check.
    elif n==29:
        poly([(240,92),(267,107),(267,139),(240,155),(213,139),(213,107)],"#13384a",gold,2)
        path("M230 122 l8 8 15 -18",mint,2.5);circle(240,123,46,"none",gold,1.6)
        card(308,91,79,102,3,4);path("M265 123 C287 123 287 140 308 140",white,1.5,"none","4 4",True)
    # 030 — coordinated disclosure: research report held while maintainer fixes.
    elif n==30:
        person(92,130,0);person(386,130,2)
        rect(151,105,68,60,"#102b3a",blue,1.8,6);rect(262,105,68,60,"#102b3a",mint,1.8,6)
        path("M166 122 h38 M166 134 h29 M166 146 h34",blue,1.4);lock(280,116,2,.65)
        line([(219,134),(262,134)],gold,2,"5 4",True)
        circle(240,196,25,"none",gold,2);line([(240,196),(240,180)],gold,2);line([(240,196),(252,203)],gold,2)
        line([(102,188),(140,188)],white,1.5);line([(340,188),(378,188)],white,1.5)

    # 031 — vulnerability triage: exploit signal, remediation queue, retest loop.
    elif n==31:
        rect(77,82,82,112,"#102b3a",coral,1.8,7);path("M118 98 l20 36 h-40z",coral,2,"#392632");path("M118 109 v12 m0 7 v2",coral,2)
        for i,y in enumerate((100,132,164)):
            rect(188,y,93,22,"#102b3a",palette[i],1.5,4);line([(199,y+11),(265,y+11)],palette[i],1.5)
        rect(320,112,75,67,"#113448",mint,1.8,9);path("M339 145 l12 12 24 -29",mint,2.5)
        arrow(160,139,185,139,0);arrow(283,139,317,139,2);path("M357 181 C330 222 223 221 204 185",blue,1.6,"none","4 4",True)

    # 032 — OS hardening: remove optional services, retain only essential core.
    elif n==32:
        rect(94,76,132,146,"#102c3b",blue,2,9)
        for i,y in enumerate((105,135,165,195)):
            circle(119,y,8,palette[i],palette[i],1.4);line([(138,y),(206-(i%2)*12,y)],palette[i],1.5)
            if i<3:line([(115,y-4),(123,y+4)],coral,1.5)
        rect(280,92,107,112,"#112e3d",mint,2,12);lock(316,124,2,1)
        path("M243 92 v111",white,1.4,"none","3 5");arrow(225,148,272,148,2)

    # 033 — EDR: endpoint sensor detects a process and isolates that host.
    elif n==33:
        rect(83,78,154,130,"#0b2634",blue,2,8);rect(99,96,122,81,"#071b28",blue,1.3,4)
        path("M105 142 h15 l10 -21 13 39 13 -28 12 10 h47",mint,2.2)
        line([(136,208),(184,208)],blue,3);line([(160,180),(160,208)],blue,2)
        circle(314,143,43,"none",coral,2);rect(290,119,48,48,"#2d222b",coral,1.5,5);path("M298 127 l32 32 M330 127 l-32 32",coral,2)
        path("M237 143 H268",gold,2,"none","5 4",True)
    # 034 — secure boot: each measured stage hands trust to the next.
    elif n==34:
        for i,(x,y) in enumerate(((113,190),(173,158),(233,126),(293,94))):
            poly([(x,y-22),(x+21,y-11),(x+21,y+17),(x,y+28),(x-21,y+17),(x-21,y-11)],"#102b3a",palette[i],1.8)
            circle(x,y+2,5,palette[i],palette[i],1)
            if i<3:arrow(x+21,y-12,x+39,y-22,i)
        circle(359,91,19,"#102b3a",gold,2);path("M350 91 l7 7 13 -16",gold,2)

    # 035 — configuration drift: approved blueprint vs live system with one deviation.
    elif n==35:
        card(80,83,121,126,3,1);card(279,83,121,126,0,1)
        for i,y in enumerate((112,141,170,199)):
            checkbox(94,y,i,True);checkbox(293,y,i,i!=2)
            line([(118,y+8),(185,y+8)],palette[i],1.4);line([(317,y+8),(383,y+8)],palette[i],1.4)
        path("M219 131 l13 13 -13 13 M260 131 l-13 13 13 13",gold,2)
        circle(240,144,6,coral,coral,1)
    # 036 — containers: stacked isolated workloads share one host kernel.
    elif n==36:
        rect(79,184,322,36,"#112c3a",gold,2,8)
        path("M101 203 h278",gold,1.3)
        for i,(x,y) in enumerate(((99,120),(177,89),(255,120),(333,89))):
            rect(x,y,58,59,"#0c2837",palette[i],1.7,8)
            line([(x,y+17),(x+58,y+17)],palette[i],1.2)
            for j in range(3):circle(x+15+j*14,y+37,3,palette[(i+j)%5],palette[(i+j)%5],1)
            line([(x+29,y+59),(x+29,184)],palette[i],1.5,"4 4")

    # 037 — cloud responsibility: tenant controls sit above provider foundation.
    elif n==37:
        path("M174 118 C174 96 195 82 216 90 C226 61 271 63 282 94 C309 89 328 106 327 127 H174z",blue,2,"#102c3b")
        rect(91,150,132,58,"#12384a",mint,2,8);rect(257,150,132,58,"#12384a",gold,2,8)
        person(120,164,2);lock(294,161,1,.7)
        line([(223,179),(257,179)],white,2,"5 4",True)
        for i in range(3):line([(108+i*31,196),(108+i*31,185)],mint,1.4)

    # 038 — DLP: sensitive data passes an inspection funnel; a leak is stopped.
    elif n==38:
        for i in range(5):
            rect(72+i*20,108+(i%2)*17,12,12,palette[i],palette[i],1,2)
        poly([(165,81),(274,81),(247,135),(218,159),(190,135)],"#102c3b",blue,2)
        for i in range(3):line([(184+i*29,91),(205+i*10,132)],palette[i],1.5)
        rect(205,162,20,34,"#15394a",mint,1.5,4);lock(282,130,2,.9)
        path("M274 145 H319",coral,2,"none","5 4",True);line([(319,128),(319,163)],coral,3)

    # 039 — key lifecycle: generation, use, rotation, revocation around a ring.
    elif n==39:
        circle(240,145,78,"none","#8fbcc9",1.4)
        for i,(x,y) in enumerate(((240,80),(318,145),(240,210),(162,145))):
            circle(x,y,22,"#102b3a",palette[i],2)
            if i==0:path(f"M{x-8} {y} a8 8 0 1 1 16 0 a8 8 0 1 1 -16 0 M{x+8} {y} h13 v6 h-5",palette[i],1.7)
            elif i==1:line([(x-9,y),(x+9,y)],palette[i],2,"4 3")
            elif i==2:path(f"M{x-9} {y-4} h18 M{x-9} {y+4} h18",palette[i],1.5)
            else:path(f"M{x-8} {y-8} l16 16 M{x+8} {y-8} l-16 16",coral,2)
        path("M175 91 A93 93 0 0 1 305 91 M305 198 A93 93 0 0 1 175 198",mint,1.7,"none","4 5",True)

    # 040 — immutable backups: one-way copy into an isolated locked repository.
    elif n==40:
        rect(71,90,115,116,"#102b3a",blue,2,8);rect(294,90,115,116,"#102b3a",mint,2,8)
        for i,y in enumerate((113,145,177)):
            ellipse(128,y,27,7,"#183c4b",blue,1.3);line([(101,y),(101,y+14)],blue,1.3);line([(155,y),(155,y+14)],blue,1.3);ellipse(128,y+14,27,7,"none",blue,1.3)
            ellipse(351,y,27,7,"#183c4b",mint,1.3);line([(324,y),(324,y+14)],mint,1.3);line([(378,y),(378,y+14)],mint,1.3);ellipse(351,y+14,27,7,"none",mint,1.3)
        arrow(190,147,286,147,2);path("M233 127 v40",coral,2.5);lock(326,174,1,.45)

    # 041 — logging: a stream of event records enters a sealed ledger.
    elif n==41:
        for i,(x,y,k) in enumerate(((80,82,0),(80,124,1),(80,166,2))):
            rect(x,y,117,30,"#102b39",palette[k],1.5,4)
            circle(x+12,y+15,4,palette[k],palette[k],1);line([(x+24,y+10),(x+105,y+10)],palette[k],1.2);line([(x+24,y+20),(x+88,y+20)],palette[k],1.2)
        poly([(285,80),(372,80),(397,104),(397,199),(285,199)],"#112f3e",gold,2)
        poly([(372,80),(372,104),(397,104)],"#173c4b",gold,1.5)
        lock(316,130,1,.9);forbidden=False
        for i,y in enumerate((97,139,181)):line([(198,y),(273,y)],palette[i],1.8,"4 4",True)

    # 042 — SIEM: source streams converge on one analyst correlation board.
    elif n==42:
        for i,y in enumerate((86,127,168,209)):
            rect(72,y,80,24,"#102b3a",palette[i],1.4,4)
            for j in range(3):circle(85+j*19,y+12,2,palette[i],palette[i],1)
            line([(152,y+12),(198,137)],palette[i],1.5)
        rect(201,82,199,133,"#0b2634",blue,2,9)
        for i in range(3):line([(216,111+i*29),(384,111+i*29)],"#8fbcc9",1)
        for i in range(4):line([(230+i*39,98),(230+i*39,198)],"#8fbcc9",1)
        path("M220 181 l32 -21 27 8 35 -42 40 -19",gold,2.2)
        circle(354,107,8,coral,coral,1)
    # 043 — detection engineering: events traverse filters before a triage alert.
    elif n==43:
        for i,(x,y) in enumerate(((88,91),(88,146),(88,201))):
            circle(x,y,12,"#102b3a",palette[i],2);line([(x+13,y),(151,y)],palette[i],1.6)
        poly([(160,75),(249,75),(230,111),(179,111)],"#102b3a",blue,1.8)
        poly([(160,130),(249,130),(230,166),(179,166)],"#102b3a",gold,1.8)
        poly([(160,185),(249,185),(230,221),(179,221)],"#102b3a",mint,1.8)
        rect(293,116,84,61,"#33252c",coral,2,8);path("M309 150 l13 12 35 -33",coral,2.2)
        for y,k in ((93,1),(148,0),(203,2)):arrow(250,y,287,147,k)

    # 044 — threat intelligence: provenance and confidence narrow a feed to action.
    elif n==44:
        circle(143,146,52,"none",blue,2);circle(143,146,32,"none","#9acbd3",1.2);circle(143,146,11,"none","#9acbd3",1.2)
        line([(143,84),(143,208)],"#9acbd3",1);line([(81,146),(205,146)],"#9acbd3",1)
        for x,y,k in ((117,122,0),(173,131,1),(129,170,2),(159,183,3)):circle(x,y,4,palette[k],palette[k],1)
        poly([(242,82),(329,82),(367,146),(329,210),(242,210),(280,146)],"#102b3a",mint,2)
        for i,y in enumerate((112,146,180)):line([(270,y),(333,y)],palette[i],2)
        arrow(198,146,238,146,2)
    # 045 — threat hunting: magnifier reveals a hidden footprint in the telemetry field.
    elif n==45:
        for i in range(8):
            x=87+i*41;y=99+(i%3)*44
            circle(x,y,3,palette[i%5],palette[i%5],1);line([(x+4,y),(x+22,y-8+(i%2)*16)],"#9acbd3",1)
        circle(236,147,48,"none",gold,4);circle(236,147,31,"#112f3e",gold,1.3)
        path("M220 150 l11 -10 9 8 13 -18",coral,2);line([(270,182),(313,216)],gold,6)
        path("M96 213 C146 218 168 196 191 177",mint,1.8,"none","4 4",True)

    # 046 — phishing: suspicious mail, deceptive link, and clear report route.
    elif n==46:
        rect(77,82,218,133,"#102b3a",blue,2,8);path("M79 91 l107 76 106 -76",blue,2);line([(80,210),(155,146)],blue,1.3);line([(292,210),(218,146)],blue,1.3)
        poly([(348,80),(395,158),(301,158)],"#3a272d",coral,2);path("M348 103 v24 m0 9 v2",coral,2)
        circle(187,145,11,"#3b292d",coral,1.5);line([(179,137),(195,153)],coral,2)
        path("M184 178 C232 225 288 213 322 179",mint,2,"none","5 4",True);arrow(321,179,343,159,2)

    # 047 — ransomware: isolated infected branch; clean restore travels from backup.
    elif n==47:
        rect(74,83,194,128,"#2a202c",coral,2,8)
        for i,(x,y) in enumerate(((101,110),(164,110),(101,165),(164,165))):
            rect(x,y,43,34,"#351f2c",coral,1.4,4);lock(x+11,y+3,i,.5)
        line([(268,146),(302,146)],coral,2,"4 4");line([(302,94),(302,198)],coral,2.5)
        rect(331,97,74,99,"#0d2938",mint,2,10)
        ellipse(368,121,23,7,"#173b49",mint,1.3);line([(345,121),(345,166)],mint,1.4);line([(391,121),(391,166)],mint,1.4);ellipse(368,166,23,7,"none",mint,1.3)
        arrow(331,185,272,185,2)
    # 048 — response: five incident phases, with containment before recovery.
    elif n==48:
        line([(80,155),(400,155)],"#8fbac7",2)
        phases=((93,"Préparer"),(169,"Détecter"),(245,"Contenir"),(321,"Éradiquer"),(397,"Reprendre"))
        for i,(x,_) in enumerate(phases):
            circle(x,155,19,"#102d3b",palette[i],2);circle(x,155,5,palette[i],palette[i],1)
            if i<4:arrow(x+20,155,x+55,155,(i+1)%5)
        rect(194,85,103,32,"#33262e",coral,1.6,6);lock(232,74,1,.55)
        path("M245 117 v17",coral,2,"none","4 4",True)
        for i,x in enumerate((92,166,241,317,392)):line([(x,184),(x,204)],palette[i],1.4)

    # 049 — forensics: evidence is sealed, labeled, and passed with custody marks.
    elif n==49:
        poly([(105,82),(273,82),(292,101),(292,195),(105,195)],"#0e2937",blue,2)
        poly([(273,82),(273,101),(292,101)],"#173b49",blue,1.3)
        circle(153,131,25,"none",gold,2);path("M142 130 l8 9 16 -20",gold,2)
        line([(191,115),(263,115)],blue,1.6);line([(191,129),(250,129)],blue,1.6)
        rect(191,146,74,31,"#102e3c",gold,1.5,4);line([(200,157),(255,157)],gold,1.2)
        for i,x in enumerate((319,360,401)):
            circle(x,139,13,"#102b3a",palette[i],1.7);person(x,128,i)
            if i<2:arrow(x+14,139,x+27,139,i)
        path("M291 137 H306",mint,1.7,"none","4 4",True)
    # 050 — continuity: live service fails over to a tested secondary site.
    elif n==50:
        for x,k,label_y in ((115,0,108),(365,2,108)):
            rect(x-43,108,86,91,"#102b3a",palette[k],2,7)
            for j in range(3):rect(x-26,121+j*20,52,13,"#0b202e",palette[k],1,2)
            circle(x,209,4,palette[k],palette[k],1)
        path("M160 147 C214 95 266 95 320 147",mint,2,"none","5 4",True);arrow(320,147,334,147,2)
        poly([(240,126),(251,142),(245,142),(245,159),(235,159),(235,142),(229,142)],gold,gold,1)
        line([(72,224),(408,224)],"#92bec9",1.4);circle(240,224,5,white,white,1)

    else:
        raise ValueError(f"Aucune illustration art-directed pour CYB-{n:03d}")

    # Every object includes a small moving cue; topic-specific motion remains visible
    # but restrained, and respects the gallery's pause control.
    if s.motion_count == 0:
        line([(85,232),(115,232)],cyan,1.4,"4 4",True)
