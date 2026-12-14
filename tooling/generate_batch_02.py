#!/usr/bin/env python3
"""Generate original isometric processor holograms CPU-014–018 and CPU-020–024."""
from __future__ import annotations
import json
import sys
from pathlib import Path
from xml.sax.saxutils import escape
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"domains/001-processeur/holograms"; MANIFEST=ROOT/"domains/001-processeur/manifest.json"
RESEARCH="../../../docs/reports/DOMAIN-1-RESEARCH-BATCH-02.md"
sys.path.insert(0,str(ROOT/"tooling"))
from generate_pilot import BLUE,CYAN,DARK,GOLD,GREEN,INK,PINK,WHITE,Scene,defs

SUBJECTS=[
("cpu-014-unite-controle","CPU-014 — Unité de contrôle","Le décodeur interprète une instruction et pilote les sélections, opérations et autorisations d'écriture d'un cœur pédagogique.",("Contrôle CPU","Décoder","Piloter"),"unité contrôle decoder signaux chemin données RISC-V"),
("cpu-015-registres-generaux","CPU-015 — Registres généraux","Exemple RV32I : trente-deux registres x0–x31; x0 lit toujours zéro, tandis que le nombre de ports dépend du cœur.",("Registres RV32I","x0–x31","x0 = zéro"),"RISC-V registres généraux x0 x31 fichier registres"),
("cpu-016-registre-etat-drapeaux","CPU-016 — Registre d'état et drapeaux x86","Exemple x86 : CF, ZF, SF et OF résument certains résultats; leur mise à jour dépend de l'instruction.",("Drapeaux x86","CF · ZF","SF · OF"),"x86 registre état EFLAGS flags CF ZF SF OF"),
("cpu-017-compteur-programme","CPU-017 — Compteur ordinal et PC","Dans un modèle RV32I, le PC fournit l'adresse de l'instruction; il avance séquentiellement ou est redirigé par un saut.",("Compteur ordinal","PC · fetch","+4 ou cible"),"program counter PC RISC-V fetch branchement saut"),
("cpu-018-unite-flottante","CPU-018 — Unité flottante et registres","L'extension RISC-V F ajoute des opérations binary32, les registres f0–f31 et fcsr; elle n'est pas présente dans tout CPU.",("Extension RISC-V F","f0–f31","binary32 · fcsr"),"FPU RISC-V extension F flottant IEEE 754 fcsr"),
("cpu-020-unite-load-store","CPU-020 — Unité load/store et interface mémoire","La LSU calcule les adresses des charges et stockages et échange des requêtes/réponses avec la mémoire; files et ports varient selon le cœur.",("Unité LSU","Load · store","Adresse · données"),"LSU load store unité mémoire ports exécution"),
("cpu-021-recuperation-instruction","CPU-021 — Récupération d'instruction","Le fetch présente le PC à l'interface d'instructions, reçoit un mot valide ou attend, puis continue ou redirige le flot.",("Fetch instruction","PC → mémoire","Mot · validité"),"instruction fetch PC mémoire cache réponse"),
("cpu-022-decodage-microcode","CPU-022 — Décodage et micro-opérations","Certaines microarchitectures traduisent des instructions en µops et emploient du microcode pour certaines séquences complexes.",("Décodage interne","Instruction → µops","Microcode parfois"),"microcode décodeur instruction micro opérations uops x86"),
("cpu-023-format-instruction-binaire","CPU-023 — Champs d'une instruction machine","Exemple RISC-V R-type 32 bits : opcode, rd, funct3, rs1, rs2 et funct7 occupent des champs définis pour ce format.",("Format R · RISC-V","Champs 32 bits","opcode · regs"),"instruction binaire RISC-V format R opcode funct3 rs1 rs2 rd"),
("cpu-024-cycle-instruction","CPU-024 — Cycle d'une instruction","Modèle pédagogique : fetch, décodage, exécution, mémoire éventuelle et écriture éventuelle; un pipeline chevauche plusieurs instructions.",("Cycle pédagogique","Fetch → execute","Étapes variables"),"cycle instruction fetch decode execute memory writeback pipeline"),
]

def txt(s,text,x,y,color=WHITE,size=11):
    # Diagram semantics are encoded graphically; reserve SVG text for three safe-margin callouts.
    return
def box(s,x,y,w,h,name,color=CYAN):
    s.rect(x,y,w,h,"#0b2935",color,1.5,5,.98); txt(s,name,x+w/2,y+h/2+4,color,11)
