#!/usr/bin/env python3
"""Strict mobile contrast, label-size, volume-tone and scene-occupancy audit."""
from __future__ import annotations

import argparse
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

from boost_visual_depth import BG, contrast_ratio, color_rgb, local_name

MIN_STROKE_CONTRAST = 3.2
MIN_LABEL_CONTRAST = 4.5
MIN_LABEL_PX_AT_390 = 13.7
MIN_SCENE_WIDTH_PX = 230.0
MIN_SCENE_HEIGHT_PX = 125.0


def audit_svg(path: Path) -> tuple[list[str], dict[str, float | int]]:
    root = ET.parse(path).getroot()
    errors: list[str] = []
    if root.get("data-depth-pass") != "1":
        errors.append(f"{path}: dessin absent de la passe de relief")
    if not any(local_name(node.tag) == "ellipse" and "depth-ground-shadow" in node.get("class", "").split() for node in root.iter()):
        errors.append(f"{path}: ombre portée de sol absente")
    gradients = [node for node in root.iter() if local_name(node.tag) == "linearGradient" and node.get("data-volume-tone-count") == "3"]
    if not gradients:
        errors.append(f"{path}: aucune face volumique à trois tons")
    for gradient in gradients:
        stops = [child for child in gradient if local_name(child.tag) == "stop"]
        if len(stops) != 3:
            errors.append(f"{path}: dégradé {gradient.get('id')} sans exactement trois tons")
            continue
        top = color_rgb(stops[0].get("stop-color", ""))
        if top is None or contrast_ratio(top, BG) < 3.0:
            errors.append(f"{path}: reflet de face sous 3:1 sur le fond sombre")
    labels: list[float] = []
    for element in root.iter():
        name = local_name(element.tag)
        if name == "text":
            try:
                size = float(element.get("font-size", "0"))
            except ValueError:
                size = 0
            rendered = size * 390 / 480
            labels.append(rendered)
            fill = color_rgb(element.get("fill", ""))
            if rendered < MIN_LABEL_PX_AT_390:
                errors.append(f"{path}: étiquette trop petite à 390 px ({rendered:.1f}px)")
            if fill and contrast_ratio(fill, BG) < MIN_LABEL_CONTRAST:
                errors.append(f"{path}: contraste texte/fond inférieur à 4.5:1")
        elif name in {"polygon", "rect", "path", "line", "polyline", "circle", "ellipse"}:
            stroke = color_rgb(element.get("stroke", ""))
            if stroke and contrast_ratio(stroke, BG) < MIN_STROKE_CONTRAST:
                errors.append(f"{path}: trait graphique inférieur à 3.2:1 ({element.get('stroke')})")
    scene = next((node for node in root.iter() if local_name(node.tag) == "g" and node.get("class", "").split() and "depth-scene" in node.get("class", "").split()), None)
    scene_width_px = scene_height_px = 0.0
    if scene is None:
        errors.append(f"{path}: groupe de scène mis à l’échelle absent")
    else:
        try:
            x, y, width, height = map(float, scene.get("data-safe-bounds", "").replace(",", " ").split())
            if x < 38.4 or y < 24 or x+width > 441.6 or y+height > 276:
                errors.append(f"{path}: scène transformée hors marge sûre")
            scene_width_px = width * 390 / 480
            scene_height_px = height * 390 / 480
            if scene_width_px < MIN_SCENE_WIDTH_PX and scene_height_px < MIN_SCENE_HEIGHT_PX:
                errors.append(f"{path}: scène trop petite à 390 px ({scene_width_px:.1f}×{scene_height_px:.1f}px)")
        except (ValueError, TypeError):
            errors.append(f"{path}: limites de scène illisibles")
    stats = {
        "three_tone_faces": len(gradients),
        "labels": len(labels),
        "minimum_label_px": round(min(labels), 2) if labels else 0,
        "scene_width_px": round(scene_width_px, 1),
        "scene_height_px": round(scene_height_px, 1),
    }
    return errors, stats


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paths", nargs="+", type=Path)
    args = parser.parse_args()
    failed = False
    for path in args.paths:
        errors, stats = audit_svg(path)
        print(f"{path}: {stats}")
        for error in errors:
            failed = True
            print(f"- {error}", file=sys.stderr)
    if not failed:
        print(f"OK — contrôle de contraste 390 px et relief passé pour {len(args.paths)} SVG.")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
