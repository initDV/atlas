#!/usr/bin/env python3
"""Generate original processor pipeline/cache holograms CPU-026–038 (excluding pilot IDs)."""
from __future__ import annotations
import json,sys
from pathlib import Path
from xml.sax.saxutils import escape
ROOT=Path(__file__).resolve().parents[1]; OUT=ROOT/"domains/001-processeur/holograms"; MANIFEST=ROOT/"domains/001-processeur/manifest.json"
RESEARCH="../../../docs/reports/DOMAIN-1-RESEARCH-BATCH-03.md"
sys.path.insert(0,str(ROOT/"tooling"))
from generate_pilot import BLUE,CYAN,DARK,GOLD,GREEN,INK,PINK,WHITE,Scene,defs
SUBJECTS=[
("cpu-026-conflit-structurel","CPU-026 — Conflit structurel du pipeline","Deux opérations simultanées réclament un port matériel unique; l'arbitrage retarde l'une d'elles. Un cœur avec caches séparées est présenté comme une autre organisation possible.",("Conflit structurel","Même ressource","Attente · partage"),"hazard structurel pipeline ressource conflit stall mémoire"),
("cpu-027-dependances-donnees","CPU-027 — Dépendances de données RAW, WAR et WAW","RAW exprime un vrai flux producteur-consommateur; WAR et WAW sont des dépendances de nom qui peuvent compter dans des pipelines complexes.",("Dépendances","RAW · WAR · WAW","Valeur ou nom"),"RAW WAR WAW dépendance données registre pipeline"),
("cpu-028-forwarding-bulle","CPU-028 — Transfert direct et attente du pipeline","Le résultat ALU est contourné vers une opération dépendante; une charge trop tardive impose encore une bulle avant la reprise.",("Bypass et bulle","ALU → ALU","Load-use · attente"),"forwarding bypass pipeline bulle load-use hazard"),
("cpu-030-speculation-retour-arriere","CPU-030 — Exécution spéculative et retour arrière","Une voie prédite avance provisoirement; si la prédiction est fausse, les instructions transitoires sont annulées et le flot correct reprend.",("Exécution spéculative","Prédire · vérifier","Squash · reprendre"),"spéculation branchement mauvaise prédiction squash rollback retirement"),
("cpu-031-cache-l1-instructions","CPU-031 — Cache L1 d'instructions","Exemple d'I-cache optionnelle entre le sous-système mémoire et fetch : une demande trouvée répond depuis le cache, un défaut récupère les données.",("Cache I$ près du fetch","Hit · ligne proche","Défaut · mémoire"),"instruction cache L1 I-cache fetch hit miss instructions"),
("cpu-033-cache-l2","CPU-033 — Cache L2","Exemple de niveau intermédiaire : un défaut L1 se dirige vers le L2, qui peut répondre ou demander le niveau suivant.",("Niveau L2","Défaut L1 → L2","Exemple"),"cache L2 niveau intermédiaire miss hiérarchie mémoire"),
("cpu-034-cache-l3-llc-partage","CPU-034 — Cache L3 ou LLC partagé","Exemple de dernier niveau partagé : plusieurs caches proches des cœurs rejoignent un LLC avant l'accès à la mémoire externe.",("L3 · LLC partagé","Plusieurs cœurs","Mémoire ensuite"),"cache L3 LLC partagé cœurs mémoire hiérarchie"),
("cpu-036-ligne-cache-localite","CPU-036 — Ligne de cache et localité","Une demande à une adresse peut remplir une ligne contenant des adresses voisines; leur réutilisation illustre la localité spatiale.",("Ligne de cache","Bloc contigu","Voisins réutilisés"),"cache line ligne bloc localité spatiale adresse"),
("cpu-037-ensembles-voies-tags","CPU-037 — Ensembles, voies et étiquettes","Modèle set-associative : l'index choisit un ensemble, plusieurs tags de voies sont comparés et un hit sélectionne la ligne.",("Cache associatif","Index · voies","Tags · hit"),"cache set associative ensembles voies tags index offset"),
("cpu-038-succes-defaut-latence","CPU-038 — Succès, défaut et latence de cache","Un hit suit un trajet proche; un miss descend vers un niveau inférieur puis ramène la donnée, avec un coût relatif plus long.",("Hit ou défaut","Trajet court / long","Latence relative"),"cache hit miss succès défaut latence mémoire"),
]
def txt(s,text,x,y,color=WHITE,size=11): return

