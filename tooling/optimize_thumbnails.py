#!/usr/bin/env python3
"""Reduce thumbnail PNG size deterministically using an alpha-aware indexed palette."""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

from PIL import Image


PALETTE_COLORS = 256


def optimize_directory(directory: Path) -> tuple[int, int]:
    paths = sorted(directory.rglob("*.png"))
    if not paths:
        raise ValueError(f"aucun PNG à optimiser dans {directory}")
    before = 0
    after = 0
    for path in paths:
        before += path.stat().st_size
        temporary = path.with_suffix(".optimized.png")
        with Image.open(path) as source:
            source.load()
            if source.format != "PNG" or source.size != (240, 150):
                raise ValueError(f"miniature PNG 240x150 requise : {path}")
            rgba = source.convert("RGBA")
            alpha = rgba.getchannel("A")
            if alpha.getextrema()[0] != 0 or alpha.getextrema()[1] == 0:
                raise ValueError(f"la miniature doit conserver un fond transparent et un dessin visible : {path}")
            if source.mode == "P" and "transparency" in source.info:
                # Already indexed by this optimizer: recompress losslessly to remain idempotent.
                source.save(temporary, format="PNG", optimize=True, compress_level=9)
            else:
                indexed = rgba.quantize(
                    colors=PALETTE_COLORS,
                    method=Image.Quantize.FASTOCTREE,
                    dither=Image.Dither.FLOYDSTEINBERG,
                )
                indexed.save(temporary, format="PNG", optimize=True, compress_level=9)
        if temporary.stat().st_size >= path.stat().st_size:
            temporary.unlink()
            after += path.stat().st_size
            continue
        temporary.replace(path)
        with Image.open(path) as optimized:
            optimized.load()
            rgba = optimized.convert("RGBA")
            if optimized.size != (240, 150) or rgba.getchannel("A").getextrema()[0] != 0:
                raise ValueError(f"l’optimisation a modifié les dimensions ou la transparence : {path}")
        after += path.stat().st_size
    print(f"Optimisé {len(paths)} PNG : {before:,} → {after:,} octets ({PALETTE_COLORS} couleurs max, alpha préservé)")
    return before, after


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, nargs="?", default=Path("dist/thumbnails/001-processeur"))
    args = parser.parse_args()
    try:
        optimize_directory(args.directory)
    except (OSError, ValueError) as exc:
        print(f"ÉCHEC — optimisation des miniatures : {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
