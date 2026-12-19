"""Original, topic-specific botanical plate drawings for domain 010."""
from __future__ import annotations
import math

INK="#f1ead4"
LEAF="#73a77a"
LEAF_LIGHT="#a8cd88"
LEAF_DARK="#456f59"
GREEN=LEAF
SOIL="#76573f"
WATER="#75c6d0"
GOLD="#e8c47b"
CORAL="#d98269"


def _n(v): return f"{v:.1f}"
def _path(d, stroke=INK, width=2, fill="none", extra=""):
    return f'<path d="{d}" stroke="{stroke}" stroke-width="{width}" fill="{fill}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
def _line(x1,y1,x2,y2,stroke=INK,width=2,extra=""):
    return _path(f'M {_n(x1)} {_n(y1)} L {_n(x2)} {_n(y2)}',stroke,width,extra=extra)
def _circle(x,y,r,fill=LEAF,stroke=INK,width=1.7,extra=""):
    return f'<circle cx="{_n(x)}" cy="{_n(y)}" r="{_n(r)}" fill="{fill}" stroke="{stroke}" stroke-width="{width}" {extra}/>'
def _ellipse(x,y,rx,ry,fill=LEAF,stroke=INK,width=1.7,extra=""):
    return f'<ellipse cx="{_n(x)}" cy="{_n(y)}" rx="{_n(rx)}" ry="{_n(ry)}" fill="{fill}" stroke="{stroke}" stroke-width="{width}" {extra}/>'
def _rect(x,y,w,h,fill,stroke=INK,width=1.7,rx=0,extra=""):
    return f'<rect x="{_n(x)}" y="{_n(y)}" width="{_n(w)}" height="{_n(h)}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{width}" {extra}/>'

def leaf(bx,by,tx,ty,width=15,fill=LEAF,veins=True):
    """A tapered botanical leaf with an uneven blade, midrib, curved veins and light."""
    dx=tx-bx; dy=ty-by; length=max(1,math.hypot(dx,dy)); nx=-dy/length; ny=dx/length
    def p(t,off): return (_n(bx+dx*t+nx*off),_n(by+dy*t+ny*off))
    # Unequal shoulders and a gently curved tip avoid the mirrored, icon-like blade.
    a,b,c,d=p(.17,width*.58),p(.43,width*1.02),p(.73,width*.72),p(.94,width*.16)
    e,f,g,h=p(.84,-width*.43),p(.56,-width*.91),p(.25,-width*.67),p(.07,-width*.24)
    blade=(f'M {_n(bx)} {_n(by)} C {a[0]} {a[1]} {b[0]} {b[1]} {c[0]} {c[1]} '
           f'Q {d[0]} {d[1]} {_n(tx)} {_n(ty)} C {e[0]} {e[1]} {f[0]} {f[1]} {g[0]} {g[1]} '
           f'Q {h[0]} {h[1]} {_n(bx)} {_n(by)} Z')
    out=_path(blade,INK,1.45,fill)
    # Soft reflected light and a shaded half give the blade some volume without filters.
    sh1,sh2=p(.25,-width*.18),p(.73,-width*.12)
    out+=f'<path d="M {_n(bx)} {_n(by)} Q {sh1[0]} {sh1[1]} {sh2[0]} {sh2[1]} Q {p(.47,-width*.46)[0]} {p(.47,-width*.46)[1]} {_n(bx)} {_n(by)} Z" fill="#173f35" opacity=".12" stroke="none"/>'
    hl1,hl2=p(.18,width*.15),p(.70,width*.10)
    out+=_path(f'M {hl1[0]} {hl1[1]} Q {p(.45,width*.22)[0]} {p(.45,width*.22)[1]} {hl2[0]} {hl2[1]}',"#e2edc0",.8,extra='opacity=".32"')
    if veins:
        out+=_path(f'M {_n(bx)} {_n(by)} Q {_n(bx+dx*.48+nx*width*.04)} {_n(by+dy*.48+ny*width*.04)} {_n(tx)} {_n(ty)}',"#dce8b8",1.05)
        # Alternating secondary veins arc toward the margin, like a living leaf lamina.
        for t in (.22,.36,.50,.64,.76):
            qx=bx+dx*t; qy=by+dy*t; spread=width*(1-t)*.82
            for side in (-1,1):
                mid=p(t+.075,side*spread*.62); end=p(min(.94,t+.16),side*spread)
                out+=_path(f'M {_n(qx)} {_n(qy)} Q {mid[0]} {mid[1]} {end[0]} {end[1]}',"#c8dba7",.72)
    return out

def petal(cx,cy,angle,length=31,width=12,fill="#bd817b"):
    tx=cx+math.cos(angle)*length; ty=cy+math.sin(angle)*length
    return leaf(cx,cy,tx,ty,width,fill,True)

def flower(cx,cy,count=5,size=28,palette=None):
    """A face-on flower with overlapping petals, sepals and a pollen-rich center."""
    palette=palette or ["#c97875","#e4b575","#b77e92","#e0c47e","#9d899c"]
    out=""
    for j in range(count):
        a=2*math.pi*j/count+math.pi/count
        out+=leaf(cx,cy+2,cx+math.cos(a)*size*.36,cy+2+math.sin(a)*size*.36,3.2,LEAF_DARK,False)
    for j in range(count):
        angle=2*math.pi*j/count + .045*math.sin(j*2.13)
        petal_length=size*(.94+.055*math.sin(j*1.71))
        petal_width=11*(.94+.12*math.cos(j*2.37))
        out+=petal(cx,cy,angle,petal_length,petal_width,palette[j%len(palette)])
    out+=_circle(cx,cy,7.2,"#dba85d",INK,1.35)
    out+=_circle(cx,cy,4.8,"#f0d27c","#f5e2ad",.75)
    for j in range(10):
        a=2*math.pi*j/10; r=2.9+(j%2)*.7
        out+=_circle(cx+math.cos(a)*r,cy+math.sin(a)*r,1.05,"#fff0b6","none",0)
    out+=_circle(cx,cy,1.5,"#a96a4e","none",0)
    return out