def box(s,x,y,w,h,color=CYAN,rx=5,fill="#0b2935",width=1.5): s.rect(x,y,w,h,fill,color,width,rx,.98)
def node(s,x,y,w,h,color=CYAN,depth=14): s.cube(x,y,w,h,depth,color)
def callout(text,x,y,color,size=16):
    return f'<text x="{x}" y="{y}" font-family="Arial, Helvetica, sans-serif" font-size="{size}" font-weight="700" text-anchor="middle" fill="{color}" stroke="{INK}" stroke-width="2" paint-order="stroke">{escape(text)}</text>'
def doc(title,desc,labels,s,caption):
    notes='\n'.join((callout(labels[0],240,43,WHITE),callout(caption,240,75,GREEN),callout(labels[1],145,267,BLUE),callout(labels[2],335,267,GOLD)))
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 300" preserveAspectRatio="xMidYMid meet" data-safe-margin="8%"><title>{escape(title)}</title><desc>{escape(desc)}</desc>{defs()}<ellipse cx="240" cy="236" rx="150" ry="5" fill="#01080d" opacity=".34"/><g class="atlas-motion parallax" data-safe-bounds="42 32 396 234">{s.render()}</g>{notes}</svg>'

def structural():
    s=Scene();box(s,185,92,110,51,GOLD);box(s,58,130,77,45,CYAN);box(s,345,130,77,45,PINK)
    s.trace([(135,151),(160,151),(185,117)],CYAN,2);s.trace([(345,151),(321,151),(295,125)],PINK,2)
    # One single-port memory resource; second request waits in an explicit queue.
    node(s,198,209,82,28,BLUE);s.path([(208,147),(208,165),(218,177)],CYAN,2);s.path([(270,147),(270,165),(258,177)],PINK,2)
    box(s,65,198,89,25,PINK,3);s.path([(112,175),(112,187),(110,198)],PINK,1.8,"3 4",.9)
    for i in range(3): s.rect(356+i*20,193,12,25,"#0b2935",(CYAN,GOLD,GREEN)[i],1.2,2)
    s.path([(345,174),(345,206),(356,206)],GREEN,1.8);s.path([(383,206),(420,206)],GREEN,1.8)
    for i in range(4): s.line(205+i*18,181,205+i*18,188,GOLD,1.2,.8)
    return s

def dependencies():
    s=Scene(); colors=(CYAN,GOLD,PINK); ys=(108,148,188)
    # Three instruction tokens on separate tracks, with dataflow and name-only hazards.
    for i,y in enumerate(ys):
        node(s,64,y+16,59,28,colors[i],12);box(s,340,y,70,32,colors[i],3)
        s.trace([(123,y+2),(176,y+2),(206,y+20),(255,y+20),(281,y+16),(340,y+16)],colors[i],1.8)
    s.path([(153,117),(174,117),(174,157),(198,157)],CYAN,2.2)
    s.path([(154,157),(182,157),(182,197),(199,197)],GOLD,1.6,"4 4",.9)
    s.path([(153,197),(190,197),(190,117),(200,117)],PINK,1.6,"4 4",.9)
    for y in ys: s.circle(306,y+16,4,GOLD,WHITE,.6)
    # Register-name capsules; the connecting strokes distinguish flow from name reuse.
    for i,c in enumerate(colors): s.rect(203+i*38,91,26,15,"#0b2935",c,1.2,7)
    return s

def forwarding():
    s=Scene();steps=[(57,132,CYAN),(169,132,GOLD),(281,132,PINK),(372,132,BLUE)]
    for x,y,c in steps: node(s,x,y,54,39,c,12)
    for i in range(3): s.trace([(111+i*112,152),(169+i*112,152)],steps[i][2],1.8)
    # Forwarded ALU result bypasses the register bank to the next ALU input.
    s.path([(194,132),(194,108),(306,108),(306,132)],GREEN,2.5,"8 5",.9,True)
    box(s,172,198,64,25,BLUE,3);s.path([(140,171),(140,211),(172,211)],BLUE,1.8)
    s.path([(206,171),(206,185),(204,185),(204,198)],PINK,1.8,"3 4")
    s.rect(185,191,38,13,"#0b2935",PINK,1.2,2)
    for i in range(5): s.line(253+i*21,193,253+i*21,215,(CYAN,GOLD,PINK,BLUE,GREEN)[i],1.4,.9)
    s.path([(250,220),(359,220),(359,174)],GREEN,1.7,"6 5",.8)
    return s

