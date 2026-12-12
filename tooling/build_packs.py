#!/usr/bin/env python3
"""Build deterministic ZIP packs and a complete stable-download index for published Atlas domains."""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
import zipfile
from pathlib import Path

from validate_atlas import validate_tree


RELEASES_LATEST_BASE = "https://github.com/initDV/atlas/releases/latest/download"


def _zip_entry(archive: zipfile.ZipFile, source: Path, arcname: str) -> None:
    info = zipfile.ZipInfo(arcname, date_time=(2020, 1, 1, 0, 0, 0))
    info.compress_type = zipfile.ZIP_DEFLATED
    info.external_attr = 0o100644 << 16
    archive.writestr(info, source.read_bytes(), compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)


def _published_domains(domains_dir: Path, catalog_path: Path, records_by_domain: dict[Path, list[dict]]) -> list[dict]:
    try:
        catalog = json.loads(catalog_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"catalogue des domaines illisible : {catalog_path}: {exc}") from exc
    if catalog.get("schema_version") != 1 or not isinstance(catalog.get("domains"), list):
        raise ValueError(f"schéma de catalogue invalide : {catalog_path}")

    published = catalog["domains"]
    if not published:
        raise ValueError("le catalogue ne publie aucun domaine")
    seen_slugs: set[str] = set()
    seen_ids: set[str] = set()
    checked: list[dict] = []
    for item in published:
        if not isinstance(item, dict):
            raise ValueError("entrée de domaine invalide dans catalog/domains.json")
        slug = item.get("slug")
        domain_id = item.get("domain_id")
        title_fr = item.get("title_fr")
        if not isinstance(slug, str) or not slug or slug in {".", ".."} or "/" in slug or "\\" in slug:
            raise ValueError(f"slug invalide dans catalog/domains.json : {slug!r}")
        if not isinstance(domain_id, str) or not domain_id:
            raise ValueError(f"domain_id invalide pour {slug}")
        if not isinstance(title_fr, str) or not title_fr.strip():
            raise ValueError(f"title_fr manquant pour le domaine {slug}")
        if slug in seen_slugs or domain_id in seen_ids:
            raise ValueError(f"slug ou domain_id dupliqué dans catalog/domains.json : {slug}")

        domain_dir = domains_dir / slug
        if domain_dir not in records_by_domain:
            raise ValueError(f"domaine publié absent ou invalide : {domain_dir}")
        manifest_path = domain_dir / "manifest.json"
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        declared_manifest = item.get("manifest")
        if not isinstance(declared_manifest, str) or not declared_manifest:
            raise ValueError(f"chemin manifest manquant pour le domaine {slug}")
        catalog_manifest = (catalog_path.parent / declared_manifest).resolve()
        if catalog_manifest != manifest_path.resolve():
            raise ValueError(f"chemin manifest incohérent pour {slug} : {declared_manifest}")
        if manifest.get("domain_id") != domain_id:
            raise ValueError(f"domain_id catalogue/manifeste incohérent pour {slug}")
        if item.get("version") != manifest.get("version"):
            raise ValueError(f"version catalogue/manifeste incohérente pour {slug}")
        hologram_count = len(records_by_domain[domain_dir])
        if item.get("hologram_count") != hologram_count:
            raise ValueError(f"hologram_count catalogue/manifeste incohérent pour {slug}: {item.get('hologram_count')} != {hologram_count}")

        seen_slugs.add(slug)
        seen_ids.add(domain_id)
        checked.append({
            "slug": slug,
            "domain_id": domain_id,
            "title_fr": title_fr.strip(),
            "version": manifest["version"],
            "hologram_count": hologram_count,
            "domain_dir": domain_dir,
            "manifest_path": manifest_path,
            "records": records_by_domain[domain_dir],
        })
    return sorted(checked, key=lambda item: item["slug"])


def build_packs(domains_dir: Path, output_dir: Path, catalog_path: Path | None = None) -> dict:
    errors, records = validate_tree(domains_dir)
    if errors:
        raise ValueError("\n".join(errors))
    output_dir.mkdir(parents=True, exist_ok=True)
    by_domain: dict[Path, list[dict]] = {}
    for item in records:
        by_domain.setdefault(item["domain_dir"], []).append(item)

    catalog_path = catalog_path or domains_dir.parent / "catalog" / "domains.json"
    published = _published_domains(domains_dir, catalog_path, by_domain)
    index = {"schema_version": 1, "packs": []}
    for domain in published:
        slug = domain["slug"]
        manifest = json.loads(domain["manifest_path"].read_text(encoding="utf-8"))
        filename = f"{slug}-v{manifest['version']}.zip"
        target = output_dir / filename
        files: dict[str, Path] = {"manifest.json": domain["manifest_path"]}
        for item in domain["records"]:
            files[item["metadata_path"].relative_to(domain["domain_dir"]).as_posix()] = item["metadata_path"]
            files[item["svg_path"].relative_to(domain["domain_dir"]).as_posix()] = item["svg_path"]
        with zipfile.ZipFile(target, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
            for arcname, source in sorted(files.items()):
                _zip_entry(archive, source, arcname)
        digest = hashlib.sha256(target.read_bytes()).hexdigest()
        index["packs"].append({
            "domain_id": domain["domain_id"],
            "slug": slug,
            "title_fr": domain["title_fr"],
            "version": manifest["version"],
            "file": filename,
            "url": f"{RELEASES_LATEST_BASE}/{slug}-latest.zip",
            "size_bytes": target.stat().st_size,
            "sha256": digest,
            "hologram_count": domain["hologram_count"],
        })
    index_path = output_dir / "packs-index.json"
    index_path.write_text(json.dumps(index, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return index


def main() -> int:
    repo_root = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--domains", type=Path, default=repo_root / "domains")
    parser.add_argument("--catalog", type=Path, default=repo_root / "catalog" / "domains.json")
    parser.add_argument("--output", type=Path, default=repo_root / "dist" / "packs")
    args = parser.parse_args()
    try:
        index = build_packs(args.domains, args.output, args.catalog)
    except (OSError, ValueError, KeyError) as exc:
        print(f"ÉCHEC — assemblage des packs : {exc}", file=sys.stderr)
        return 1
    print(f"OK — {len(index['packs'])} pack(s) créé(s) dans {args.output}; index: {args.output / 'packs-index.json'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
