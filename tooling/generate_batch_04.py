#!/usr/bin/env python3
"""Generate ten original, French-labelled processor holograms for batch 04."""
from __future__ import annotations
import json, sys
from pathlib import Path
from xml.sax.saxutils import escape
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"domains/001-processeur/holograms"
MANIFEST=ROOT/"domains/001-processeur/manifest.json"
REPORT="../../../docs/reports/DOMAIN-1-RESEARCH-BATCH-04.md"
sys.path.insert(0,str(ROOT/"tooling"))
from generate_pilot import BLUE,CYAN,DARK,GOLD,GREEN,INK,PINK,WHITE,Scene,defs

# IDs 040, 041, 043–050; CPU-042 is already present in the pilot.
DATA=[
("cpu-040-tlb-traduction-adresse","CPU-040 — TLB et traduction d'adresse","Le TLB peut fournir une traduction virtuelle-physique déjà mémorisée; sur un défaut, un parcours des tables de pages fournit une traduction, selon l'architecture.","TLB · adresse virtuelle · table de pages · cadre physique"),
("cpu-041-travail-parallele-coeurs","CPU-041 — Travail parallèle sur plusieurs cœurs","Une région de travail parallèle peut être répartie entre plusieurs threads et cœurs, puis rejoindre une étape de synchronisation.","Travail · threads · cœurs · synchronisation"),
("cpu-043-coeurs-performance-efficacite","CPU-043 — Cœurs de performance et d'efficacité","Sur une plateforme hétérogène, des cœurs de capacités différentes peuvent recevoir des tâches selon les besoins et les politiques de l'ordonnanceur.","Hétérogène · capacité · placement · exemple"),
("cpu-044-topologie-coeurs-clusters","CPU-044 — Topologie des cœurs et clusters","Les cœurs peuvent être organisés en groupes ou clusters; certaines implémentations partagent à l'intérieur du cluster des ressources comme un cache de dernier niveau.","Cœurs · clusters · interconnexion · partage"),
("cpu-045-ordonnanceur-migration-thread","CPU-045 — Ordonnanceur et migration d'un thread","L'ordonnanceur choisit un thread exécutable et peut le déplacer entre processeurs autorisés pour tenir compte de l'équilibrage et de la topologie.","File · choix · migration · CPU autorisé"),
("cpu-046-affinite-cpu-cpuset","CPU-046 — Affinité CPU et cpuset","L'affinité limite les processeurs admissibles d'un thread; les contraintes effectives dépendent aussi des processeurs disponibles et du cpuset.","Thread · masque permis · cpuset · placement"),
("cpu-047-changement-contexte","CPU-047 — Changement de contexte","Lors d'un changement de contexte, le système suspend un thread et restaure l'état nécessaire pour reprendre un autre thread.","Sauvegarder · choisir · restaurer · reprendre"),
("cpu-048-interruptions-exceptions-traps","CPU-048 — Interruptions, exceptions et traps","Une exception est liée à l'exécution; une interruption signale un événement asynchrone. Toutes deux peuvent transférer le contrôle vers un gestionnaire selon l'architecture.","Exécution · événement · gestionnaire · retour"),
("cpu-049-atomiques-barrieres-memoire","CPU-049 — Opérations atomiques et barrières mémoire","Une opération atomique évite un état intermédiaire observable pour sa mise à jour; les barrières ou ordres acquire-release contraignent l'ordre des accès mémoire.","Deux cœurs · RMW atomique · ordre mémoire"),
("cpu-050-numa-sockets-memoire","CPU-050 — NUMA et processeurs à plusieurs sockets","Dans une organisation NUMA, la proximité entre processeur et mémoire influe sur le trajet d'accès; les CPU peuvent généralement accéder à plusieurs nœuds mémoire.","Nœud local · lien distant · mémoire"),
]

def box(s,x,y,w,h,c=CYAN,fill="#0b2935",r=4): s.rect(x,y,w,h,fill,c,1.4,r,.98)
def cube(s,x,y,w,h,c=CYAN): s.cube(x,y,w,h,14,c)
def path(s,pts,c=CYAN,w=2,dash=None,arrow=False): s.path(pts,c,w,dash,.95,False,extra_class="" if not arrow else "")
def text(t,x,y,c=WHITE,size=16):
    return f'<text x="{x}" y="{y}" font-family="Arial, Helvetica, sans-serif" font-size="{size}" font-weight="700" text-anchor="middle" fill="{c}" stroke="{INK}" stroke-width="2" paint-order="stroke">{escape(t)}</text>'

