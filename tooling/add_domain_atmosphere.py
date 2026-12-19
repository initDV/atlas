#!/usr/bin/env python3
"""Add a subtle, discipline-specific ambient halo behind Atlas holograms.

The pass preserves each illustration's geometry, labels, transparency, and existing
three-tone depth treatment. It is deliberately idempotent so future asset rebuilds
can safely opt into it again.
"""
from __future__ import annotations

import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOMAINS = {
    "001-processeur": ("#55dce8", "#178da8"),
    "002-electronique": ("#53d8c4", "#168d78"),
    "003-informatique": ("#73aaff", "#3868bd"),
    "004-reseaux": ("#64e2c0", "#278c81"),
    "005-cybersecurite": ("#70b7ff", "#b99045"),
    "006-sante": ("#ffad98", "#48b9c7"),
    "007-histoire": ("#e9bd78", "#a66c40"),
    "008-geographie": ("#add685", "#6c9f67"),
    "009-mathematiques-statistiques": ("#9dd9d3", "#b39aff"),
    "010-plantes": ("#a9d785", "#5d9e67"),
}

GRADIENT_TEMPLATE = '''<radialGradient id="atlas-domain-aura" cx="50%" cy="48%" r="72%">
  <stop offset="0%" stop-color="{inner}" stop-opacity=".025" />
  <stop offset="32%" stop-color="{inner}" stop-opacity=".018" />
  <stop offset="62%" stop-color="{outer}" stop-opacity=".008" />
  <stop offset="86%" stop-color="{outer}" stop-opacity=".002" />
  <stop offset="100%" stop-color="{outer}" stop-opacity="0" />
</radialGradient>'''
AURA = '<ellipse class="atlas-domain-aura" cx="240" cy="151" rx="176" ry="100" fill="url(#atlas-domain-aura)" pointer-events="none" />\n'


def update_svg(path: Path, inner: str, outer: str, dry_run: bool = False) -> bool:
    source = path.read_text(encoding="utf-8")
    gradient = GRADIENT_TEMPLATE.format(inner=inner, outer=outer)
    if 'data-domain-atmosphere="1"' in source:
        updated, gradient_count = re.subn(
            r'\s*<radialGradient id="atlas-domain-aura".*?</radialGradient>', "\n" + gradient, source, count=1, flags=re.DOTALL
        )
        if gradient_count != 1:
            raise ValueError(f"{path}: dégradé atmosphérique introuvable")
        updated, aura_count = re.subn(
            r'<ellipse class="atlas-domain-aura"[^>]*/>', AURA.rstrip(), updated, count=1
        )
        if aura_count != 1:
            raise ValueError(f"{path}: ellipse atmosphérique introuvable")
        if updated != source and not dry_run:
            path.write_text(updated, encoding="utf-8")
        return updated != source
    if "atlas-domain-aura" in source:
        raise ValueError(f"{path}: identifiant atlas-domain-aura déjà utilisé")
    root, root_count = re.subn(r"<svg\b", '<svg data-domain-atmosphere="1"', source, count=1)
    if root_count != 1:
        raise ValueError(f"{path}: racine SVG introuvable")
    updated, defs_count = re.subn(r"</defs\s*>", lambda match: "\n" + gradient + "\n" + match.group(0) + "\n" + AURA, root, count=1)
    if defs_count != 1:
        raise ValueError(f"{path}: bloc defs absent ou mal formé")
    if not dry_run:
        path.write_text(updated, encoding="utf-8")
    return True


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT / "domains")
    parser.add_argument("--check", action="store_true", help="fail if any SVG has not received the pass")
    args = parser.parse_args()
    changed = 0
    missing: list[Path] = []
    for domain, (inner, outer) in DOMAINS.items():
        folder = args.root / domain / "holograms"
        if not folder.is_dir():
            raise SystemExit(f"Dossier domaine introuvable : {folder}")
        files = sorted(folder.glob("*.svg"))
        if not files:
            raise SystemExit(f"Aucun SVG : {folder}")
        for path in files:
            is_new = update_svg(path, inner, outer, dry_run=args.check)
            if is_new:
                missing.append(path)
                changed += 1
    if args.check:
        if missing:
            for path in missing[:20]:
                print(f"À traiter : {path.relative_to(args.root)}")
            print(f"Échec : {len(missing)} SVG n’ont pas le halo disciplinaire.")
            return 1
        total = sum(len(list((args.root / domain / "holograms").glob("*.svg"))) for domain in DOMAINS)
        print(f"OK — passe atmosphérique présente sur {total} SVG dans {len(DOMAINS)} domaines.")
        return 0
    print(f"Passe atmosphérique appliquée à {changed} SVG dans {len(DOMAINS)} domaines.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
