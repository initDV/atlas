#!/usr/bin/env python3
"""Generate researched CPU-051–060 as specific animated isometric processor scenes."""
from __future__ import annotations
import json, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"domains/001-processeur/holograms"
MANIFEST=ROOT/"domains/001-processeur/manifest.json"
sys.path.insert(0,str(ROOT/"tooling"))
from redraw_feedback_assets import board,chip,path,rect,dot,memory_bank,module

DATA=[
("cpu-051-isa-microarchitecture","CPU-051 — Jeu d'instructions et microarchitecture","L'ISA définit le contrat visible par le logiciel; chaque microarchitecture peut l'implémenter avec une organisation interne différente.","ISA · registres · décodage · unités d'exécution"),
("cpu-052-modes-x86","CPU-052 — Modes x86 32 bits et 64 bits","Les processeurs x86-64 peuvent exposer des modes legacy, compatibilité et 64 bits; les capacités effectives dépendent de l'implémentation.","x86 · legacy · compatibilité · 64 bits"),
("cpu-053-arm-aarch64","CPU-053 — ARM, AArch32 et AArch64","Arm décrit une famille d'architectures; AArch64 utilise A64, tandis qu'AArch32 peut utiliser A32 ou T32, selon le cœur.","Arm · AArch64 · A64 · AArch32 · A32 · T32"),
("cpu-054-riscv-base-extensions","CPU-054 — RISC-V : base et extensions","RISC-V combine une base entière comme RV32I ou RV64I avec des extensions optionnelles; l'ensemble varie selon le processeur.","RISC-V · base entière · M · A · F · D · V"),
("cpu-055-risc-cisc","CPU-055 — RISC et CISC sans raccourci","RISC et CISC décrivent des tendances d'ISA et d'encodage, pas une mesure de vitesse; des microarchitectures modernes partagent plusieurs techniques.","RISC · CISC · encodage · décodage · nuance"),
("cpu-056-extensions-vectorielles","CPU-056 — Extensions vectorielles AVX, NEON et SVE","AVX, NEON et SVE offrent des capacités SIMD différentes selon l'ISA et le processeur; leur largeur ne suffit pas à comparer leurs performances.","AVX · NEON · SVE · SIMD · voies"),
("cpu-057-intel-core-amd-ryzen","CPU-057 — Familles Intel Core et AMD Ryzen","Intel Core et AMD Ryzen regroupent des générations et modèles distincts; des processeurs x86 compatibles peuvent avoir des microarchitectures différentes.","Intel Core · AMD Ryzen · x86 · générations"),
("cpu-058-apple-silicon-soc","CPU-058 — Apple Silicon et SoC","Exemple Apple silicon : un SoC peut réunir des cœurs de performance et d'efficacité avec d'autres blocs; topologie et nombre varient selon la puce.","Apple silicon · SoC · performance · efficacité · mémoire"),
("cpu-059-snapdragon-soc-mobile","CPU-059 — Snapdragon et SoC mobile","Exemple de plateforme Snapdragon : CPU, GPU, DSP, imageur et connectivité sont intégrés autour d'un SoC; les blocs varient selon la génération.","Snapdragon · CPU · GPU · DSP · ISP · modem"),
("cpu-060-extensions-virtualisation","CPU-060 — Extensions de virtualisation","Intel VMX, AMD SVM et Arm EL2 fournissent des mécanismes distincts de gestion des invités et des transitions vers l'hyperviseur.","VMX · SVM · EL2 · invité · hyperviseur"),
]

