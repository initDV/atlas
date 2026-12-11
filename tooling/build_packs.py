#!/usr/bin/env python3
"""Build deterministic, offline ZIP packs and a SHA-256 index for Atlas domains."""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
import zipfile
from pathlib import Path

from validate_atlas import validate_tree


def _zip_entry(archive: zipfile.ZipFile, source: Path, arcname: str) -> None:
    info = zipfile.ZipInfo(arcname, date_time=(2020, 1, 1, 0, 0, 0))
    info.compress_type = zipfile.ZIP_DEFLATED
    info.external_attr = 0o100644 << 16
    archive.writestr(info, source.read_bytes(), compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)


def build_packs(domains_dir: Path, output_dir: Path) -> dict:
    errors, records = validate_tree(domains_dir)
    if errors:
        raise ValueError("\n".join(errors))
    output_dir.mkdir(parents=True, exist_ok=True)
    by_domain: dict[Path, list[dict]] = {}
    for item in records:
        by_domain.setdefault(item["domain_dir"], []).append(item)

    index = {"schema_version": 1, "packs": []}
    for domain_dir in sorted(by_domain):
        manifest_path = domain_dir / "manifest.json"
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        slug = domain_dir.name
        filename = f"{slug}-v{manifest['version']}.zip"
        target = output_dir / filename
        files: dict[str, Path] = {"manifest.json": manifest_path}
        for item in by_domain[domain_dir]:
            files[item["metadata_path"].relative_to(domain_dir).as_posix()] = item["metadata_path"]
            files[item["svg_path"].relative_to(domain_dir).as_posix()] = item["svg_path"]
        with zipfile.ZipFile(target, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
            for arcname, source in sorted(files.items()):
                _zip_entry(archive, source, arcname)
        digest = hashlib.sha256(target.read_bytes()).hexdigest()
        index["packs"].append({
            "domain_id": manifest["domain_id"],
            "slug": slug,
            "version": manifest["version"],
            "file": filename,
            "size_bytes": target.stat().st_size,
            "sha256": digest,
            "hologram_count": len(by_domain[domain_dir]),
        })
    index_path = output_dir / "packs-index.json"
    index_path.write_text(json.dumps(index, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return index


def main() -> int:
    repo_root = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--domains", type=Path, default=repo_root / "domains")
    parser.add_argument("--output", type=Path, default=repo_root / "dist" / "packs")
    args = parser.parse_args()
    try:
        index = build_packs(args.domains, args.output)
    except (OSError, ValueError) as exc:
        print(f"ÉCHEC — assemblage des packs : {exc}", file=sys.stderr)
        return 1
    print(f"OK — {len(index['packs'])} pack(s) créé(s) dans {args.output}; index: {args.output / 'packs-index.json'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