def speculation():
    s=Scene();node(s,60,159,58,34,CYAN);box(s,147,145,57,40,GOLD);s.trace([(118,159),(147,159)],CYAN,2)
    # Correct and speculative branches leave the resolved condition point.
    node(s,264,145,70,35,GREEN);node(s,264,210,70,35,PINK)
    s.trace([(204,158),(232,158),(232,164),(264,164)],GREEN,2.2)
    s.trace([(204,166),(232,166),(232,226),(264,226)],PINK,2.2)
    for i in range(3): s.rect(348+i*24,100,15,26,"#0b2935",GREEN,1.2,3)
    for i in range(3):
        x=346+i*26;s.rect(x,212,16,24,"#0b2935",PINK,1.2,3);s.path([(x+2,214),(x+14,234)],PINK,1.3)
    # Retirement order and a visible squash marker.
    s.path([(334,117),(377,117),(377,157),(419,157)],GREEN,2)
    s.path([(334,226),(371,226),(371,181)],PINK,1.8,"4 5",.85)
    s.path([(365,174),(378,187),(391,174)],GOLD,2.4);s.path([(365,187),(378,174),(391,187)],GOLD,2.4)
    s.cube(192,224,45,16,12,BLUE)
    return s

def icache():
    s=Scene();box(s,58,130,67,42,GOLD);box(s,177,108,118,72,CYAN);box(s,348,130,72,42,PINK)
    s.trace([(125,151),(177,151)],GOLD,2);s.trace([(295,142),(321,142),(348,151)],CYAN,2)
    # Small set of instruction-line tiles inside the I-cache volume.
    for r in range(2):
        for c in range(3): s.rect(192+c*27,121+r*29,21,18,"#0b2935",(CYAN,BLUE,GOLD)[c],1.1,2)
    # Miss allocates a line and returns instruction beats to IF.
    box(s,184,203,100,24,BLUE,3);s.path([(383,172),(383,214),(284,214)],PINK,1.8,"5 4",.9)
    for i in range(4): s.rect(212+i*16,211,9,8,(CYAN,BLUE,GOLD,GREEN)[i],"none",0,1)
    s.trace([(225,203),(225,181)],GREEN,1.8)
    s.path([(90,130),(90,107),(237,107)],GOLD,1.5,"4 4",.75)
    return s

def l2():
    s=Scene();box(s,65,137,59,43,CYAN);box(s,161,124,77,54,BLUE);box(s,275,106,87,70,GOLD);box(s,388,132,46,40,PINK)
    s.trace([(124,158),(161,151)],CYAN,2);s.trace([(238,151),(275,141)],BLUE,2);s.trace([(362,141),(388,151)],GOLD,2)
    for i in range(4): s.rect(286+i*16,119,12,11,"#0b2935",(CYAN,BLUE,PINK,GREEN)[i],1,2)
    # return path is visually distinct from the downward miss request
    s.path([(411,172),(411,206),(199,206),(199,178)],GREEN,2,"7 5",.9,True)
    s.circle(273,141,5,PINK,WHITE,.8)
    node(s,182,222,37,15,CYAN,9)
    return s

def l3():
    s=Scene();
    # Three cores/L1 branches converge into one shared LLC volume.
    for i,(x,c) in enumerate(((60,CYAN),(60,GOLD),(60,PINK))):
        y=96+i*57;box(s,x,y,54,32,c,4);box(s,144,y,52,32,(CYAN,GOLD,PINK)[i],4)
        s.trace([(114,y+16),(144,y+16)],c,1.6)
        s.path([(196,y+16),(225,y+16),(225,159+i*2),(258,159+i*2)],c,1.7)
    node(s,258,190,105,45,BLUE,17);box(s,391,139,48,42,GOLD)
    s.trace([(363,160),(391,160)],BLUE,2)
    for i in range(5): s.rect(271+i*17,142,12,10,"#0b2935",(CYAN,BLUE,GOLD,PINK,GREEN)[i],1,2)
    s.path([(414,181),(414,210),(363,210)],GREEN,1.7,"4 4",.9)
    return s

def line_locality():
    s=Scene();box(s,63,132,88,47,GOLD);s.trace([(151,155),(190,155)],GOLD,2)
    # Address strip contains the requested word and adjacent words in the fetched line.
    x0=169
    for i in range(8):
        color=PINK if i==3 else ((CYAN,BLUE,GREEN,GOLD)[i%4])
        s.rect(x0+i*34,128,31,55,"#0b2935",color,1.3,2)
        s.line(x0+i*34+7,142,x0+i*34+24,142,color,1.1,.9)
        s.line(x0+i*34+7,153,x0+i*34+20,153,color,1,.7)
    s.path([(169,119),(169,193),(439,193),(439,119)],GOLD,1.8)
    # neighbor reuse arcs return to later requests
    for i in (2,4,5,6):
        x=x0+i*34+15;s.path([(x,183),(x,209),(x,218)],GREEN,1.5,"3 4",.8)
        s.circle(x,217,3,GREEN,WHITE,.5)
    node(s,223,230,125,12,BLUE,8)
    return s

