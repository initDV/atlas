#!/usr/bin/env python3
"""Verify the public latest Release assets against main's Lectura index."""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
import time
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
import zipfile
from io import BytesIO
from pathlib import Path

from PIL import Image

REPOSITORY = "initDV/atlas"
LATEST_BASE = f"https://github.com/{REPOSITORY}/releases/latest/download"
MAIN_INDEX_URL = f"https://raw.githubusercontent.com/{REPOSITORY}/main/catalog/packs-index.json"
USER_AGENT = "Atlas-Lectura-Release-Check/1.0"


def fetch(url: str) -> bytes:
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": "application/octet-stream", "Cache-Control": "no-cache"})
    last_error: Exception | None = None
    for attempt in range(5):
        try:
            with urllib.request.urlopen(request, timeout=60) as response:
                if response.status != 200:
                    raise ValueError(f"HTTP {response.status}: {url}")
                return response.read()
        except (urllib.error.URLError, TimeoutError, ValueError) as exc:
            last_error = exc
            if attempt < 4:
                time.sleep(2 + attempt * 2)
    raise ValueError(f"impossible de télécharger {url}: {last_error}")


def check_bytes(name: str, data: bytes, size: int, digest: str) -> None:
    actual_hash = hashlib.sha256(data).hexdigest()
    if len(data) != size or actual_hash != digest:
        raise ValueError(f"{name}: taille/hash incorrects ({len(data)} octets, {actual_hash})")
    print(f"OK {name}: {len(data):,} octets · SHA-256 {actual_hash}")


def check_icon(data: bytes, slug: str) -> None:
    root = ET.fromstring(data)
    if root.get("viewBox") != "0 0 24 24" or root.get("fill") != "none" or root.get("stroke") != "#000000":
        raise ValueError(f"icon-{slug}.svg: viewBox/couleur/fill non conformes")
    if len(data) >= 2048:
        raise ValueError(f"icon-{slug}.svg: doit faire moins de 2 Ko")
    strokes = {element.get("stroke") for element in root.iter() if element.get("stroke")}
    fills = {element.get("fill") for element in root.iter() if element.get("fill")}
    if strokes != {"#000000"} or fills != {"none"}:
        raise ValueError(f"icon-{slug}.svg: l’icône doit rester monochrome sans remplissage")
    for element in root.iter():
        tag = element.tag.rsplit("}", 1)[-1].lower()
        if tag == "style" or tag.startswith("animate") or "style" in element.attrib:
            raise ValueError(f"icon-{slug}.svg: style ou animation interdit")
        if any(name.rsplit("}", 1)[-1] in {"href", "src"} for name in element.attrib):
            raise ValueError(f"icon-{slug}.svg: ressource externe interdite")


def check_pack(data: bytes, catalog: dict, slug: str) -> None:
    with zipfile.ZipFile(BytesIO(data)) as archive:
        if archive.testzip() is not None:
            raise ValueError(f"{slug}: pack ZIP corrompu")
        ids = set()
        for member in archive.namelist():
            if member.endswith(".json") and member != "manifest.json":
                ids.add(json.loads(archive.read(member))["id"])
        expected = {item["id"] for item in catalog["holograms"]}
        if ids != expected:
            raise ValueError(f"{slug}: IDs du catalogue différents du pack")


def check_thumbnails(data: bytes, catalog: dict, slug: str) -> None:
    expected = {item["thumb"] for item in catalog["holograms"]}
    with zipfile.ZipFile(BytesIO(data)) as archive:
        if archive.testzip() is not None or set(archive.namelist()) != expected:
            raise ValueError(f"miniatures-{slug}.zip: fichiers absents/en trop ou ZIP corrompu")
        if len(data) > 800 * 1024:
            raise ValueError(f"miniatures-{slug}.zip: dépasse la cible de 800 Ko")
        for name in sorted(expected):
            with Image.open(BytesIO(archive.read(name))) as image:
                image.load()
                rgba = image.convert("RGBA")
                alpha = rgba.getchannel("A")
                if image.format != "PNG" or image.size != (240, 150) or alpha.getextrema()[0] != 0 or alpha.getextrema()[1] == 0:
                    raise ValueError(f"{name}: PNG transparent non vide de 240x150 requis")
                if any(alpha.getpixel(point) != 0 for point in ((0, 0), (239, 0), (0, 149), (239, 149))):
                    raise ValueError(f"{name}: les coins du PNG doivent rester transparents")