def svg(ident,title,desc,s,labels,caption):
    annotations='\n'.join([text(title.split(" — ",1)[1],240,43),text(caption,240,74,GREEN,16),text(labels[0],145,267,BLUE,16),text(labels[1],335,267,GOLD,16)])
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 300" preserveAspectRatio="xMidYMid meet" data-safe-margin="8%"><title>{escape(title)}</title><desc>{escape(desc)}</desc>{defs()}<ellipse cx="240" cy="235" rx="145" ry="5" fill="#01080d" opacity=".34"/><g class="atlas-motion parallax" data-safe-bounds="42 32 396 234">{s.render()}</g>{annotations}</svg>'

def tlb():
    s=Scene(); box(s,55,125,86,48,GOLD); box(s,185,111,110,72,CYAN); box(s,343,125,84,48,BLUE)
    path(s,[(141,145),(185,145)],CYAN,2.3); path(s,[(295,145),(343,145)],GREEN,2.3)
    # Hit path above, miss path descends through a simplified page-table walk.
    box(s,190,204,100,30,PINK); box(s,344,204,82,30,BLUE)
    path(s,[(92,173),(92,219),(190,219)],PINK,1.8,"5 4"); path(s,[(290,219),(319,219),(344,219)],PINK,1.8)
    for i in range(3): box(s,203+i*27,129,20,15,(CYAN,GOLD,GREEN)[i],"#10313a",2)
    s.circle(159,144,4,GREEN,WHITE,.6); s.circle(319,145,4,PINK,WHITE,.6)
    return s,("Virtuelle","Physique"),"Hit ou parcours"

def parallel():
    s=Scene();box(s,63,119,72,43,GOLD);box(s,344,119,72,43,GREEN)
    for i,c in enumerate((CYAN,BLUE,PINK)):
        y=103+i*51;cube(s,181,y+30,54,27,c);path(s,[(135,140),(157,140),(157,y+43),(181,y+43)],c,1.8)
        path(s,[(235,y+43),(287,y+43),(287,140),(344,140)],c,1.8)
    for i in range(3): s.circle(167,107+i*51,2.7,GOLD,WHITE,.5)
    return s,("Découper","Synchroniser"),"Exemple de parallélisme"

def hetero():
    s=Scene();box(s,61,121,95,55,BLUE);box(s,324,121,95,55,GREEN)
    box(s,190,118,78,43,PINK);box(s,187,177,85,32,GOLD)
    path(s,[(156,149),(190,149)],BLUE,2);path(s,[(268,149),(324,149)],GREEN,2)
    path(s,[(229,161),(229,177)],GOLD,1.7,"4 4")
    for i in range(3): s.rect(80+i*22,135,14,24,"#102c38",(CYAN,GOLD,PINK)[i],1,2)
    for i in range(3): s.rect(343+i*20,137,12,22,"#102c38",(GREEN,CYAN,GOLD)[i],1,2)
    return s,("Capacité","Tâche"),"Placement selon politique"

def clusters():
    s=Scene()
    for k,x in enumerate((61,270)):
        c=(CYAN,GOLD)[k];box(s,x,99,143,128,c,"#0a2632",8)
        for i in range(2): cube(s,x+18+i*64,143,44,29,(c,PINK)[i])
        box(s,x+23,188,92,22,BLUE,"#102c38",3)
    path(s,[(204,153),(270,153)],GREEN,2.4,"7 4")
    for i in range(3): s.circle(228,143+i*13,2.4,GOLD,WHITE,.4)
    return s,("Cluster A","Cluster B"),"Organisation illustrative"

def scheduler():
    s=Scene();box(s,56,119,98,58,GOLD);box(s,342,119,82,58,CYAN)
    for i,c in enumerate((PINK,BLUE,GREEN)):
        box(s,70+i*25,135,18,25,c,"#0a2632",3)
    for i,c in enumerate((CYAN,GOLD,PINK)):
        cube(s,205+i*48,143,34,23,c)
    path(s,[(154,148),(184,148),(205,154)],GREEN,2.1)
    path(s,[(239,154),(253,154),(253,123),(342,123)],CYAN,1.6,"5 4")
    path(s,[(287,154),(315,154),(315,163),(342,163)],GOLD,2.2)
    s.circle(185,148,4,GREEN,WHITE,.6)
    return s,("File","CPU permis"),"Choix et migration possibles"

def affinity():
    s=Scene();box(s,64,111,83,48,GOLD);box(s,179,107,121,105,CYAN);box(s,339,111,79,48,BLUE)
    path(s,[(147,135),(179,135)],GOLD,2);path(s,[(300,135),(339,135)],GREEN,2)
    for r in range(2):
        for c in range(3):
            col=(GREEN if (r,c) in ((0,0),(1,2)) else "#183541")
            s.rect(194+c*31,126+r*37,23,24,col,(CYAN,GOLD,PINK)[c],1.1,3)
    box(s,183,223,112,19,PINK,"#102c38",3)
    path(s,[(239,212),(239,223)],PINK,1.6,"4 4")
    return s,("Masque","Choix CPU"),"Éligibilité ≠ réservation"