def set_assoc():
    s=Scene();
    # Address field geometry: offset / set index / tag (variable width, illustrative).
    fields=[(62,95,90,CYAN),(152,95,66,GOLD),(218,95,184,PINK)]
    for x,y,w,c in fields: s.rect(x,y,w,30,"#0b2935",c,1.4,3)
    # two sets, each with four candidate ways; selected tags compare in parallel.
    for row in range(2):
        y=143+row*37
        s.rect(103,y,277,29,"#0b2935",CYAN if row==0 else BLUE,1.2,3)
        s.rect(65,y,28,29,"#123946",GOLD,1.2,3)
        for col in range(4):
            x=112+col*64
            s.rect(x,y+5,48,18,"#0a2632",(CYAN,GOLD,PINK,GREEN)[col],1.1,2)
            s.circle(x+24,y+14,2.3,(CYAN,GOLD,PINK,GREEN)[col],WHITE,.5)
    s.path([(186,125),(186,138),(241,138),(241,143)],GOLD,1.8)
    s.path([(313,125),(313,136),(350,136),(350,143)],PINK,1.6,"4 4",.8)
    s.trace([(380,157),(417,157)],GREEN,1.8)
    s.path([(93,157),(101,157)],GOLD,1.5)
    return s

def hit_miss():
    s=Scene();box(s,59,133,65,42,GOLD);box(s,163,102,94,58,CYAN);box(s,163,183,94,46,PINK);box(s,331,139,82,42,BLUE)
    s.trace([(124,146),(163,131)],CYAN,2);s.trace([(124,161),(143,161),(143,206),(163,206)],PINK,2)
    # Short hit and longer miss path; lower tier's response returns toward the requester.
    s.trace([(257,122),(291,122),(331,151)],GREEN,2.4)
    s.path([(257,205),(291,205),(291,227),(310,227)],PINK,2)
    node(s,310,228,65,17,GOLD,10)
    s.path([(343,228),(404,228),(404,181)],GOLD,1.7,"5 5",.9)
    s.path([(331,157),(303,157),(303,174),(257,204)],BLUE,1.6,"4 4",.8)
    for i in range(3): s.line(340+i*24,193,340+i*24,210,(CYAN,BLUE,GOLD)[i],2,.9)
    return s

BUILDERS=[structural,dependencies,forwarding,speculation,icache,l2,l3,line_locality,set_assoc,hit_miss]
CAPTIONS=["deux requêtes · un seul port","vrai flux vs noms réutilisés","bypass rapide · load-use retardé","valider le bon chemin, jeter l'autre","cache I$ optionnel","intermédiaire, privé ou partagé selon le cœur","LLC commun : exemple d'organisation","charger des voisins peut aider","indexer, comparer les tags, choisir une voie","un défaut suit un trajet plus long"]
def main():
    manifest=json.loads(MANIFEST.read_text(encoding="utf-8"));entries=list(manifest["holograms"]);known={Path(x["metadata"]).stem for x in entries}
    for (ident,title,description,labels,triggers),build,caption in zip(SUBJECTS,BUILDERS,CAPTIONS,strict=True):
        (OUT/f"{ident}.svg").write_text(doc(title,description,labels,build(),caption),encoding="utf-8")
        meta={"id":ident,"title_fr":title,"domain_id":"processor","description_fr":description,"triggers":[triggers],"svg":f"holograms/{ident}.svg","research_report":RESEARCH}
        mp=OUT/f"{ident}.json";mp.write_text(json.dumps(meta,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
        if mp.stem not in known: entries.append({"metadata":f"holograms/{ident}.json","svg":f"holograms/{ident}.svg"});known.add(mp.stem)
    manifest["holograms"]=entries;manifest["version"]="0.5.0"
    batches=manifest.get("research_batches",[])
    if "../../docs/reports/DOMAIN-1-RESEARCH-BATCH-03.md" not in batches: batches.append("../../docs/reports/DOMAIN-1-RESEARCH-BATCH-03.md")
    manifest["research_batches"]=batches;MANIFEST.write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print("Generated batch 03: ten processor pipeline/cache holograms")
if __name__=="__main__":main()