def doc(title,desc,labels,s,caption):
    notes='\n'.join((f'<text x="240" y="43" font-family="Arial, Helvetica, sans-serif" font-size="16" font-weight="700" text-anchor="middle" fill="{WHITE}" stroke="{INK}" stroke-width="2" paint-order="stroke">{escape(labels[0])}</text>',f'<text x="240" y="75" font-family="Arial, Helvetica, sans-serif" font-size="16" font-weight="700" text-anchor="middle" fill="{GREEN}" stroke="{INK}" stroke-width="2" paint-order="stroke">{escape(caption)}</text>',f'<text x="145" y="267" font-family="Arial, Helvetica, sans-serif" font-size="16" font-weight="700" text-anchor="middle" fill="{BLUE}" stroke="{INK}" stroke-width="2" paint-order="stroke">{escape(labels[1])}</text>',f'<text x="335" y="267" font-family="Arial, Helvetica, sans-serif" font-size="16" font-weight="700" text-anchor="middle" fill="{GOLD}" stroke="{INK}" stroke-width="2" paint-order="stroke">{escape(labels[2])}</text>'))
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 300" preserveAspectRatio="xMidYMid meet" data-safe-margin="8%"><title>{escape(title)}</title><desc>{escape(desc)}</desc>{defs()}<ellipse cx="240" cy="236" rx="150" ry="5" fill="#01080d" opacity=".34"/><g class="atlas-motion parallax" data-safe-bounds="42 32 396 234">{s.render()}</g>{notes}</svg>'

def control():
    s=Scene(); box(s,62,113,87,52,"Instr.\ndecode",CYAN); box(s,195,84,90,58,"Contrôle",GOLD); box(s,333,113,85,52,"Datapath",PINK)
    s.trace([(149,139),(172,139),(195,116)],CYAN,2); s.trace([(285,111),(309,111),(333,127)],GOLD,2)
    s.trace([(285,132),(310,132),(333,151)],PINK,1.7)
    s.cube(207,206,65,21,19,BLUE); txt(s,"ALU",239,194,WHITE,12)
    s.path([(240,142),(240,165),(240,177)],GOLD,2.1); s.path([(195,149),(175,149),(175,195),(207,195)],BLUE,1.6)
    for i,c in enumerate((CYAN,GOLD,PINK)): s.circle(170+i*16,139,2.8,c,WHITE,.6)
    return s