def context():
    s=Scene();box(s,58,114,110,83,CYAN);box(s,312,114,110,83,PINK)
    for i,c in enumerate((CYAN,GOLD,BLUE,GREEN)):
        s.rect(75,128+i*14,75,9,"#102c38",c,1,2)
        s.rect(330,128+i*14,75,9,"#102c38",(PINK,GOLD,BLUE,GREEN)[i],1,2)
    box(s,195,129,90,49,GOLD)
    path(s,[(168,153),(195,153)],CYAN,2.3);path(s,[(285,153),(312,153)],PINK,2.3)
    s.path([(177,176),(188,187),(199,176)],CYAN,2)
    s.path([(301,176),(290,187),(279,176)],PINK,2)
    return s,("Thread A","Thread B"),"État repris ensuite"

def traps():
    s=Scene();box(s,55,117,116,52,CYAN);box(s,55,183,116,52,GOLD);box(s,201,139,89,54,PINK);box(s,341,139,87,54,BLUE)
    path(s,[(171,143),(201,143)],CYAN,2);path(s,[(171,209),(185,209),(185,180),(201,180)],GOLD,2)
    path(s,[(290,166),(341,166)],GREEN,2.3)
    path(s,[(384,193),(384,220),(244,220),(244,193)],BLUE,1.6,"5 4")
    s.circle(185,143,4,CYAN,WHITE,.5);s.circle(185,209,4,GOLD,WHITE,.5)
    return s,("Synchrone","Asynchrone"),"Trap vers le gestionnaire"

def atomics():
    s=Scene();box(s,58,112,111,49,CYAN);box(s,58,186,111,49,PINK);box(s,191,139,99,56,GOLD);box(s,341,139,87,56,BLUE)
    path(s,[(169,137),(191,151)],CYAN,2);path(s,[(169,211),(181,211),(181,181),(191,181)],PINK,2)
    path(s,[(290,167),(341,167)],GREEN,2.3)
    # serialization rail around one read-modify-write target
    s.path([(212,127),(212,116),(268,116),(268,127)],GOLD,1.7)
    s.path([(212,207),(212,219),(268,219),(268,207)],GOLD,1.7)
    path(s,[(122,161),(122,175),(362,175),(362,195)],BLUE,1.3,"4 4")
    return s,("CPU A","CPU B"),"Atomique ≠ ordre global"

def numa():
    s=Scene();box(s,53,111,150,120,CYAN,"#0a2632",8);box(s,277,111,150,120,PINK,"#0a2632",8)
    for x,c in ((72,CYAN),(297,PINK)):
        cube(s,x,158,47,31,c);box(s,x+10,183,91,27,GOLD,"#102c38",3)
        for i in range(3): s.rect(x+15+i*27,190,18,12,"#0a2632",(CYAN,GOLD,BLUE)[i],1,2)
    path(s,[(119,143),(164,143),(164,196),(82,196)],GREEN,1.7,"5 4")
    path(s,[(344,143),(256,143),(256,196),(307,196)],PINK,2.2,"7 4")
    for i in range(3):s.circle(228,138+i*13,2.5,GOLD,WHITE,.4)
    return s,("Processeur","Mémoire"),"Local / distant, selon plateforme"

BUILDERS=[tlb,parallel,hetero,clusters,scheduler,affinity,context,traps,atomics,numa]
CAPTIONS=["Hit ou parcours","Répartir puis rejoindre","Placement selon politique","Organisation illustrative","Choix et migration possibles","Éligibilité ≠ réservation","État repris ensuite","Trap vers le gestionnaire","Atomique ≠ ordre global","Local / distant, selon plateforme"]

def main():
    manifest=json.loads(MANIFEST.read_text(encoding="utf-8")); entries=list(manifest["holograms"])
    known={Path(item["metadata"]).stem for item in entries}
    for (ident,title,description,triggers),builder in zip(DATA,BUILDERS,strict=True):
        labels=builder()
        (OUT/f"{ident}.svg").write_text(svg(ident,title,description,labels[0],labels[1],labels[2]),encoding="utf-8")
        metadata={"id":ident,"title_fr":title,"domain_id":"processor","description_fr":description,"triggers":[triggers],"svg":f"holograms/{ident}.svg","research_report":REPORT}
        (OUT/f"{ident}.json").write_text(json.dumps(metadata,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
        if ident not in known:
            entries.append({"metadata":f"holograms/{ident}.json","svg":f"holograms/{ident}.svg"})
            known.add(ident)
    manifest["holograms"]=entries; manifest["version"]="0.5.0"
    batches=manifest.get("research_batches",[])
    report_ref="../../docs/reports/DOMAIN-1-RESEARCH-BATCH-04.md"
    if report_ref not in batches: batches.append(report_ref)
    manifest["research_batches"]=batches
    MANIFEST.write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print("Generated batch 04: ten original processor holograms")
if __name__=="__main__": main()
