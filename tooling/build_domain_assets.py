#!/usr/bin/env python3
"""Validate and assemble Lectura-facing icons, catalogs, thumbnails, and pack-index fields."""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import shutil
import sys
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

from PIL import Image

from build_domain_catalogs import build_catalogs

ROOT = Path(__file__).resolve().parents[1]
STABLE_DOWNLOAD_BASE = "https://github.com/initDV/atlas/releases/latest/download"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def validate_icon(path: Path) -> None:
    if not path.is_file() or path.stat().st_size >= 2048:
        raise ValueError(f"icône absente ou trop volumineuse (<2 Ko requis) : {path}")
    root = ET.parse(path).getroot()
    if root.get("viewBox") != "0 0 24 24":
        raise ValueError(f"viewBox d’icône incorrect (attendu 0 0 24 24) : {path}")
    if root.get("fill") != "none" or root.get("stroke") != "#000000":
        raise ValueError(f"l’icône doit utiliser fill=none et stroke=#000000 : {path}")
    if any(element.tag.rsplit("}", 1)[-1].lower().startswith("animate") for element in root.iter()):
        raise ValueError(f"animation interdite dans l’icône : {path}")
    if any(element.tag.rsplit("}", 1)[-1].lower() == "style" or "style" in element.attrib for element in root.iter()):
        raise ValueError(f"style interdit dans l’icône : {path}")
    if any(name.rsplit("}", 1)[-1] in {"href", "src"} for element in root.iter() for name in element.attrib):
        raise ValueError(f"ressource externe interdite dans l’icône : {path}")
    stroke_colors = {element.get("stroke") for element in root.iter() if element.get("stroke")}
    fills = {element.get("fill") for element in root.iter() if element.get("fill")}
    if stroke_colors != {"#000000"} or fills != {"none"}:
        raise ValueError(f"l’icône doit rester monochrome, sans remplissage : {path}")


def validate_catalog(slug: str, catalog_path: Path, expected_bytes: bytes) -> dict:
    if not catalog_path.is_file() or catalog_path.read_bytes() != expected_bytes:
        raise ValueError(f"catalogue absent ou périmé : {catalog_path}")
    catalog = json.loads(catalog_path.read_text(encoding="utf-8"))
    if set(catalog) != {"schema_version", "domain_id", "holograms"} or catalog["schema_version"] != 1:
        raise ValueError(f"schéma de catalogue Lectura invalide : {catalog_path}")
    required = {"id", "title_fr", "thumb"}
    allowed = required | {"weight"}
    for item in catalog["holograms"]:
        if not isinstance(item, dict) or not required <= set(item) or not set(item) <= allowed:
            raise ValueError(f"champs de catalogue inattendus pour {slug}: {item}")
        if not item["id"] or not item["title_fr"] or item["thumb"] != f"{item['id']}.png":
            raise ValueError(f"entrée de catalogue invalide pour {slug}: {item}")
        if "weight" in item:
            weight = item["weight"]
            if isinstance(weight, bool) or not isinstance(weight, (int, float)) or not math.isfinite(weight) or weight <= 0:
                raise ValueError(f"weight doit être un nombre fini strictement positif pour {slug}: {item}")
    return catalog


def validate_png(path: Path) -> None:
    try:
        with Image.open(path) as image:
            image.load()
            if image.format != "PNG" or image.size != (240, 150) or image.mode not in {"RGBA", "P"}:
                raise ValueError(f"miniature invalide (PNG RGBA ou palette avec alpha, 240x150 requis) : {path}")
            if image.mode == "P" and "transparency" not in image.info:
                raise ValueError(f"miniature palette sans canal de transparence : {path}")
            alpha = image.convert("RGBA").getchannel("A")
            minimum, maximum = alpha.getextrema()
            if minimum != 0 or maximum == 0:
                raise ValueError(f"fond transparent ou dessin visible absent : {path}")
            if any(alpha.getpixel(point) != 0 for point in ((0, 0), (239, 0), (0, 149), (239, 149))):
                raise ValueError(f"les quatre coins de la miniature doivent être transparents : {path}")
    except OSError as exc:
        raise ValueError(f"PNG illisible : {path}: {exc}") from exc


