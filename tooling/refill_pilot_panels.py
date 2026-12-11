#!/usr/bin/env python3
"""Add meaningful payloads to sparse controller/cache/boost panels in the pilot."""
from __future__ import annotations
import json
from pathlib import Path
from generate_pilot import OUT, document, alu_scene, branch_scene, mesi_scene, smt_scene, boost_scene

ROOT=Path(__file__).resolve().parents[1]
ASSETS={
  "cpu-013-alu-addition": alu_scene,
  "cpu-029-branch-prediction": branch_scene,
  "cpu-039-mesi-coherence": mesi_scene,
  "cpu-042-smt-threads": smt_scene,
  "cpu-073-turbo-boost": boost_scene,
}

def main():
  for ident, build in ASSETS.items():
    meta_path=OUT/f"{ident}.json"
    metadata=json.loads(meta_path.read_text(encoding="utf-8"))
    source=document(ident,metadata["title_fr"],metadata["description_fr"],build())
    (OUT/f"{ident}.svg").write_text(source,encoding="utf-8")
  print(f"Filled remaining hollow panels in {len(ASSETS)} pilot holograms")

if __name__=="__main__":
  main()