def roots(x,y,scale=1,branches=5,color="#c7a078"):
    out=_path(f'M {_n(x)} {_n(y)} C {_n(x-4*scale)} {_n(y+18*scale)} {_n(x+2*scale)} {_n(y+32*scale)} {_n(x)} {_n(y+43*scale)}',color,3)
    for j in range(branches):
        side=-1 if j%2==0 else 1; t=.22+(j//2)*.17; sy=y+43*scale*t; sx=x+(j%3-1)*2*scale
        ex=sx+side*(14+3*j)*scale; ey=sy+(9+3*j)*scale
        out+=_path(f'M {_n(sx)} {_n(sy)} Q {_n(sx+side*6*scale)} {_n(sy+4*scale)} {_n(ex)} {_n(ey)}',color,1.7)
        out+=_path(f'M {_n(ex)} {_n(ey)} Q {_n(ex+side*4*scale)} {_n(ey+5*scale)} {_n(ex+side*5*scale)} {_n(ey+10*scale)}',color,1.1)
        rx,ry=ex-sx,ey-sy; rlen=max(1,math.hypot(rx,ry)); nx,ny=-ry/rlen,rx/rlen
        for k,t in enumerate((.36,.68)):
            hx=sx+rx*t; hy=sy+ry*t; hs=1 if (j+k)%2 else -1
            out+=_path(f'M {_n(hx)} {_n(hy)} q {_n(nx*hs*3*scale)} {_n(ny*hs*3*scale-2*scale)} {_n(nx*hs*5*scale)} {_n(ny*hs*5*scale-4*scale)}',color,.72)
    return out

def sprig(x,y,scale=1,leaves=4,stem_color=LEAF_DARK):
    stem=f'M {_n(x)} {_n(y)} C {_n(x+4*scale)} {_n(y-25*scale)} {_n(x-5*scale)} {_n(y-54*scale)} {_n(x+2*scale)} {_n(y-90*scale)}'
    out=_path(stem,stem_color,3*scale)+_path(stem,"#a3bc80",.78*scale)
    for j in range(leaves):
        t=.20+j*(.58/max(1,leaves-1)); bx=x+2*scale+2*scale*math.sin(j); by=y-90*scale+90*scale*(1-t)
        side=-1 if j%2==0 else 1
        out+=leaf(bx,by,bx+side*31*scale,by-13*scale,11*scale,LEAF_LIGHT if j%2==0 else LEAF)
    return out

def whole_plant(x=240,ground=202,scale=1,leaves=5,blossoms=False):
    h=107*scale; top=ground-h
    stem=f'M {_n(x)} {_n(ground)} C {_n(x-5*scale)} {_n(ground-28*scale)} {_n(x+6*scale)} {_n(ground-73*scale)} {_n(x)} {_n(top)}'
    out=_path(stem,LEAF_DARK,4*scale)+_path(stem,"#9fba7c",.82*scale)
    for j in range(leaves):
        t=.2+j*(.62/max(1,leaves-1)); bx=x+math.sin(j*.7)*3*scale; by=ground-h*t
        side=-1 if j%2==0 else 1
        out+=leaf(bx,by,bx+side*(29+4*(j%2))*scale,by-17*scale,12*scale,LEAF_LIGHT if j%2==0 else LEAF)
    out+=roots(x,ground,scale,4)
    if blossoms: out+=flower(x,top-1*scale,5,19*scale)
    return out

def fern_frond(x0,y0,scale=1):
    rachis=f'M {_n(x0)} {_n(y0)} C {_n(x0+10*scale)} {_n(y0-28*scale)} {_n(x0-6*scale)} {_n(y0-72*scale)} {_n(x0+8*scale)} {_n(y0-122*scale)}'
    out=_path(rachis,LEAF_DARK,3*scale)+_path(rachis,"#9fba7c",.78*scale)
    for j in range(7):
        t=.14+j*.105; bx=x0+8*scale+2*scale*math.sin(j); by=y0-122*scale+122*scale*t
        side=-1 if j%2==0 else 1
        out+=leaf(bx,by,bx+side*(26-1.2*j)*scale,by-10*scale,8*scale,"#79ad79",True)
    return out

def soil_surface(y=201):
    return _path(f'M 82 {y} Q 125 {y-7} 166 {y} T 248 {y} T 330 {y} T 398 {y}',"#bd996c",2)

def motion_scene(kind,index=0):
    """Animate a fine trace on the actual botanical structure shown in each plate."""
    traces={
        'cell':'M 142 145 Q 155 132 170 145', 'chloroplast':'M 150 145 Q 180 117 210 145',
        'photosyn':'M 173 122 Q 194 117 211 129', 'photosystem':'M 107 120 Q 151 92 196 119',
        'cycle':'M 270 101 Q 315 107 327 128', 'leaf':'M 132 176 Q 237 125 349 91',
        'stoma':'M 219 128 Q 230 148 220 169', 'root-tip':'M 230 89 Q 224 127 236 164',
        'root-systems':'M 157 145 Q 153 170 145 190', 'stem':'M 239 194 Q 236 150 238 105',
        'xylem':'M 242 184 Q 240 143 243 105', 'phloem':'M 260 184 Q 265 148 260 112',
        'transpiration':'M 238 176 Q 240 142 239 111', 'nutrients':'M 241 173 Q 230 187 220 199',
        'soil':'M 207 98 Q 203 133 220 157', 'rhizosphere':'M 239 106 Q 214 132 192 164',
        'mycorrhiza':'M 240 126 Q 212 153 186 178', 'nodules':'M 238 125 Q 218 145 197 161',
        'meristem':'M 246 90 Q 247 109 246 129', 'rings':'M 276 82 Q 252 142 276 203',
        'phototropism':'M 231 187 Q 231 164 247 147', 'gravitropism':'M 243 152 Q 235 176 240 200',
        'hormones':'M 203 119 Q 222 112 240 122', 'photoperiod':'M 240 175 Q 240 154 240 135',
        'defense':'M 172 145 Q 212 130 244 140', 'xerophyte':'M 259 187 Q 260 145 259 103',
        'aquatic':'M 240 193 Q 239 166 240 142', 'epiphyte':'M 214 108 Q 208 132 218 151',
        'parasite':'M 218 127 Q 242 111 263 127', 'carnivory':'M 191 146 Q 214 148 235 160',
        'alternation':'M 198 142 Q 211 130 225 137', 'moss':'M 209 116 Q 208 96 210 78',
        'fern':'M 176 181 Q 180 148 190 120', 'seedplants':'M 127 175 Q 126 150 127 130',
        'cone':'M 300 104 Q 284 124 299 145', 'angiosperm':'M 194 187 Q 194 159 194 137',
        'flower':'M 240 145 Q 240 121 240 101', 'pollination':'M 177 143 Q 220 104 278 125',
        'fertilization':'M 243 75 Q 243 112 241 144', 'seed':'M 232 178 Q 209 157 218 130',
        'germination':'M 240 167 Q 237 145 247 127', 'dormancy':'M 239 190 Q 236 175 243 162',
        'fruit':'M 240 108 Q 239 92 251 78', 'dispersal':'M 153 105 Q 174 124 193 143',
        'vegetative':'M 141 164 Q 185 168 220 175', 'movement':'M 239 161 Q 220 144 204 134',
        'abscission':'M 272 126 Q 285 143 298 160', 'symbiosis':'M 240 121 Q 215 143 190 161',
        'drought':'M 256 174 Q 257 145 257 117', 'diversity':'M 354 185 Q 354 162 354 141',
    }
    d=traces[kind]
    return f'<path class="atlas-motion" d="{d}" fill="none" stroke="#f1d28a" stroke-width="1.8" stroke-dasharray="2 7" stroke-linecap="round" opacity=".82"/>'


def draw_scene(kind,index=0):
    """Return one complete botanical illustration, not a generic chart or icon."""
    art=""
    if kind=='cell':
        art+='<path d="M117 105Q112 85 137 79L333 84Q364 90 366 119L357 176Q348 197 321 197L137 189Q112 183 115 159Z" fill="#315b4c" stroke="#f1ead4" stroke-width="3"/><path d="M126 110Q124 92 145 89L324 94Q350 98 351 120L344 169Q339 184 315 184L145 179Q126 176 126 157Z" fill="#477257" stroke="#a8cd88" stroke-width="1.3"/>'
        art+=_ellipse(260,138,57,31,"#7d9c68",INK,1.8)+_ellipse(260,138,41,20,"#91a875","#c9d5a1",1)+_ellipse(169,145,22,17,"#bb856a",INK,1.8)+_circle(169,145,7,"#e5c67d",INK,1.2)
        for x,y in [(202,112),(315,116),(211,169),(321,158)]: art+=_ellipse(x,y,10,5,"#7aaa66",INK,1.2)+_path(f'M {x-6} {y} Q {x} {y-4} {x+6} {y}',"#d5e5b6",1)
        art+=_circle(145,117,3,CORAL,"none",0)+_circle(334,139,3,CORAL,"none",0)
    elif kind=='chloroplast':
        # Whole chloroplast at left; enlarged granum cutaway at right.
        art+='<path d="M83 148C83 111 119 88 177 88s105 23 105 60-42 60-105 60S83 185 83 148Z" fill="#32664c" stroke="#f1ead4" stroke-width="3"/><path d="M94 148c0-28 32-48 83-48s93 20 93 48-37 48-93 48-83-20-83-48Z" fill="#447e58" stroke="#b1d38d" stroke-width="1.5"/>'
        for gx in (125,158,191,224):
            for gy in (125,134,143,152,161,170): art+=_path(f'M {gx-8} {gy}h16',"#d2d9a1",1.8)
        art+=_path('M106 148Q143 126 177 148T249 148',"#8db978",1.6)+_ellipse(181,111,11,5,"#d6c88e",INK,1)
        art+=_path('M260 148h30m-8-6 8 6-8 6',GOLD,2)
        art+=_circle(344,148,49,"#315b4d",INK,2)+_circle(344,148,39,"#4a805b","#b1d38d",1.4)
        for y in (124,132,140,148,156,164,172): art+=_path(f'M 326 {y}h36',"#d2d9a1",2)
        art+=_path('M318 119Q344 109 370 119M318 177Q344 187 370 177',"#b1d38d",1.3)
    elif kind=='photosyn':
        art+=_circle(128,91,24,"#e8bd62",INK,2)+''.join(_line(128+math.cos(a)*32,91+math.sin(a)*32,128+math.cos(a)*42,91+math.sin(a)*42,GOLD,2) for a in [0,1.57,3.14,4.71])
        art+=whole_plant(250,204,.89,5,False)+_path('M166 118Q191 109 216 124 M170 132Q194 124 214 136',WATER,2.4,extra='stroke-dasharray="4 4"')
        art+=_path('M165 103L208 123m-11-2 11 2-4-10',GOLD,3)+_path('M278 110Q331 91 351 115M278 119Q334 103 363 128',CORAL,2.2,extra='stroke-dasharray="3 5"')
        art+=_ellipse(238,133,40,22,"#709d69",INK,1.5)+leaf(209,136,266,123,10,"#a8cd88")
    elif kind=='photosystem':
        # Close section of a thylakoid: lipid bilayer and embedded reaction complexes.
        art+='<path d="M91 100Q137 113 184 100T279 100T389 100M91 194Q137 181 184 194T279 194T389 194" fill="none" stroke="#82ad79" stroke-width="9"/><path d="M91 107Q137 120 184 107T279 107T389 107M91 187Q137 174 184 187T279 187T389 187" fill="none" stroke="#c2d995" stroke-width="2"/>'
        for x,y,h in ((153,148,42),(276,146,48)):
            art+=_ellipse(x,y,21,h,"#507d60",INK,2)+_ellipse(x,y,10,h-12,"#8bab68",GOLD,1.5)
            art+=_path(f'M {x} {y-h-11}v11m-6-6 6 6 6-6 M {x+22} {y}h38m-8-6 8 6-8 6',GOLD,2.2)
        art+=_circle(110,79,10,GOLD,INK,1)+_circle(129,72,6,"#f1db92",INK,1)+_circle(245,78,10,GOLD,INK,1)
        art+=_path('M153 74v26m-6-8 6 8 6-8 M276 76v22m-6-8 6 8 6-8',WATER,2.5)
    elif kind=='cycle':
        # Leaf tissue leads to a chloroplast cutaway; the Calvin cycle sits in stroma.
        art+=leaf(119,178,192,111,22,"#668f61")+_path('M120 178Q158 143 190 112',"#dce6bc",2)
        art+=_path('M201 146Q201 103 277 96Q359 91 382 141Q388 183 307 195Q221 202 201 159Z',INK,2.5,"#32664c")
        art+=_path('M210 146Q211 109 279 104Q350 100 373 142Q376 176 306 187Q228 194 210 157Z',"#b1d38d",1.2,"#447e58")
        for gx in (234,249,264):
            for gy in (127,135,143,151,159,167): art+=_path(f'M {gx-5} {gy}h10',"#d2d9a1",1.5)
        art+=_path('M274 119Q295 108 314 117T344 137',"#9bbc77",1.4)+_path('M277 174Q299 184 324 172',"#9bbc77",1.4)
        art+=_circle(286,126,7,"#b7795e",INK,1.2)+_circle(340,148,7,"#75956c",INK,1.2)+_circle(291,170,7,"#a48761",INK,1.2)
        art+=_path('M297 121Q320 119 333 139m-7-4 7 4 1-8 M334 157Q327 174 305 172m8-5-8 5 9 2 M282 163Q269 148 280 134m-8 7 8-7 3 9',GOLD,1.8)
        art+=_circle(207,123,4,WATER,INK,1)+_circle(196,133,3,WATER,INK,1)+_path('M206 127Q217 131 225 139m-8-4 8 4-8 3',WATER,1.7)
    elif kind=='leaf':
        art+=leaf(126,178,352,89,28,"#699564")+leaf(131,176,218,94,16,"#84ad6d",False)
        art+=_path('M 85 142Q 96 118 121 123L 126 161Q 102 172 85 142Z',"#c28a67",1.5,"#91654d")+_path('M 92 143L 117 145 M 98 133L 113 139 M 102 153L 119 150',"#f2d7b5",1)
        art+=_circle(105,124,24,"none",GOLD,1.5,extra='stroke-dasharray="3 3"')
    elif kind=='stoma':
        for x,y in [(132,104),(176,97),(220,102),(267,101),(315,99),(352,108)]: art+=_ellipse(x,y,20,10,"#668c62","#a9ca8b",1.3)
        art+=_path('M184 104C136 118 145 181 196 193Q225 178 216 147Q222 117 184 104Z',"#79aa73",2.4,"#577e5e")+_path('M296 104C344 118 335 181 284 193Q255 178 264 147Q258 117 296 104Z',"#79aa73",2.4,"#577e5e")
        art+=_path('M237 116Q226 148 238 182M243 116Q254 148 242 182',GOLD,3)+_ellipse(240,148,6,29,"#152f2f","#d6e3b6",1.5)
        for x,y in [(193,124),(206,157),(285,124),(272,157)]: art+=_circle(x,y,3,"#b8cf83","none",0)
    elif kind=='root-tip':
        art+=soil_surface(115)+_path('M226 81Q217 113 232 148Q241 179 237 205',"#b98b64",5)+_path('M227 92Q211 125 187 145M230 116Q254 137 278 150M234 149Q211 169 196 192M239 171Q261 185 275 202',"#b98b64",2.5)
        art+=_path('M225 198Q237 214 249 198Q246 216 237 219Q228 216 225 198Z',"#d8b98a",1.6,"#b89369")
        for x,y in [(221,119),(223,130),(225,140),(245,154),(244,165),(232,183)]: art+=_path(f'M {x} {y}q-12-4-18-1 M {x} {y}q12-4 18-1',"#d7b98e",1.2)
        art+=_ellipse(317,129,39,50,"#3d6c53",INK,2)+_ellipse(317,129,30,40,"#759967","#bad38f",1.5)+_path('M298 107Q317 83 336 107M297 129h40M300 150h34',GOLD,1.4)
    elif kind=='root-systems':
        art+=soil_surface(142)+whole_plant(157,144,.50,4,False)+whole_plant(315,144,.50,5,False)
        art+=roots(157,145,1.18,7)+roots(315,145,.95,9)
        art+=_path('M241 82v29m-8-10 8 10 8-10',GOLD,2)
    elif kind=='stem':
        art+=_path('M239 208C233 178 246 141 238 77',LEAF_DARK,7)+_path('M231 183Q197 165 174 143M244 156Q277 140 301 118M238 122Q215 105 196 93',LEAF_DARK,3.5)
        art+=leaf(176,144,146,121,13)+leaf(181,149,202,173,10,"#80af7b")+leaf(300,119,333,93,13)+leaf(294,124,319,145,11,"#83b477")+leaf(197,95,172,74,12)
        for x,y in [(239,177),(241,143),(238,109)]: art+=_ellipse(x,y,5,7,GOLD,INK,1)
        art+=_ellipse(347,172,34,22,"#6d865c",INK,1.5)+_path('M320 172h54M347 150v44M329 158l36 28M365 158l-36 28',"#cbb986",1.2)
    elif kind=='xylem':
        art+=whole_plant(153,166,.55,4,False)+_path('M153 162V83m-7 12 7-12 7 12',WATER,3)
        art+='<path d="M241 87Q224 102 231 120L225 183Q242 202 258 183L252 120Q259 102 241 87Z" fill="#527d67" stroke="#f1ead4" stroke-width="2.5"/>'
        for y in (107,123,141,160,178): art+=_path(f'M233 {y}Q241 {y-5} 249 {y}',"#d7e1b4",1.2)
        art+=_path('M241 178V102m-7 12 7-12 7 12',WATER,3)+_circle(328,119,10,"#72995c",INK,1.5)+_circle(335,149,7,"#8cb56e",INK,1.5)+_path('M318 177V101m-7 11 7-11 7 11',WATER,2.5)
    elif kind=='phloem':
        art+=whole_plant(239,200,.73,5,False)+leaf(241,115,200,94,13)+_circle(306,181,9,CORAL,INK,1.3)+_circle(327,185,9,"#c87957",INK,1.3)+_ellipse(162,190,19,9,"#a67950",INK,1.5)
        art+=_path('M205 106Q196 139 224 171m54-64Q288 138 258 170',GOLD,2.2,extra='stroke-dasharray="4 5"')
        art+='<path d="M324 99v92m-10-78h20m-20 19h20m-20 19h20m-20 19h20" stroke="#f1ead4" stroke-width="1.8" fill="none"/><path d="M313 121q11 8 22 0m-22 19q11 8 22 0m-22 19q11 8 22 0" stroke="#d9c78e" stroke-width="1.2" fill="none"/>'
    elif kind=='transpiration':
        art+=soil_surface(184)+whole_plant(238,184,.75,5,False)+_path('M238 170V105m-7 11 7-11 7 11',WATER,3)
        for x,y in [(211,101),(240,91),(269,101)]: art+=_path(f'M {x} {y}q-6-10 0-16q6 6 0 16Z',"#9ad7d1",1.2,"#70b7b6")
        art+=_path('M96 160Q128 151 154 160M337 115Q365 104 385 113',WATER,1.7,extra='stroke-dasharray="4 4"')
    elif kind=='nutrients':
        art+=soil_surface(174)+whole_plant(243,174,.76,5,False)
        for x,y,col in [(142,186,"#ce9066"),(180,197,"#8d9c5c"),(293,191,"#d4b96e"),(334,179,"#7faeb2"),(165,163,"#9d80a5"),(310,160,"#cf8e67")]: art+=_circle(x,y,5,col,INK,1)
        art+=roots(243,173,.63,7)+_path('M146 119Q174 108 202 124m77-6q29-15 54 3',GOLD,1.7,extra='stroke-dasharray="3 4"')
    elif kind=='soil':
        art+='<path d="M82 107Q126 97 170 105T258 104T340 107L396 103V207H82Z" fill="#76573f" stroke="#d0ab7b" stroke-width="2"/><path d="M82 125Q154 117 219 125T345 124L396 119V145H82Z" fill="#9a7752"/><path d="M82 146Q163 139 237 147T396 142V173H82Z" fill="#72583f"/><path d="M82 176Q157 168 231 177T396 171V207H82Z" fill="#5d4a3a"/>'
        art+=_path('M206 91Q202 123 218 148Q231 170 226 204M208 119Q183 135 166 158M216 151Q243 161 264 183M226 179Q205 191 193 205',"#c79b69",3)
        for x,y in [(118,114),(152,131),(330,139),(296,159),(141,181),(353,190)]: art+=_circle(x,y,3,[GOLD,CORAL,"#d8c694"][int(x+y)%3],"none",0)
        art+=_path('M318 125q20-8 28 0t-7 7q-12-7-21 1',"#d4a36e",2)
    elif kind=='rhizosphere':
        art+=soil_surface(112)+roots(239,93,1.1,7)
        for x,y in [(136,118),(171,99),(319,108),(346,155),(153,179),(333,190),(205,201),(283,95)]:
            art+=_circle(x,y,4,[CORAL,GOLD,"#91b7a0"][int(x+y)%3],"none",0)+_path(f'M {x-7} {y}q-4-5-7 0m14 0q4-5 7 0',"#c7a078",1)
        art+=_path('M178 127q-18-7-24 2m-2-5 2 5 5-2M305 126q18-6 24 2m-2-5 2 5 5-2',LEAF_LIGHT,2)
    elif kind=='mycorrhiza':
        # Show the organismal partnership in soil, with a magnified root-cortex inset.
        art+=soil_surface(111)+whole_plant(240,111,.60,5,False)+roots(240,111,1.20,9)
        for d in ['M189 139Q159 119 137 139T103 126','M190 158Q160 183 135 165T99 184','M292 137Q321 117 344 137T380 121','M291 162Q323 185 349 165T383 185','M216 130Q196 114 181 124','M267 130Q285 111 301 121','M207 175Q186 192 172 186','M274 174Q296 195 313 185']:
            art+=_path(d,"#d5c28b",1.5)
        for x,y in [(137,139),(135,165),(344,137),(349,165),(181,124),(301,121)]: art+=_circle(x,y,3,WATER,"none",0)
        art+=_circle(344,111,30,"#785b45",INK,1.8)+_ellipse(344,111,20,18,"#b88a61","#dfc08b",1.2)
        art+=_path('M333 111q11-17 21 0t-10 0m-8 9q8-12 16 0',"#eee0bd",1.5)
    elif kind=='nodules':
        art+=whole_plant(238,105,.62,4,False)+soil_surface(105)+roots(238,105,1.2,8)
        for x,y in [(196,136),(281,149),(171,166),(311,128),(218,184)]:
            art+=_ellipse(x,y,9,7,"#c58a65",INK,1.4)+_circle(x-2,y,1.8,"#563e38","none",0)+_circle(x+2,y-1,1.4,"#563e38","none",0)
    elif kind=='meristem':
        art+=sprig(177,205,.73,4)+sprig(316,205,.73,5)+_ellipse(246,106,40,40,"#d0ae83",INK,2,"" )
        for x,y in [(232,92),(246,88),(259,94),(232,106),(246,106),(260,108),(239,121),(252,121)]: art+=_circle(x,y,5,["#d9c69d","#d2b580"][int(x+y)%2],"#795d4b",1)
        art+=_path('M246 66v-14m-6 8 6-8 6 8M247 148v15',GOLD,2.4)
    elif kind=='rings':
        art+=sprig(152,198,.62,4)+_ellipse(276,143,76,64,"#76553d",INK,2)+_ellipse(276,143,63,53,"#bb8d5f","#e0bf84",2)+_ellipse(276,143,49,41,"#78583e","#cbaa76",2)+_ellipse(276,143,34,29,"#b8885a","#e4cb90",2)+_ellipse(276,143,17,15,"#76553d",INK,1.5)
        art+=_path('M274 78v-17m-8 9 8-9 8 9',LEAF_LIGHT,2)
    elif kind=='phototropism':
        art+=_circle(133,98,26,"#e8bd62",INK,2)+''.join(_line(133+math.cos(a)*34,98+math.sin(a)*34,133+math.cos(a)*43,98+math.sin(a)*43,GOLD,2) for a in [0,1.57,3.14,4.71])
        art+=soil_surface(200)+_path('M231 200Q231 171 247 151Q264 132 257 108',LEAF_DARK,4)+leaf(251,147,216,128,12)+leaf(247,151,278,132,12)+leaf(257,110,277,94,11)
        art+=roots(231,199,.63,4)+_path('M166 112Q197 101 223 112m-9-5 9 5-9 4',GOLD,2.5)
    elif kind=='gravitropism':
        art+=soil_surface(151)+_path('M132 145Q174 143 211 144T249 149',"#b7a27c",9)+_path('M132 137Q174 135 211 136T249 141',"#8e754f",2)
        art+=_path('M244 143Q258 127 278 118Q294 109 300 83',LEAF_DARK,4)+leaf(278,118,251,98,12)+leaf(282,114,315,102,12)
        art+=_path('M244 145Q234 164 241 180Q250 198 239 211M240 178Q217 190 210 206M244 181Q262 191 271 208',"#c29a6e",3)
        art+=_circle(244,145,7,GOLD,INK,1.5)+_path('M344 82v51m-7-10 7 10 7-10',CORAL,2.5)
    elif kind=='hormones':
        art+=whole_plant(241,203,.86,6,True)
        for x,y,col in [(203,119,CORAL),(271,137,GOLD),(209,166,WATER),(279,173,"#c88bb4")]: art+=_circle(x,y,4,col,INK,1)
        art+=_path('M203 119Q221 111 240 122M271 137Q258 146 242 151M209 166Q224 169 239 163M279 173Q260 173 242 174',GOLD,1.5,extra='stroke-dasharray="3 4"')
        art+=_ellipse(338,116,34,28,"#496f52",INK,1.5)+_path('M320 120Q338 84 356 120Q340 139 320 120Z',LEAF_LIGHT,1.4)
    elif kind=='photoperiod':
        art+=_circle(133,90,21,"#edc269",INK,1.8)+_circle(343,90,21,"#546477",INK,1.8)+_path('M332 87q6-7 13 0m-7-7q5-5 10 0',"#dfe4d1",1.4)
        art+=_path('M156 109Q231 57 319 108',GOLD,2,extra='stroke-dasharray="4 4"')+whole_plant(240,204,.77,5,True)
        art+=flower(341,161,5,14,["#c77b75","#e4c27a"])
    elif kind=='defense':
        # Compound leaf with defensive prickles and a feeding caterpillar at the margin.
        art+=_path('M101 202Q187 165 284 121T384 91',LEAF_DARK,4)
        for bx,by,tx,ty,w in [(139,185,111,149,14),(168,174,159,129,15),(198,161,205,117,15),(228,148,260,108,16),(257,135,302,103,14),(286,122,320,151,13)]:
            art+=leaf(bx,by,tx,ty,w,"#6f9b69")
        for x,y in [(153,171),(185,165),(218,151),(247,140),(275,128),(301,115)]:
            art+=_path(f'M {x} {y}l-6-13 11 6Z',CORAL,1.4,CORAL)
        for x,y,r in [(325,177,10),(338,174,9),(351,168,8),(363,160,7)]: art+=_circle(x,y,r,"#a9a064",INK,1.2)
        art+=_ellipse(369,153,6,4,"#51473d",INK,.8)+_path('M326 185v7m15-8v7m14-10v7',"#71684b",1.2)
        for x,y in [(117,194),(303,178),(344,132)]: art+=_circle(x,y,3,GOLD,"none",0)
    elif kind=='xerophyte':
        art+=soil_surface(200)+_path('M245 201V92Q245 77 259 77Q273 77 273 92V201M245 132Q219 131 219 109V97Q219 82 232 82Q245 82 245 98M273 145Q297 143 297 121V110Q297 96 284 96Q273 96 273 111',LEAF_DARK,5,"#6e9b66")
        for y in (107,128,150,171): art+=_path(f'M 250 {y}q10-8 18 0',"#c4d99a",1.3)
        for x,y in [(224,103),(289,122),(240,89),(278,170)]: art+=_path(f'M {x} {y}l-8-5 4 10Z',GOLD,1.1,GOLD)
        art+=roots(257,199,.55,8)+_circle(152,103,14,"#e5bd66",INK,1.5)
    elif kind=='aquatic':
        art+=_path('M82 133Q127 123 168 133T250 133T332 133T397 133V208H82Z',"#87c7bd",1.6,"#315d5a")
        art+=leaf(139,137,180,104,20,"#74a86f")+leaf(140,137,105,105,19,"#82b675")+leaf(343,138,382,111,15,"#81b476")
        art+=_path('M240 205V112M240 174Q222 156 204 149M241 170Q260 151 279 142',"#7fae83",4)+flower(239,105,6,22,["#e5c47a","#e3a88e"])
        for y in (151,163,175,187): art+=_ellipse(241,y,6,3,"#a8d6c2","none",0)
    elif kind=='epiphyte':
        art+=_path('M89 94Q155 78 216 96T386 93',"#886548",14)+_path('M108 90Q171 84 233 100T376 93',"#c39b69",4)
        for x,y in [(155,96),(184,99),(214,101),(248,102)]: art+=_path(f'M {x} {y}Q {x-9} {y+30} {x+4} {y+49} Q {x+13} {y+29} {x} {y}',"#7eaa76",1.6,"#668c65")
        art+=_path('M210 101Q202 128 218 153M235 101Q248 124 230 151M253 102Q269 129 242 154',"#9cb887",3)+leaf(215,139,185,125,12)+leaf(224,142,252,128,12)+flower(225,99,5,14,["#d39bb5","#edcd89"])
    elif kind=='parasite':
        art+=whole_plant(198,202,.82,6,False)+_path('M110 187Q156 173 182 146T218 123Q243 104 269 129T311 148Q339 164 371 134',CORAL,5)
        for x,y in [(157,166),(211,128),(267,130),(327,155)]: art+=_path(f'M {x} {y}q-7 10-3 18m3-18q6 9 9 16',GOLD,2)
        art+=_ellipse(345,103,32,26,"#755b43",INK,1.5)+_path('M318 107Q338 96 365 109M333 105v17m12-17v18',CORAL,2.4)
    elif kind=='carnivory':
        art+=soil_surface(202)+_path('M240 202V146M240 155Q199 116 180 141Q171 163 238 169M241 154Q282 116 301 140Q310 162 243 169',LEAF_DARK,4)
        art+=_path('M180 142Q204 126 239 156Q204 183 180 160ZM301 141Q276 125 242 156Q276 183 301 160Z',"#bb735f",2.2,"#78955d")
        for x,y in [(190,146),(204,148),(218,154),(290,146),(276,148),(262,154)]: art+=_path(f'M {x} {y}l-4-9 8 7',INK,1.2)
        art+=_path('M240 153Q230 132 244 124Q257 123 252 140',"#5c6e4b",3)+_circle(245,128,3,CORAL,INK,1)
        art+=_path('M237 145q-19-23-15-35m17 34q18-23 21-36',GREEN,2.2)
    elif kind=='alternation':
        # Haploid spores, a heart-shaped fern prothallus, and the diploid fern frond.
        art+=_circle(119,141,5,"#d6c39a",INK,1.2)+_circle(131,151,4,"#d6c39a",INK,1)+_circle(115,160,3.5,"#d6c39a",INK,1)
        art+=_path('M141 149Q164 137 184 139m-8-5 8 5-7 5',GOLD,2)
        art+='<path d="M190 142Q192 124 212 122Q225 121 237 132Q249 121 262 123Q282 127 283 144Q281 160 261 170Q246 177 237 189Q229 177 211 170Q193 161 190 142Z" fill="#6c9d70" stroke="#f1ead4" stroke-width="2.2"/>'
        art+=_path('M237 132Q236 150 237 181M236 148Q221 138 205 137M238 149Q254 138 270 138M236 161Q221 156 211 150M238 161Q254 155 265 149',"#d2e2b5",1.3)
        art+=_path('M221 168q-10 8-12 16m31-4q-2 7 0 13m17-23q10 7 12 15',"#b8a77f",1.7)
        art+=_circle(211,145,4,"#d18b68",INK,1)+_circle(258,145,4,"#d18b68",INK,1)+_path('M237 132v-15m-5 6 5-6 5 6',GOLD,1.8)
        art+=_path('M285 148Q302 139 319 141m-8-5 8 5-7 5',GOLD,2)
        art+=_path('M337 195Q341 151 337 101',LEAF_DARK,3)
        for j in range(5):
            by=180-j*15; bx=340-j*.5
            art+=leaf(bx,by,bx-22+j*2,by-8,6,"#79ad79",False)+leaf(bx,by,bx+20-j*2,by-9,6,"#79ad79",False)
        for x,y in [(319,169),(323,154),(326,139),(329,124),(349,162),(350,147),(350,132)]: art+=_ellipse(x,y,2.6,4,"#cf9b58","#f0d18a",.8)
        art+=_path('M348 120Q261 81 162 112',GOLD,1.6,extra='stroke-dasharray="3 5"')+_path('M164 109l-7 3 6 4',GOLD,1.6)
    elif kind=='moss':
        for x,h in [(139,49),(160,76),(184,61),(205,92),(227,71),(251,85),(274,59),(298,79),(324,53),(347,67)]:
            art+=_path(f'M {x} 203Q {x-4} {203-h/2} {x} {203-h}',LEAF_DARK,2.2)
            art+=leaf(x,203-h*.45,x-13,203-h*.54,5,"#7ca876",False)+leaf(x,203-h*.67,x+12,203-h*.77,5,"#80ad76",False)
            art+=_path(f'M {x-3} 203h6',"#b2a07b",1)
        art+=_path('M209 121V73q0-9 8-9t8 9v48',"#bb8e63",3,"#c8a077")+_ellipse(217,65,10,6,"#8d6b4d",INK,1.2)
        for x,y in [(216,54),(218,48),(221,57),(213,57)]: art+=_circle(x,y,2,"#d9d09a","none",0)
    elif kind=='fern':
        art+=_path('M130 192Q155 181 184 187L208 204',"#8d6e48",6)+fern_frond(176,189,.77)+fern_frond(215,197,.87)+fern_frond(262,195,.78)
        for x,y in [(156,161),(170,143),(184,125),(199,109),(231,148),(249,125),(265,107)]: art+=_ellipse(x,y,3,5,GOLD,"#d8bc79",1)
        art+=_path('M335 193Q321 169 334 153Q348 139 368 153Q375 171 356 192Z',INK,1.6,"#7da876")+_path('M337 179Q349 159 367 155',"#d6e4b4",1.3)
        for x,y in [(343,174),(349,170),(355,165),(361,162)]: art+=_circle(x,y,2,CORAL,"none",0)
    elif kind=='seedplants':
        art+=_path('M127 194V110M127 133q-24-23-39-9m39 9q22-23 38-11m-38 36q-25-19-38-5m38 5q21-19 38-8',LEAF_DARK,3)
        art+=leaf(128,132,98,111,12)+leaf(128,132,150,111,12)+leaf(128,168,99,152,11)+leaf(128,168,151,153,11)
        art+=flower(236,112,5,19,["#d59b78","#e8cb83"])+_path('M236 130v65',LEAF_DARK,3)+roots(236,195,.6,4)
        art+='<path d="M311 123Q326 93 342 123L342 158Q326 174 311 158Z" fill="#a67b4f" stroke="#f1ead4" stroke-width="2"/>'+_path('M326 132v27m0-17q-10-11-9-1m9 5q9-10 10 0',"#d7be85",1.8)
    elif kind=='cone':
        art+=_path('M143 95Q167 75 185 95M143 95V199M185 95V199',LEAF_DARK,3)+leaf(145,104,114,84,10)+leaf(182,107,211,83,10)
        art+=_path('M292 80Q255 101 264 145Q270 180 300 199Q331 178 337 145Q345 101 308 80Z',"#916b48",2.5,"#6c5841")
        for j in range(6):
            y=103+j*15; x=280-(abs(2.5-j)*3); w=38+abs(2.5-j)*3
            art+=_path(f'M {x} {y}Q 300 {y-10} {x+w} {y}Q 300 {y+13} {x} {y}Z',"#b28a5b",1.3,"#806345")
        art+=_path('M300 97Q325 80 340 92M299 96Q272 78 257 91',"#d7b875",1.5)+_ellipse(365,174,15,7,"#b59668",INK,1.2)+_path('M354 174h22m-12-5 12 5-12 5',GOLD,1.8)
    elif kind=='angiosperm':
        art+=whole_plant(194,204,.68,5,True)+flower(194,130,5,17)
        art+=_path('M316 114Q360 101 372 143Q371 179 336 183Q305 169 316 114Z',INK,2,"#bd7258")+_path('M342 112Q328 99 326 91',LEAF_DARK,3.5)
        art+=leaf(330,98,349,89,7,"#7ea36b",False)
        art+=_path('M322 129Q329 120 341 119M323 135Q327 130 331 128',"#f1c08c",1.7,extra='opacity=".62"')
        for x,y in [(332,142),(349,153),(361,139),(326,158),(340,167),(353,132)]: art+=_ellipse(x,y,2.2,3.6,"#e3c886","#a95d4e",.6)
    elif kind=='flower':
        art+=_path('M240 201V120M240 154Q212 139 194 127M240 164Q270 143 293 131',LEAF_DARK,4)+leaf(194,127,171,108,13)+leaf(293,131,316,112,13)+roots(240,201,.48,4)
        art+=flower(240,96,6,31,["#c87778","#e5b680","#ce8c80","#dbbd75"])
        art+=_path('M240 100V151m-5-8q-8-9-13-3m18 3q8-9 13-3',GOLD,1.6)+_ellipse(240,153,15,8,"#8b704e",INK,1.3)
    elif kind=='pollination':
        art+=flower(152,153,6,28,["#ce8880","#ddb978"])+flower(328,147,5,28,["#aa8db0","#dfbe7a"])
        art+=_path('M176 144Q226 91 282 126',GOLD,2,extra='stroke-dasharray="4 4"')+_path('M273 122l9 4-7 6',GOLD,2)
        art+=_ellipse(235,115,18,10,"#e4bd5e",INK,1.5)+_circle(219,114,7,"#625446",INK,1.2)+_ellipse(251,115,9,7,"#8b674b",INK,1.2)
        art+=_path('M228 106Q216 89 208 94M238 105Q239 88 248 85M251 110Q266 99 271 104',"#66584b",1.5)+_path('M225 121l-8 10m18-10-2 12m12-11 5 9',"#5e5143",1.2)
        for x,y in [(224,140),(229,137),(234,134)]: art+=_circle(x,y,2,GOLD,"none",0)
    elif kind=='fertilization':
        art+='<path d="M220 82Q177 106 194 173Q211 207 244 204Q278 195 287 169Q301 106 258 82Z" fill="#537c61" stroke="#f1ead4" stroke-width="2.4"/><path d="M210 91Q192 121 206 167Q221 193 243 192Q266 187 276 162Q286 120 267 91Z" fill="#739767" stroke="#c3d29c" stroke-width="1.4"/>'
        art+=_path('M243 57V127Q241 148 230 163',GOLD,3)+_ellipse(230,166,12,8,"#d8886c",INK,1.5)+_circle(248,150,6,WATER,INK,1)+_circle(258,149,6,GOLD,INK,1)+_path('M248 156l-13 8m24-9 10 9',INK,1.3)
        art+=_circle(240,74,7,"#e8c47b",INK,1.3)
    elif kind=='seed':
        art+='<path d="M240 81Q312 77 323 137Q329 184 274 205Q224 217 175 185Q144 164 162 123Q178 91 240 81Z" fill="#8d633f" stroke="#f1ead4" stroke-width="3"/><path d="M240 90Q290 91 301 132Q308 166 269 187Q236 201 196 178Q169 160 181 129Q194 99 240 90Z" fill="#d3b77d" stroke="#e6d19e" stroke-width="1.5"/>'
        art+=_path('M179 131Q174 153 193 171M188 116Q204 100 222 99M270 98Q292 108 296 126',"#efd49a",1.25,extra='opacity=".55"')
        for x,y,r in [(181,116,1.4),(190,105,1),(278,101,1.3),(306,139,1.2),(291,174,1),(205,186,1.2)]: art+=_circle(x,y,r,"#c39b65","none",0,extra='opacity=".72"')
        art+=_path('M231 177Q201 160 214 129Q225 106 247 111Q267 117 264 141Q260 159 239 165L224 184',"#789d68",3)+_path('M239 163Q254 157 266 162',LEAF_DARK,2)+_path('M226 181Q215 193 211 202',"#c5a06e",2)
        art+=_path('M220 133Q231 119 249 123M218 146Q232 137 255 144',"#a4b77a",1.1)+_ellipse(248,118,8,13,"#718b58",INK,1.1)+_ellipse(178,157,2.4,4,"#6b4938",INK,.7)
    elif kind=='germination':
        art+=soil_surface(178)
        art+=_ellipse(132,169,14,9,"#a57b4f",INK,1.5)+_ellipse(240,169,14,9,"#a57b4f",INK,1.5)+_path('M240 168Q237 145 246 127Q257 108 254 89',LEAF_DARK,3)+leaf(253,96,236,83,9)+leaf(252,111,270,101,9)+_path('M240 169Q229 184 236 204',"#c19b6d",2.1)
        art+=_path('M144 158Q179 135 212 158',GOLD,1.5,extra='stroke-dasharray="3 4"')+_path('M261 157Q299 135 327 157',GOLD,1.5,extra='stroke-dasharray="3 4"')+whole_plant(348,175,.45,3,False)
    elif kind=='dormancy':
        art+=_path('M88 174Q140 165 191 174T296 174T397 172V207H88Z',"#bd9868",2,"#785b43")
        for x,y in [(136,184),(211,190),(287,182)]: art+=_ellipse(x,y,15,9,"#956f4d",INK,1.4)+_path(f'M {x-8} {y}Q {x} {y-8} {x+8} {y}',"#c8a675",1)
        art+=_path('M225 194q-2-21 14-35m-14 35q-9 3-14 11',"#8ab16f",2)+leaf(239,162,223,150,8,LEAF_LIGHT,False)+_path('M319 99Q345 83 368 101M319 99Q345 119 368 101M343 85v32',"#b6a889",2)
        art+=_circle(345,101,13,"#52617a",INK,1.4)+_path('M345 92v10l7 4',INK,1.5)
    elif kind=='fruit':
        # A fruiting twig plus a cut berry reveals seeds and fleshy pericarp.
        art+=_path('M91 110Q158 130 222 106T382 105',"#795b42",5)
        art+=leaf(134,121,108,96,12,"#83ab70")+leaf(208,110,229,84,13,"#8db576")+leaf(321,109,345,84,13,"#7da66e")
        art+=_path('M165 117Q125 103 116 134Q109 164 144 184Q166 195 180 180Q204 193 221 175Q242 147 218 125Q199 109 165 117Z',INK,2.2,"#b85e4e")
        art+=_path('M125 132Q116 148 132 169',"#f0b18c",2,extra='opacity=".72"')+_path('M127 151Q128 166 142 175',"#793d3d",1,extra='opacity=".4"')
        art+=_path('M171 118Q167 103 179 91M174 102Q189 90 199 95Q187 107 174 106Z',LEAF_DARK,2,"#78a66d")
        for x,y,r in [(148,127,1.3),(158,139,1),(173,128,1.1),(191,139,1.2),(207,158,1),(190,169,1.2),(152,163,1)]: art+=_circle(x,y,r,"#e5ab7b","none",0,extra='opacity=".75"')
        art+=_path('M292 120Q269 105 259 128Q251 149 273 170Q289 183 302 169Q321 152 313 132Q309 122 292 120Z',INK,2,"#d27b53")
        art+=_path('M266 131Q260 146 275 162',"#f4c08c",1.7,extra='opacity=".7"')+_ellipse(291,130,4,2,"#f0b783","none",0,extra='opacity=".8"')
        art+=_ellipse(358,150,28,31,"#a65748",INK,2)+_ellipse(358,150,20,23,"#db9866","#f0d3a1",1.3)
        for x,y in [(353,140),(364,140),(358,151),(365,159),(352,160)]: art+=_ellipse(x,y,2.4,4,"#f6dfa6","#84573f",.8)
    elif kind=='dispersal':
        art+=_path('M154 204Q156 159 153 113',LEAF_DARK,3)+_circle(153,105,9,"#a98662",INK,1.2)
        for j in range(12):
            a=2*math.pi*j/12; x=153+math.cos(a)*29; y=104+math.sin(a)*18
            art+=_path(f'M 153 105Q {_n((153+x)/2)} {_n((105+y)/2-5)} {_n(x)} {_n(y)}',"#d0bf92",1)
            art+=_path(f'M {_n(x)} {_n(y)}L {_n(x+math.cos(a)*16)} {_n(y+math.sin(a)*9)}M {_n(x+math.cos(a)*16)} {_n(y+math.sin(a)*9)}l -4 -1 3 4Z',"#d0bf92",1)
        art+=_path('M207 157Q234 130 260 145T315 139',WATER,2,extra='stroke-dasharray="4 4"')+_ellipse(277,153,11,5,"#a87e52",INK,1)
        art+=_path('M327 181Q343 156 368 173Q385 187 371 198H330Z',INK,1.5,"#88704e")+_circle(347,176,4,"#d0b17b",INK,1)+_path('M325 164h43',GOLD,1.5,extra='stroke-dasharray="3 4"')
    elif kind=='vegetative':
        art+=soil_surface(164)+whole_plant(140,164,.53,4,True)+whole_plant(351,164,.53,4,False)
        art+=_path('M141 164Q185 168 220 175Q267 183 307 171Q333 166 351 164',LEAF_DARK,3)
        for x,y in [(211,173),(276,178),(313,170)]: art+=_path(f'M {x} {y}v22m-8-8 8 8 8-8',"#c69a69",2)
        art+=_ellipse(267,194,18,9,"#a8764f",INK,1.4)+_ellipse(267,194,8,4,"#d0a575","none",0)
    elif kind=='movement':
        art+=_path('M239 203V135',LEAF_DARK,4)+leaf(239,160,204,134,13)+leaf(239,151,274,125,13)+leaf(239,140,212,111,12)+leaf(239,139,266,108,12)
        art+=_path('M307 195V146',LEAF_DARK,4)+leaf(307,174,289,165,11,"#a1ba75",False)+leaf(307,162,326,154,11,"#9bb374",False)+leaf(307,149,293,143,10,"#a4b87b",False)
        art+=_line(176,111,213,127,GOLD,1.7)+_path('M207 121l6 6-8 1',GOLD,1.7)
        art+=_circle(166,106,4,CORAL,INK,1)
    elif kind=='abscission':
        art+=_path('M102 118Q173 98 237 123T375 111',LEAF_DARK,5)+leaf(152,111,122,88,15)+leaf(206,116,180,86,14)+leaf(250,124,277,94,15)+leaf(316,119,349,94,13)
        art+=leaf(272,124,300,165,15,"#d4aa63")+leaf(168,113,151,151,14,"#c89159")+_path('M290 160Q281 171 271 176',GOLD,1.5,extra='stroke-dasharray="3 3"')
        for x,y in [(154,173),(308,189),(338,179)]: art+=_path(f'M {x} {y}q8-9 16 0q-8 8-16 0Z',"#ba8a5d",1.2,"#d0a06b")
    elif kind=='symbiosis':
        art+=whole_plant(240,121,.58,4,False)+_path('M82 124Q123 116 165 124T247 124T329 124T398 124V208H82Z',"#a47b55",1.5,"#6f533c")
        art+=roots(240,121,1.08,8)
        for d in ['M180 153Q155 138 137 156T107 147','M188 176Q152 195 123 178','M292 158Q326 137 345 154T374 145','M288 183Q328 200 359 179']:
            art+=_path(d,"#d2bc8f",1.8)
        for x,y in [(129,154),(350,154),(153,187),(335,185)]: art+=_circle(x,y,4,CORAL,INK,1)
    elif kind=='drought':
        art+=_path('M83 174Q128 166 169 173T254 174T340 171T398 175V207H83Z',"#c19c6e",1.5,"#886747")
        art+=_path('M241 176V98Q241 83 257 83Q272 83 272 99V176M241 132Q215 130 215 108V99Q215 86 228 86Q241 86 241 99M272 144Q297 143 297 121V109Q297 96 285 96Q272 96 272 110',LEAF_DARK,4,"#719a62")
        for y in (107,126,146,163): art+=_path(f'M 246 {y}q10-7 20 0',"#d2dca0",1.2)
        art+=roots(256,175,.62,8,"#b9956e")+_circle(144,99,20,"#e3bb66",INK,1.6)
        art+=_path('M337 118q-12-15 0-27q12 12 0 27Z',WATER,1.3,"#80c1ca")
    elif kind=='diversity':
        art+=_path('M91 204Q142 196 190 204T291 202T397 204',"#b18b63",2)
        # Four recognizable body plans: moss, fern, conifer and flowering herb.
        for x,h in [(112,26),(126,34),(139,24),(153,30)]:
            art+=_path(f'M {x} 201v-{h}m0 {h-10}l-7-6m7 10 7-6',LEAF_DARK,1.8)
        art+=fern_frond(205,197,.56)
        art+=_path('M282 196V105m0 30-23-18m23 18 22-20m-22 44-24-18m24 18 23-17',LEAF_DARK,3)
        for x,y in [(259,117),(304,115),(258,145),(305,141)]: art+=leaf(282,y,x,y-16,7)
        art+=whole_plant(354,199,.50,4,True)
    else:
        # A botanical sprig is the fallback, though the registry is designed to cover every subject.
        art+=sprig(239,204,1,5)
    return art
