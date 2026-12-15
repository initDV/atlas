#!/usr/bin/env python3
"""Generate or verify the Lectura-facing, SVG-free catalogue for each published domain."""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path


def _title_without_id_prefix(identifier: str, title: str) -> str:
    match = re.match(r"^([A-Za-z]+-\d+)\s*[—–-]\s*(.+)$", title.strip())
    expected_prefix = "-".join(identifier.split("-")[:2])
    if match and match.group(1).casefold() == expected_prefix.casefold():
        return match.group(2).strip()
    return title.strip()


def build_catalogs(root: Path) -> dict[str, bytes]:
    domains_catalog_path = root / "catalog" / "domains.json"
    domains_catalog = json.loads(domains_catalog_path.read_text(encoding="utf-8"))
    catalogs: dict[str, bytes] = {}
    for domain in domains_catalog.get("domains", []):
        slug = domain["slug"]
        domain_dir = root / "domains" / slug
        manifest_path = domain_dir / "manifest.json"
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        if manifest["domain_id"] != domain["domain_id"]:
            raise ValueError(f"domain_id catalogue/manifeste incohérent : {slug}")
        if manifest["version"] != domain["version"]:
            raise ValueError(f"version catalogue/manifeste incohérente : {slug}")

        holograms = []
        seen_ids: set[str] = set()
        for record in manifest["holograms"]:
            metadata_path = domain_dir / record["metadata"]
            metadata = json.loads(metadata_path.read_text(encoding="utf-8"))
            identifier = metadata["id"]
            title_fr = _title_without_id_prefix(identifier, metadata["title_fr"])
            if identifier in seen_ids:
                raise ValueError(f"identifiant d’hologramme dupliqué : {identifier}")
            if not title_fr:
                raise ValueError(f"titre français vide pour {identifier}")
            seen_ids.add(identifier)
            holograms.append({
                "id": identifier,
                "title_fr": title_fr,
                "thumb": f"{identifier}.png",
                # Absolute scheduler weight: never derive this from installed-pack count.
                "weight": 1,
            })

        if len(holograms) != domain["hologram_count"]:
            raise ValueError(f"hologram_count catalogue/manifeste incohérent : {slug}")
        holograms.sort(key=lambda item: item["id"])
        payload = {
            "schema_version": 1,
            "domain_id": domain["domain_id"],
            "holograms": holograms,
        }
        catalogs[f"{slug}-catalog.json"] = (json.dumps(payload, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
    return catalogs


def sync_catalogs(root: Path, write: bool) -> list[str]:
    catalog_dir = root / "catalog"
    generated = build_catalogs(root)
    expected_names = set(generated)
    actual_names = {path.name for path in catalog_dir.glob("*-catalog.json")}
    errors: list[str] = []
    for name in sorted(expected_names):
        target = catalog_dir / name
        content = generated[name]
        if write:
            target.write_bytes(content)
        elif not target.is_file() or target.read_bytes() != content:
            errors.append(f"catalogue absent ou périmé : {target}")
    for extra in sorted(actual_names - expected_names):
        errors.append(f"catalogue sans domaine publié : {catalog_dir / extra}")
    return errors


def main() -> int:
    root = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--write", action="store_true", help="générer les fichiers catalog/<slug>-catalog.json")
    mode.add_argument("--check", action="store_true", help="vérifier les catalogues sans les modifier")
    args = parser.parse_args()
    try:
        errors = sync_catalogs(root, write=args.write)
    except (OSError, ValueError, KeyError, json.JSONDecodeError) as exc:
        print(f"ÉCHEC — génération des catalogues de domaine : {exc}", file=sys.stderr)
        return 1
    if errors:
        print("ÉCHEC — catalogues Lectura :", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1
    action = "générés" if args.write else "vérifiés"
    print(f"OK — {len(build_catalogs(root))} catalogue(s) {action}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
