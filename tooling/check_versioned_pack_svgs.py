#!/usr/bin/env python3
"""Reject a pack version bump when the pack's SVG artwork is byte-for-byte unchanged."""
from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
from pathlib import Path
from typing import Callable

ROOT = Path(__file__).resolve().parents[1]


def svg_fingerprints(manifest: dict, read_svg: Callable[[str], bytes]) -> tuple[str, ...]:
    paths = [item["svg"] for item in manifest["holograms"]]
    return tuple(sorted(hashlib.sha256(read_svg(path)).hexdigest() for path in paths))


def metadata_fingerprints(manifest: dict, read_metadata: Callable[[str], bytes]) -> tuple[str, ...]:
    paths = [item["metadata"] for item in manifest["holograms"]]
    return tuple(sorted(hashlib.sha256(read_metadata(path)).hexdigest() for path in paths))


def assert_version_bump_changes_svgs(
    slug: str,
    base_manifest: dict,
    head_manifest: dict,
    read_base_svg: Callable[[str], bytes],
    read_head_svg: Callable[[str], bytes],
    read_base_metadata: Callable[[str], bytes] | None = None,
    read_head_metadata: Callable[[str], bytes] | None = None,
) -> bool:
    """A version bump must change artwork or published metadata in the pack."""
    if base_manifest["version"] == head_manifest["version"]:
        return False
    old_hashes = svg_fingerprints(base_manifest, read_base_svg)
    new_hashes = svg_fingerprints(head_manifest, read_head_svg)
    artwork_changed = old_hashes != new_hashes
    metadata_changed = False
    if read_base_metadata is not None and read_head_metadata is not None:
        metadata_changed = metadata_fingerprints(base_manifest, read_base_metadata) != metadata_fingerprints(
            head_manifest, read_head_metadata
        )
    if not artwork_changed and not metadata_changed:
        raise ValueError(
            f"{slug}: version {base_manifest['version']} → {head_manifest['version']} changed, "
            "but neither the complete multiset of SVG nor metadata SHA-256 hashes changed"
        )
    return True


def git_file(ref: str, path: str) -> bytes:
    return subprocess.check_output(["git", "show", f"{ref}:{path}"], cwd=ROOT, stderr=subprocess.DEVNULL)


def check_repository(base_ref: str, head_ref: str) -> int:
    tree_paths = subprocess.check_output(
        ["git", "ls-tree", "-r", "--name-only", head_ref, "domains"],
        cwd=ROOT,
        text=True,
    ).splitlines()
    manifests = sorted(path for path in tree_paths if path.endswith("/manifest.json"))
    changed_versions = 0
    for relative in manifests:
        slug = Path(relative).parent.name
        try:
            base_bytes = git_file(base_ref, relative)
        except subprocess.CalledProcessError:
            # A newly introduced domain has no previous published version to compare.
            continue
        base_manifest = json.loads(base_bytes)
        head_manifest = json.loads(git_file(head_ref, relative))
        if base_manifest.get("version") == head_manifest.get("version"):
            continue
        try:
            changed = assert_version_bump_changes_svgs(
                slug,
                base_manifest,
                head_manifest,
                lambda svg: git_file(base_ref, f"domains/{slug}/{svg}"),
                lambda svg: git_file(head_ref, f"domains/{slug}/{svg}"),
                lambda metadata: git_file(base_ref, f"domains/{slug}/{metadata}"),
                lambda metadata: git_file(head_ref, f"domains/{slug}/{metadata}"),
            )
        except (KeyError, OSError, subprocess.CalledProcessError, ValueError) as exc:
            print(f"ÉCHEC — contrôle version/SVG : {exc}", file=sys.stderr)
            return 1
        if changed:
            changed_versions += 1
            print(f"OK {slug}: version {base_manifest['version']} → {head_manifest['version']} avec contenu du pack modifié")
    print(f"OK — {changed_versions} bump(s) de version contrôlé(s)")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base-ref", required=True, help="commit de base, par exemple le SHA de main")
    parser.add_argument("--head-ref", required=True, help="commit courant de la PR")
    args = parser.parse_args()
    return check_repository(args.base_ref, args.head_ref)


if __name__ == "__main__":
    raise SystemExit(main())