def scene(ident,title,desc):
  b=board()
  if ident.startswith("cpu-051"):
    return b+chip(67,184,49,32,"gold",False)+chip(192,176,72,47,"cyan",False)+chip(337,180,49,32,"blue",False)+''.join(rect(340+i*14,127,10,21,c,"#102c38",2,1) for i,c in enumerate(("cyan","gold","pink")))+path([(116,153),(160,153),(192,147)],"gold",2,"7 4",True)+path([(264,147),(300,147),(337,153)],"cyan",2,"7 4",True)+path([(116,164),(151,164),(151,209),(224,209),(224,176)],"pink",1.8,"5 4",True)+path([(264,163),(306,163),(306,211),(362,211),(362,180)],"green",1.8,"5 4",True), ("Logiciel · ISA","Implémentation"),"Un contrat, plusieurs microarchitectures"
  if ident.startswith("cpu-052"):
    return b+chip(65,181,48,31,"gold",False)+''.join(rect(144+i*83,121,70,61,c,"#0a2632",5,1.2) for i,c in enumerate(("cyan","blue","pink")))+''.join(rect(151+i*83,129,56,13,c,"#102c38",2,.8)+''.join(rect(155+i*83+j*10,132,7,7,("gold","green","cyan","pink","blue")[ (i+j)%5 ],"#173b45",1,.55) for j in range(5)) for i,c in enumerate(("cyan","blue","pink")))+''.join(rect(151+i*83,147,56,13,c,"#102c38",2,.8)+''.join(rect(155+i*83+j*10,150,7,7,("blue","gold","pink","green","cyan")[(i+j)%5],"#173b45",1,.55) for j in range(5)) for i,c in enumerate(("cyan","blue","pink")))+''.join(chip(159+i*83,173,39,27,c,False) for i,c in enumerate(("cyan","blue","pink")))+path([(113,151),(131,151),(144,151)],"gold",2,"7 4",True)+path([(214,150),(309,150)],"green",1.8,"6 4",True)+dot(262,150,4,"gold"), ("Legacy · 32 bits","64 bits · compatibilité"),"Modes d'exécution distincts"
  if ident.startswith("cpu-053"):
    return b+chip(67,184,52,34,"gold",False)+chip(174,183,107,72,"cyan",False)+chip(344,137,48,30,"blue",False)+chip(344,203,48,30,"pink",False)+path([(119,155),(174,148)],"gold",2,"7 4",True)+path([(281,141),(311,141),(344,148)],"blue",2,"6 4",True)+path([(281,157),(311,157),(311,212),(344,212)],"pink",2,"6 4",True)+''.join(rect(190+i*22,128,16,13,c,"#102c38",2,1) for i,c in enumerate(("cyan","blue","green"))), ("Architecture Arm","A64 · A32 · T32"),"États et jeux selon le cœur"
  if ident.startswith("cpu-054"):
    return b+chip(65,184,53,35,"gold",False)+chip(184,177,77,48,"cyan",False)+''.join(chip(307+(i%3)*33,136+(i//3)*39,24,22,c,False) for i,c in enumerate(("blue","pink","green","gold","cyan")))+path([(118,155),(184,155)],"gold",2,"7 4",True)+''.join(path([(261,151),(285,151),(307+(i%3)*33,123+(i//3)*39)],c,1.6,"5 4",True) for i,c in enumerate(("blue","pink","green","gold","cyan")))+dot(285,151,4,"gold"), ("RV32I / RV64I","Extensions optionnelles"),"Base commune, options variables"
  if ident.startswith("cpu-055"):
    return b+rect(68,113,112,54,"cyan","#0a2632",5,1.2)+''.join(rect(80+i*19,125,14,28,"blue" if i%2 else "cyan","#102c38",2,1) for i in range(4))+rect(68,185,112,42,"pink","#0a2632",5,1.2)+''.join(rect(79+i*25,194,20,22,c,"#102c38",2,1) for i,c in enumerate(("gold","pink","blue","green")))+''.join(rect(83+i*19,130+r*8,7,4,"green" if (i+r)%2 else "gold","#173b45",1,.6) for i in range(4) for r in range(3))+''.join(rect(82+i*25,197+r*7,12,3,"cyan" if r==0 else "gold","#173b45",1,.6) for i in range(4) for r in range(2))+chip(221,176,67,44,"gold",False)+chip(351,183,48,31,"green",False)+path([(180,140),(204,140),(221,151)],"cyan",2,"7 4",True)+path([(180,205),(204,205),(221,170)],"pink",2,"6 4",True)+path([(288,154),(351,154)],"green",2,"7 4",True), ("Encodages variés","Backend moderne"),"Tendances, pas classement vitesse"
  if ident.startswith("cpu-056"):
    return b+rect(70,107,99,94,"blue","#0a2632",6,1.2)+rect(190,107,99,94,"gold","#0a2632",6,1.2)+rect(310,107,99,94,"pink","#0a2632",6,1.2)+''.join(rect(80+i*19,123,14,57,"cyan","#102c38",2,1) for i in range(4))+''.join(rect(200+i*19,123,14,57,"gold","#102c38",2,1) for i in range(4))+''.join(rect(320+i*16,123,12,57,c,"#102c38",2,1) for i,c in enumerate(("pink","pink","pink","pink","pink")))+''.join(rect(83+i*19,130+r*14,8,5,"blue" if r%2 else "gold","#173b45",1,.7) for i in range(4) for r in range(4))+''.join(rect(203+i*19,130+r*14,8,5,"pink" if r%2 else "green","#173b45",1,.7) for i in range(4) for r in range(4))+''.join(rect(322+i*16,130+r*14,7,5,"pink" if r%2 else "gold","#173b45",1,.7) for i in range(5) for r in range(4))+path([(119,207),(119,216),(360,216),(360,207)],"green",1.6,"5 4",True), ("AVX · NEON","SVE évolutif"),"SIMD, familles différentes"
  if ident.startswith("cpu-057"):
    return b+rect(72,112,139,79,"cyan","#0a2632",7,1.2)+rect(269,112,139,79,"pink","#0a2632",7,1.2)+chip(112,187,59,37,"cyan",False)+chip(309,187,59,37,"pink",False)+''.join(rect(88+i*27,127,20,20,c,"#102c38",3,1) for i,c in enumerate(("blue","gold","green")))+''.join(rect(286+i*27,127,20,20,c,"#102c38",3,1) for i,c in enumerate(("pink","gold","blue")))+''.join(rect(92+i*27,132,10,8,"cyan","#173b45",2,.7) for i in range(3))+''.join(rect(290+i*27,132,10,8,"gold","#173b45",2,.7) for i in range(3))+path([(171,155),(239,155),(309,155)],"gold",2,"7 4",True)+rect(183,205,112,20,"gold","#102c38",4,1), ("Intel Core","AMD Ryzen · x86"),"Familles, générations distinctes"
  if ident.startswith("cpu-058"):
    return b+rect(119,108,242,97,"cyan","#0a2632",9,1.4)+''.join(chip(142+i*50,174,36,28,"blue" if i<2 else "green",False) for i in range(4))+chip(305,146,36,27,"pink",False)+memory_bank(90,185,"gold")+memory_bank(379,185,"gold")+path([(117,155),(119,155)],"gold",1.5,"5 4",True)+path([(361,155),(378,155)],"gold",1.5,"5 4",True)+''.join(rect(155+i*35,119,25,13,c,"#102c38",2,1) for i,c in enumerate(("blue","blue","green","green","pink")))+''.join(rect(159+i*35,123,14,4,"cyan" if i<2 else "green","#173b45",1,.7) for i in range(5)), ("Cœurs P · E","GPU · mémoire"),"Exemple de SoC intégré"
  if ident.startswith("cpu-059"):
    return b+rect(163,107,154,111,"cyan","#0a2632",9,1.4)+chip(203,177,69,41,"cyan",False)+''.join(rect(75+(i%3)*116,118+(i//3)*48,73,31,c,"#102c38",5,1.1) for i,c in enumerate(("blue","pink","gold","green","blue")))+''.join(rect(83+(i%3)*116,125+(i//3)*48,13,17,c,"#173b45",2,1)+rect(102+(i%3)*116,125+(i//3)*48,37,5,"green","#173b45",2,.7)+rect(102+(i%3)*116,134+(i//3)*48,37,5,"gold","#173b45",2,.7) for i,c in enumerate(("blue","pink","gold","green","blue")))+path([(148,133),(163,133)],"blue",1.8,"5 4",True)+path([(317,133),(336,133)],"pink",1.8,"5 4",True)+path([(148,181),(163,181)],"gold",1.8,"5 4",True)+path([(317,181),(336,181)],"green",1.8,"5 4",True)+path([(148,229),(163,203)],"cyan",1.8,"5 4",True), ("CPU · GPU","DSP · ISP · modem"),"Blocs d'une plateforme mobile"
  if ident.startswith("cpu-060"):
    return b+chip(77,169,77,49,"blue",False)+chip(327,169,77,49,"pink",False)+chip(202,218,77,50,"gold",False)+''.join(rect(198+i*29,117,20,18,c,"#102c38",3,1) for i,c in enumerate(("cyan","blue","green")))+''.join(rect(202+i*29,121,11,8,"gold" if i==1 else "cyan","#173b45",2,.7) for i in range(3))+path([(116,169),(116,149),(198,149)],"blue",2,"7 4",True)+path([(366,169),(366,149),(285,149)],"pink",2,"7 4",True)+path([(238,135),(238,168)],"gold",2,"6 4",True)+''.join(rect(212+i*21,226,14,10,c,"#102c38",2,1) for i,c in enumerate(("cyan","gold","pink"))), ("Invité VM","VMX · SVM · EL2"),"Transitions contrôlées par l'hôte"
  raise ValueError(f"No scene for {ident}")

def main():
  manifest=json.loads(MANIFEST.read_text(encoding="utf-8")); entries=list(manifest["holograms"])
  known={Path(e["metadata"]).stem for e in entries}
  for ident,title,description,triggers in DATA:
    art,labels,caption=scene(ident,title,description)
    svg=module(title,description,art,labels,caption)
    (OUT/f"{ident}.svg").write_text(svg,encoding="utf-8")
    metadata={"id":ident,"title_fr":title,"domain_id":"processor","description_fr":description,"triggers":[triggers],"svg":f"holograms/{ident}.svg","research_report":"../../../docs/reports/DOMAIN-1-RESEARCH-BATCH-05.md"}
    meta_path=OUT/f"{ident}.json"
    meta_path.write_text(json.dumps(metadata,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    if ident not in known:
      entries.append({"metadata":f"holograms/{ident}.json","svg":f"holograms/{ident}.svg"})
      known.add(ident)
  manifest["holograms"]=entries; manifest["version"]="0.6.0"
  ref="../../docs/reports/DOMAIN-1-RESEARCH-BATCH-05.md"
  batches=manifest.setdefault("research_batches",[])
  if ref not in batches: batches.append(ref)
  MANIFEST.write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
  print("Generated batch 05: ten researched isometric processor holograms")
if __name__=="__main__":main()