def registers():
    s=Scene(); s.cube(170,212,145,40,28,BLUE); txt(s,"Fichier de registres",242,188,WHITE,13)
    for i in range(8):
        x=185+(i%4)*31;y=196+(i//4)*19
        s.rect(x,y,23,12,"#0b2935",GOLD if i==0 else CYAN,1,2)
        txt(s,"x0" if i==0 else f"x{i*4}",x+11.5,y+9,GOLD if i==0 else WHITE,7)
    box(s,57,102,67,37,"Lecture A",CYAN); box(s,57,158,67,37,"Lecture B",BLUE);box(s,355,126,66,39,"Écriture",GOLD)
    s.trace([(124,120),(148,120),(148,187),(170,187)],CYAN,1.8); s.trace([(124,176),(158,176),(158,205),(170,205)],BLUE,1.8)
    s.trace([(315,202),(338,202),(338,146),(355,146)],GOLD,1.8)
    s.path([(185,165),(185,152),(211,152)],GOLD,2.2); txt(s,"0",206,147,GOLD,10)
    return s

def flags():
    s=Scene(); box(s,58,120,95,54,"ALU\nrésultat",CYAN); box(s,190,104,105,78,"EFLAGS\nx86",GOLD); box(s,330,120,95,54,"Branche\nconditionnelle",PINK)
    s.trace([(153,147),(190,147)],CYAN,2); s.trace([(295,143),(330,143)],GOLD,2)
    for i,(name,col) in enumerate((("CF",CYAN),("ZF",GOLD),("SF",BLUE),("OF",PINK))):
        x=202+(i%2)*42;y=125+(i//2)*31
        s.rect(x,y,33,21,"#0b2935",col,1.2,3);txt(s,name,x+16.5,y+14,col,10)
    for i in range(4): s.line(337+i*21,185,337+i*21,203,(CYAN,GOLD,BLUE,PINK)[i],1.7)
    s.path([(337,203),(400,203)],WHITE,1.1,"3 4",.8);txt(s,"selon instruction",368,220,WHITE,9)
    return s

def pc():
    s=Scene(); box(s,64,113,84,50,"PC",GOLD);box(s,190,111,91,52,"Fetch",CYAN);box(s,335,88,82,43,"Instruction",BLUE);box(s,335,160,82,43,"Branche / saut",PINK)
    s.trace([(148,138),(190,138)],GOLD,2);s.trace([(281,124),(310,124),(335,110)],CYAN,2)
    s.path([(368,131),(368,160)],PINK,2.2);s.path([(335,181),(299,181),(299,214),(104,214),(104,163)],PINK,2)
    s.cube(176,208,73,19,17,GOLD);txt(s,"+4",212,197,GOLD,12)
    s.trace([(249,208),(276,208),(276,188),(299,188)],GOLD,1.4)
    s.circle(299,181,3,PINK,WHITE,.7);txt(s,"cible",324,221,PINK,9)
    return s

def fpu():
    s=Scene();box(s,60,119,76,43,"IEEE\nbinary32",CYAN);box(s,194,96,93,66,"FPU",PINK);box(s,345,107,79,42,"Résultat",GOLD)
    s.trace([(136,139),(166,139),(194,128)],CYAN,2);s.trace([(287,128),(316,128),(345,128)],GOLD,2)
    for i in range(8):
        x=171+(i%4)*33;y=187+(i//4)*22
        s.rect(x,y,26,15,"#0b2935",(BLUE,CYAN,GOLD,PINK)[i%4],1,2);txt(s,f"f{i*4}",x+13,y+11,WHITE,8)
    s.cube(188,217,117,17,16,BLUE);txt(s,"f0–f31",246,213,WHITE,10)
    s.trace([(240,162),(240,177),(240,185)],PINK,1.8);s.path([(136,139),(148,139),(148,195),(171,195)],BLUE,1.4)
    box(s,321,181,71,32,"fcsr",GREEN);s.trace([(287,151),(307,151),(307,197),(321,197)],GREEN,1.4)
    return s

def lsu():
    s=Scene();box(s,60,123,85,51,"Registres\nbase / valeur",BLUE);box(s,190,102,97,62,"LSU",GOLD);box(s,335,96,86,42,"Adresse",CYAN);box(s,335,169,86,42,"Mémoire",PINK)
    s.trace([(145,140),(190,140)],BLUE,2);s.trace([(287,119),(313,119),(335,117)],GOLD,2)
    s.trace([(335,190),(313,190),(313,151),(287,151)],PINK,2)
    s.trace([(287,133),(300,133),(300,190),(335,190)],CYAN,1.3)
    for i in range(4):
        s.rect(91+i*12,208,9,18,"#0b2935",(CYAN,GOLD,PINK,GREEN)[i],1,1)
    txt(s,"requête · réponse",149,224,WHITE,10)
    s.cube(195,208,82,19,18,BLUE);txt(s,"load / store",236,196,WHITE,10)
    return s

def fetch():
    s=Scene();box(s,59,123,70,40,"PC",GOLD);box(s,167,101,92,61,"Interface\nfetch",CYAN);box(s,310,91,101,43,"Cache /\nmémoire",BLUE);box(s,310,165,101,43,"Instruction\n+ valid",GREEN)
    s.trace([(129,143),(167,143)],GOLD,2);s.trace([(259,120),(284,120),(310,112)],CYAN,2);s.trace([(310,185),(284,185),(284,145),(259,145)],GREEN,2)
    s.path([(363,134),(363,165)],GREEN,2);s.path([(310,186),(289,186),(289,219),(95,219),(95,163)],PINK,1.8)
    box(s,172,190,78,30,"Attente?",PINK);s.path([(213,162),(213,177),(211,190)],PINK,1.4,"3 4")
    s.circle(289,219,3,PINK,WHITE,.6);txt(s,"PC suivant / cible",188,239,GOLD,9)
    return s

def microcode():
    s=Scene();box(s,55,120,81,45,"Instruction",CYAN);box(s,164,108,85,56,"Décodeur",GOLD);box(s,296,83,110,45,"Séquence\nµops",PINK);box(s,296,161,110,45,"Microcode\noptionnel",BLUE)
    s.trace([(136,142),(164,142)],CYAN,2);s.trace([(249,125),(273,125),(296,105)],GOLD,2);s.trace([(249,147),(274,147),(296,183)],BLUE,1.8)
    for i in range(4):
        x=304+i*23;s.rect(x,213,17,14,"#0b2935",(PINK,CYAN,GOLD,GREEN)[i],1,2);txt(s,f"µ{i}",x+8.5,223,WHITE,8)
    s.path([(351,206),(351,213)],PINK,1.5);s.cube(167,207,82,20,18,BLUE);txt(s,"Datapath",208,195,WHITE,10)
    s.trace([(296,183),(278,183),(278,217),(249,217)],BLUE,1.4)
    return s

def format_r():
    s=Scene();x0=144;y=113; widths=[42,30,30,18,30,42];names=["funct7","rs2","rs1","funct3","rd","opcode"]
    colors=[PINK,CYAN,BLUE,GOLD,GREEN,CYAN]
    x=x0
    for w,n,c in zip(widths,names,colors,strict=True):
        s.rect(x,y,w,46,"#0b2935",c,1.2,2);txt(s,n,x+w/2,y+18,c,8);txt(s,"bits",x+w/2,y+34,WHITE,8);x+=w
    txt(s,"31        25 24       20 19       15 14     12 11       7 6       0",240,102,WHITE,9)
    s.path([(144,174),(336,174)],GOLD,1.2);txt(s,"Instruction R-type · 32 bits",240,194,GOLD,12)
    s.cube(153,219,177,17,16,BLUE);txt(s,"Exemple RV32I",241,207,WHITE,10)
    return s

def cycle():
    s=Scene();steps=[("Fetch",58,CYAN),("Decode",132,GOLD),("Execute",206,PINK),("Memory*",280,BLUE),("Writeback*",354,GREEN)]
    for name,x,col in steps:
        s.cube(x,162,56,40,15,col);txt(s,name,x+28,146,col,9)
    for i in range(4):
        x=114+i*74;s.trace([(x,143),(x+18,143)],(CYAN,GOLD,PINK,BLUE)[i],1.5)
    s.path([(382,183),(382,211),(86,211),(86,203)],WHITE,1.4,"4 4",.8)
    txt(s,"* selon l'instruction",239,228,WHITE,10)
    for i in range(3):
        s.rect(126+i*74,97,44,20,"#0b2935",(CYAN,GOLD,PINK)[i],1,3);txt(s,f"I{i+1}",148+i*74,111,(CYAN,GOLD,PINK)[i],9)
    s.path([(148,117),(148,130),(86,130),(86,144)],CYAN,1.3,"3 4",.8)
    s.path([(222,117),(222,132),(160,132),(160,144)],GOLD,1.3,"3 4",.8)
    s.path([(296,117),(296,137),(234,137),(234,144)],PINK,1.3,"3 4",.8)
    return s

BUILDERS=[control,registers,flags,pc,fpu,lsu,fetch,microcode,format_r,cycle]
CAPTIONS=["decoder → contrôle → actions","2 lectures · 1 écriture, exemple","résultat → flags → branche","PC suivant ou cible du saut","extension flottante optionnelle","requête ↔ réponse mémoire","attente ou redirection","instruction → séquence interne","7 · 5 · 5 · 3 · 5 · 7 bits","plusieurs instructions chevauchées"]
def main():
    manifest=json.loads(MANIFEST.read_text(encoding="utf-8")); entries=list(manifest["holograms"]); known={Path(x["metadata"]).stem for x in entries}
    for (ident,title,description,labels,triggers),build,caption in zip(SUBJECTS,BUILDERS,CAPTIONS,strict=True):
        (OUT/f"{ident}.svg").write_text(doc(title,description,labels,build(),caption),encoding="utf-8")
        meta={"id":ident,"title_fr":title,"domain_id":"processor","description_fr":description,"triggers":[triggers],"svg":f"holograms/{ident}.svg","research_report":RESEARCH}
        mp=OUT/f"{ident}.json";mp.write_text(json.dumps(meta,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
        if mp.stem not in known: entries.append({"metadata":f"holograms/{ident}.json","svg":f"holograms/{ident}.svg"});known.add(mp.stem)
    manifest["holograms"]=entries;manifest["version"]="0.5.0"
    batches=manifest.get("research_batches",[])
    if "../../docs/reports/DOMAIN-1-RESEARCH-BATCH-02.md" not in batches: batches.append("../../docs/reports/DOMAIN-1-RESEARCH-BATCH-02.md")
    manifest["research_batches"]=batches
    MANIFEST.write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print("Generated batch 02: 10 original isometric processor holograms")
if __name__=="__main__":main()