def verify(local_index_path: Path) -> None:
    local_bytes = local_index_path.read_bytes()
    latest_bytes = fetch(f"{LATEST_BASE}/packs-index.json")
    main_bytes = fetch(f"{MAIN_INDEX_URL}?cacheBust={time.time_ns()}")
    if latest_bytes != local_bytes:
        raise ValueError("l’index de la Release latest diffère de l’index du checkout main")
    if main_bytes != latest_bytes:
        raise ValueError("catalog/packs-index.json sur main diffère de packs-index.json dans latest")
    index = json.loads(latest_bytes)
    if index.get("schema_version") != 1:
        raise ValueError("schema_version de l’index public inattendue")
    index_digest = hashlib.sha256(latest_bytes).hexdigest()
    print(f"OK packs-index.json Release latest == main · {len(latest_bytes):,} octets · SHA-256 {index_digest}")

    for pack in index["packs"]:
        slug = pack["slug"]
        if pack["access"] != "free" or pack["price_label"] != "":
            raise ValueError(f"{slug}: accès/prix non conformes")
        catalog_name = f"{slug}-catalog.json"
        icon_name = f"icon-{slug}.svg"
        miniatures_name = f"miniatures-{slug}.zip"
        expected_urls = {
            "pack": f"{LATEST_BASE}/{slug}-latest.zip",
            "icon": f"{LATEST_BASE}/{icon_name}",
            "catalog": f"{LATEST_BASE}/{catalog_name}",
            "miniatures": f"{LATEST_BASE}/{miniatures_name}",
        }
        resources = {
            "pack": (pack["url"], pack["size_bytes"], pack["sha256"]),
            "icon": (pack["icon"]["url"], pack["icon"]["size_bytes"], pack["icon"]["sha256"]),
            "catalog": (pack["catalog"]["url"], pack["catalog"]["size_bytes"], pack["catalog"]["sha256"]),
            "miniatures": (pack["miniatures"]["url"], pack["miniatures"]["size_bytes"], pack["miniatures"]["sha256"]),
        }
        downloaded = {}
        for kind, (url, size, digest) in resources.items():
            if url != expected_urls[kind]:
                raise ValueError(f"{slug}: URL {kind} différente de l’URL latest stable attendue")
            data = fetch(url)
            check_bytes(f"{slug} {kind}", data, size, digest)
            downloaded[kind] = data

        catalog = json.loads(downloaded["catalog"])
        if catalog.get("schema_version") != 1 or catalog.get("domain_id") != pack["domain_id"]:
            raise ValueError(f"{slug}: schéma ou domain_id de catalogue incorrect")
        if len(catalog["holograms"]) != pack["hologram_count"]:
            raise ValueError(f"{slug}: nombre d’entrées du catalogue incorrect")
        check_icon(downloaded["icon"], slug)
        check_pack(downloaded["pack"], catalog, slug)
        check_thumbnails(downloaded["miniatures"], catalog, slug)
        print(f"OK {slug}: liens latest accessibles, IDs et 240x150 transparents vérifiés")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--local-index", type=Path, default=Path("catalog/packs-index.json"))
    args = parser.parse_args()
    try:
        verify(args.local_index)
    except (OSError, ValueError, KeyError, json.JSONDecodeError, zipfile.BadZipFile) as exc:
        print(f"ÉCHEC — vérification publique Lectura : {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