def pack_thumbnails(png_dir: Path, output: Path, catalog: dict) -> None:
    expected_names = {item["thumb"] for item in catalog["holograms"]}
    actual_names = {path.name for path in png_dir.glob("*.png")}
    if actual_names != expected_names:
        raise ValueError(f"miniatures manquantes ou en trop pour {output.stem}: {expected_names ^ actual_names}")
    output.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(output, "w", compression=zipfile.ZIP_STORED) as archive:
        for name in sorted(expected_names):
            source = png_dir / name
            validate_png(source)
            info = zipfile.ZipInfo(name, date_time=(2020, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_STORED
            info.external_attr = 0o100644 << 16
            archive.writestr(info, source.read_bytes())
    if output.stat().st_size > 800 * 1024:
        raise ValueError(f"archive de miniatures au-dessus de la cible de 800 Ko : {output} ({output.stat().st_size} octets)")
    with zipfile.ZipFile(output) as archive:
        if archive.testzip() is not None or set(archive.namelist()) != expected_names:
            raise ValueError(f"ZIP de miniatures invalide : {output}")


def build_domain_assets(root: Path, output: Path, thumbnails_root: Path, sync_index: bool = False) -> dict:
    base_index_path = output / "packs-index.json"
    index = json.loads(base_index_path.read_text(encoding="utf-8"))
    catalog_domains = json.loads((root / "catalog" / "domains.json").read_text(encoding="utf-8"))
    generated_catalogs = build_catalogs(root)
    published = {domain["slug"]: domain for domain in catalog_domains["domains"]}
    if {pack["slug"] for pack in index["packs"]} != set(published):
        raise ValueError("l’index de packs ne couvre pas exactement tous les domaines publiés")

    for pack in index["packs"]:
        slug = pack["slug"]
        domain = published[slug]
        icon_source = root / "domains" / slug / "icon.svg"
        catalog_source = root / "catalog" / f"{slug}-catalog.json"
        catalog = validate_catalog(slug, catalog_source, generated_catalogs[f"{slug}-catalog.json"])
        if catalog["domain_id"] != domain["domain_id"] or len(catalog["holograms"]) != pack["hologram_count"]:
            raise ValueError(f"identifiants ou nombre d’hologrammes incohérents pour {slug}")
        validate_icon(icon_source)

        pack_archive = output / pack["file"]
        if not pack_archive.is_file() or pack_archive.stat().st_size != pack["size_bytes"] or sha256(pack_archive) != pack["sha256"]:
            raise ValueError(f"ZIP pack absent ou empreinte incorrecte : {pack_archive}")
        catalog_ids = {item["id"] for item in catalog["holograms"]}
        metadata_by_id = {}
        with zipfile.ZipFile(pack_archive) as archive:
            if archive.testzip() is not None:
                raise ValueError(f"ZIP pack corrompu : {pack_archive}")
            for name in archive.namelist():
                if name.endswith(".json") and name != "manifest.json":
                    metadata = json.loads(archive.read(name))
                    metadata_by_id[metadata["id"]] = metadata
        if set(metadata_by_id) != catalog_ids:
            raise ValueError(f"les identifiants du catalogue ne correspondent pas au pack : {slug}")
        icon_asset = output / f"icon-{slug}.svg"
        catalog_asset = output / f"{slug}-catalog.json"
        thumbnails_asset = output / f"miniatures-{slug}.zip"
        shutil.copyfile(icon_source, icon_asset)
        shutil.copyfile(catalog_source, catalog_asset)
        pack_thumbnails(thumbnails_root / slug, thumbnails_asset, catalog)

        pack["icon"] = {
            "url": f"{STABLE_DOWNLOAD_BASE}/icon-{slug}.svg",
            "size_bytes": icon_asset.stat().st_size,
            "sha256": sha256(icon_asset),
        }
        pack["catalog"] = {
            "url": f"{STABLE_DOWNLOAD_BASE}/{slug}-catalog.json",
            "size_bytes": catalog_asset.stat().st_size,
            "sha256": sha256(catalog_asset),
        }
        pack["miniatures"] = {
            "url": f"{STABLE_DOWNLOAD_BASE}/miniatures-{slug}.zip",
            "size_bytes": thumbnails_asset.stat().st_size,
            "sha256": sha256(thumbnails_asset),
        }
        pack["access"] = "free"
        pack["price_label"] = ""

    encoded = (json.dumps(index, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
    if sync_index:
        (root / "catalog" / "packs-index.json").write_bytes(encoded)
    elif (root / "catalog" / "packs-index.json").read_bytes() != encoded:
        raise ValueError("catalog/packs-index.json diffère de l’index complet généré")
    base_index_path.write_bytes(encoded)
    return index


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--output", type=Path, default=ROOT / "dist" / "packs")
    parser.add_argument("--thumbnails", type=Path, default=ROOT / "dist" / "thumbnails")
    parser.add_argument("--sync-index", action="store_true", help="mettre à jour catalog/packs-index.json")
    args = parser.parse_args()
    try:
        index = build_domain_assets(args.root, args.output, args.thumbnails, sync_index=args.sync_index)
    except (OSError, ValueError, KeyError, json.JSONDecodeError, zipfile.BadZipFile) as exc:
        print(f"ÉCHEC — assemblage des assets Lectura : {exc}", file=sys.stderr)
        return 1
    print(f"OK — index complet assemblé pour {len(index['packs'])} domaine(s); assets publiables prêts dans {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
