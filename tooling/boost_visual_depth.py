#!/usr/bin/env python3
"""Strengthen volume, edge contrast, shadows and mobile scale in selected Atlas SVGs."""
from __future__ import annotations

import argparse
import colorsys
import math
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

from validate_atlas import SVG_NS, _label_bounds, _overlap, _shape_bounds

ET.register_namespace("", SVG_NS)
NS = f"{{{SVG_NS}}}"
BG = (7, 19, 28)
SAFE = (46.0, 30.0, 434.0, 270.0)  # reserve room for strokes and the soft ground shadow
VIEW = (480.0, 300.0)
SHAPES = {"rect", "circle", "ellipse", "line", "polyline", "polygon", "path"}


def local_name(tag: str) -> str:
    return tag.rsplit("}", 1)[-1]


def color_rgb(value: str) -> tuple[int, int, int] | None:
    value = value.strip().lower()
    if re.fullmatch(r"#[0-9a-f]{3}", value):
        return tuple(int(ch * 2, 16) for ch in value[1:])
    if re.fullmatch(r"#[0-9a-f]{6}", value):
        return tuple(int(value[i:i+2], 16) for i in (1, 3, 5))
    return None


def luminance(rgb: tuple[int, int, int]) -> float:
    channels = []
    for byte in rgb:
        value = byte / 255
        channels.append(value / 12.92 if value <= 0.04045 else ((value + 0.055) / 1.055) ** 2.4)
    return .2126 * channels[0] + .7152 * channels[1] + .0722 * channels[2]


def contrast_ratio(a: tuple[int, int, int], b: tuple[int, int, int] = BG) -> float:
    high, low = sorted((luminance(a), luminance(b)), reverse=True)
    return (high + .05) / (low + .05)


def ensure_edge_contrast(value: str, threshold: float = 3.2) -> str:
    rgb = color_rgb(value)
    if rgb is None or contrast_ratio(rgb) >= threshold:
        return value
    h, light, sat = colorsys.rgb_to_hls(*(component / 255 for component in rgb))
    low, high = light, 1.0
    for _ in range(24):
        candidate = (low + high) / 2
        test = tuple(round(c * 255) for c in colorsys.hls_to_rgb(h, candidate, max(sat, .35)))
        if contrast_ratio(test) >= threshold:
            high = candidate
        else:
            low = candidate
    result = tuple(round(c * 255) for c in colorsys.hls_to_rgb(h, high, max(sat, .35)))
    return "#%02x%02x%02x" % result


def polygon_area(element: ET.Element) -> float:
    if local_name(element.tag) != "polygon":
        return 0.0
    values = [float(v) for v in re.findall(r"[-+]?(?:\d*\.\d+|\d+\.?\d*)(?:[eE][-+]?\d+)?", element.get("points", ""))]
    if len(values) < 6 or len(values) % 2:
        return 0.0
    pts = list(zip(values[::2], values[1::2]))
    return abs(sum(pts[i][0] * pts[(i+1) % len(pts)][1] - pts[(i+1) % len(pts)][0] * pts[i][1] for i in range(len(pts))) / 2)


def mix(a: tuple[int, int, int], b: tuple[int, int, int], amount: float) -> tuple[int, int, int]:
    return tuple(round(x * (1-amount) + y * amount) for x, y in zip(a, b))


def hex_color(rgb: tuple[int, int, int]) -> str:
    return "#%02x%02x%02x" % rgb


def gradient_stops(base: tuple[int, int, int], side: bool) -> list[tuple[str, str]]:
    # Teal-tinted highlights preserve the reference palette; each material face gets
    # highlight, midtone and deep shade, not a flat high-saturation fill.
    highlight = mix(base, (181, 246, 242), .25 if side else .34)
    highlight_hex = ensure_edge_contrast(hex_color(highlight), 3.2)
    shadow = mix(base, (2, 10, 17), .38 if side else .28)
    return [("0%", highlight_hex), ("48%", hex_color(base)), ("100%", hex_color(shadow))]


def get_art_bbox(elements: list[ET.Element], svg_path: Path) -> tuple[float, float, float, float]:
    bounds: list[tuple[float, float, float, float]] = []
    for node in elements:
        for element in node.iter():
            name = local_name(element.tag)
            if name in SHAPES:
                box = _shape_bounds(element, str(svg_path))
                if box:
                    bounds.append(box)
            # Labels stay at the original anchors and grow by font size; only the
            # illustration footprint is scaled, so text never gets pushed into art.
    if not bounds:
        raise ValueError(f"{svg_path}: aucune géométrie ni étiquette à mettre en relief")
    return min(b[0] for b in bounds), min(b[1] for b in bounds), max(b[2] for b in bounds), max(b[3] for b in bounds)


def transformed_shape_bounds(element: ET.Element, parents: dict[ET.Element, ET.Element], svg_path: Path) -> tuple[float, float, float, float] | None:
    """Return a shape AABB after every nested SVG group transform."""
    bounds = _shape_bounds(element, str(svg_path))
    if not bounds:
        return None
    x0, y0, x1, y1 = bounds
    points = [(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
    chain: list[ET.Element] = []
    current: ET.Element | None = element
    while current is not None:
        chain.append(current)
        current = parents.get(current)
    for ancestor in chain:
        operations = re.findall(r"([A-Za-z]+)\s*\(([^)]*)\)", ancestor.get("transform", ""))
        for kind, raw in reversed(operations):
            values = [float(value) for value in re.findall(r"[-+]?(?:\d*\.\d+|\d+\.?\d*)(?:[eE][-+]?\d+)?", raw)]
            updated=[]
            for x,y in points:
                if kind == "translate":
                    tx=values[0];ty=values[1] if len(values)>1 else 0.0;x,y=x+tx,y+ty
                elif kind == "scale":
                    sx=values[0];sy=values[1] if len(values)>1 else sx;x,y=x*sx,y*sy
                elif kind == "matrix" and len(values)==6:
                    a,b,c,d,e,f=values;x,y=a*x+c*y+e,b*x+d*y+f
                elif kind == "rotate":
                    angle=math.radians(values[0]);cx=values[1] if len(values)>2 else 0.0;cy=values[2] if len(values)>2 else 0.0
                    x0r,y0r=x-cx,y-cy;x,y=cx+x0r*math.cos(angle)-y0r*math.sin(angle),cy+x0r*math.sin(angle)+y0r*math.cos(angle)
                updated.append((x,y))
            points=updated
    xs=[point[0] for point in points];ys=[point[1] for point in points]
    return min(xs),min(ys),max(xs),max(ys)


def _gradient_for(element: ET.Element, ident: str, index: int, defs: ET.Element) -> bool:
    name = local_name(element.tag)
    fill = element.get("fill", "black")
    base = color_rgb(fill)
    if base is None or fill == "none" or fill.startswith("url("):
        return False
    bounds = _shape_bounds(element, ident)
    if not bounds:
        return False
    width, height = bounds[2] - bounds[0], bounds[3] - bounds[1]
    area = polygon_area(element) if name == "polygon" else width * height
    minimum = 125 if name == "polygon" else 560 if name == "rect" else 1400
    if area < minimum:
        return False
    side = height / max(width, 1) > .58
    gradient_id = f"depth-{ident}-{index}"
    gradient = ET.SubElement(defs, f"{NS}linearGradient", {
        "id": gradient_id, "x1": "0%", "y1": "0%", "x2": "0%", "y2": "100%",
        "data-volume-tone-count": "3",
    })
    for offset, color in gradient_stops(base, side):
        ET.SubElement(gradient, f"{NS}stop", {"offset": offset, "stop-color": color})
    element.set("fill", f"url(#{gradient_id})")
    return True


def enhance_svg(svg_path: Path, scale_cap: float = 1.35) -> dict[str, float | int]:
    tree = ET.parse(svg_path)
    root = tree.getroot()
    if root.get("data-depth-pass") == "1":
        raise ValueError(f"{svg_path}: passe de relief déjà appliquée")
    original_children = list(root)
    visual_children = [node for node in original_children if local_name(node.tag) in SHAPES | {"g"}]
    if not visual_children:
        raise ValueError(f"{svg_path}: aucun élément SVG visuel à enrichir")

    ident = svg_path.stem
    defs = next((node for node in root if local_name(node.tag) == "defs"), None)
    if defs is None:
        defs = ET.Element(f"{NS}defs")
        root.insert(0, defs)
    # Existing material gradients are valid volumetric faces too; make their
    # three-stop construction explicit for the visual-quality audit.
    for gradient in defs:
        if local_name(gradient.tag) in {"linearGradient", "radialGradient"}:
            stops = [child for child in gradient if local_name(child.tag) == "stop"]
            if len(stops) >= 3:
                gradient.set("data-volume-tone-count", "3")
                first_color = stops[0].get("stop-color", "")
                if color_rgb(first_color) and contrast_ratio(color_rgb(first_color)) < 3.0:
                    stops[0].set("stop-color", ensure_edge_contrast(first_color, 3.2))

    # Reuse a flattened, low-opacity ellipse already designed as a ground shadow;
    # otherwise place a restrained new shadow just under the actual device footprint.
    parents = {child: parent for parent in root.iter() for child in parent}
    geometry: list[tuple[ET.Element, tuple[float, float, float, float]]] = []
    for node in visual_children:
        for element in node.iter():
            if local_name(element.tag) in SHAPES:
                box = transformed_shape_bounds(element, parents, svg_path)
                if box:
                    geometry.append((element, box))
    non_ellipses = [box for element, box in geometry if local_name(element.tag) != "ellipse"]
    base_bottom = max((box[3] for box in non_ellipses), default=0.0)
    floor_candidates = [
        (element, box) for element, box in geometry
        if local_name(element.tag) == "ellipse"
        and parents.get(element) is root
        and box[2]-box[0] >= 100 and box[3]-box[1] <= 18
        and box[1] >= base_bottom-15
    ]
    ground_shadow = max(floor_candidates, key=lambda pair: pair[1][2]-pair[1][0])[0] if floor_candidates else None
    art_boxes = [box for element, box in geometry if element is not ground_shadow]
    if not art_boxes:
        raise ValueError(f"{svg_path}: impossible de mesurer la scène")
    ax0, ay0 = min(b[0] for b in art_boxes), min(b[1] for b in art_boxes)
    ax1, ay1 = max(b[2] for b in art_boxes), max(b[3] for b in art_boxes)
    aw = max(ax1 - ax0, 1)
    shadow = None if ground_shadow is not None else ET.Element(f"{NS}ellipse", {
        "class": "depth-ground-shadow", "cx": f"{(ax0+ax1)/2:.3f}",
        "cy": f"{min(ay1, 270.0):.3f}", "rx": f"{min(aw*.22, 115, max(5.0, min((ax0+ax1)/2-SAFE[0], SAFE[2]-(ax0+ax1)/2)-2)):.3f}", "ry": "2.4",
        "fill": "#01070c", "opacity": ".78", "filter": f"url(#{ident}-soft-shadow)",
    })
    soft_filter = ET.SubElement(defs, f"{NS}filter", {
        "id": f"{ident}-soft-shadow", "x": "-10%", "y": "-35%", "width": "120%", "height": "190%",
    })
    ET.SubElement(soft_filter, f"{NS}feGaussianBlur", {"stdDeviation": "2.4"})
    if ground_shadow is not None:
        ground_shadow.set("class", (ground_shadow.get("class", "") + " depth-ground-shadow").strip())
        ground_shadow.set("fill", "#01070c")
        ground_shadow.set("opacity", ".72")
        ground_shadow.set("filter", f"url(#{ident}-soft-shadow)")

    edge_filter = ET.SubElement(defs, f"{NS}filter", {
        "id": f"{ident}-edge-glow", "x": "-20%", "y": "-20%", "width": "140%", "height": "140%",
    })
    ET.SubElement(edge_filter, f"{NS}feGaussianBlur", {"in": "SourceGraphic", "stdDeviation": ".48", "result": "soft"})
    merge = ET.SubElement(edge_filter, f"{NS}feMerge")
    ET.SubElement(merge, f"{NS}feMergeNode", {"in": "soft"})
    ET.SubElement(merge, f"{NS}feMergeNode", {"in": "SourceGraphic"})

    labels = [element for element in root.iter() if local_name(element.tag) == "text"]
    for element in labels:
        size = float(element.get("font-size", "16"))
        if size < 18:
            element.set("font-size", "18")
        fill = element.get("fill")
        if fill and color_rgb(fill) and contrast_ratio(color_rgb(fill)) < 4.5:
            element.set("fill", ensure_edge_contrast(fill, 4.6))

    def clamp_label(element: ET.Element) -> None:
        x0, y0, x1, y1 = _label_bounds(element, str(svg_path))
        x = float(element.get("x", "0")); y = float(element.get("y", "0"))
        if x0 < 39.5:
            x += 39.5 - x0
        if x1 > 440.5:
            x -= x1 - 440.5
        if y0 < 26.5:
            y += 26.5 - y0
        if y1 > 273.5:
            y -= y1 - 273.5
        element.set("x", f"{x:.3f}"); element.set("y", f"{y:.3f}")

    for label in labels:
        clamp_label(label)
    for _ in range(5):
        collisions = False
        for i, first in enumerate(labels):
            for second in labels[i+1:]:
                if _overlap(_label_bounds(first, str(svg_path)), _label_bounds(second, str(svg_path)), 1.6):
                    collisions = True
                    if abs(float(first.get("y", "0")) - float(second.get("y", "0"))) < 4:
                        left, right = (first, second) if float(first.get("x", "0")) < float(second.get("x", "0")) else (second, first)
                        shift = 2.5
                        left.set("x", f"{float(left.get('x', '0'))-shift:.3f}")
                        right.set("x", f"{float(right.get('x', '0'))+shift:.3f}")
                        clamp_label(left); clamp_label(right)
                    else:
                        upper, lower = (first, second) if float(first.get("y", "0")) < float(second.get("y", "0")) else (second, first)
                        upper_box = _label_bounds(upper, str(svg_path)); lower_box = _label_bounds(lower, str(svg_path))
                        delta = max(2.0, upper_box[3] - lower_box[1] + 2.0)
                        lower.set("y", f"{float(lower.get('y', '0'))+delta:.3f}")
                        clamp_label(lower)
                    if _overlap(_label_bounds(first, str(svg_path)), _label_bounds(second, str(svg_path)), 1.6):
                        if float(first.get("font-size", "18")) > 17:
                            first.set("font-size", "17")
                        if float(second.get("font-size", "18")) > 17:
                            second.set("font-size", "17")
                        clamp_label(first); clamp_label(second)
        if not collisions:
            break

    # Preserve a visible typographic gap on 390px layouts even when long side labels
    # nearly meet while staying just inside the validator's collision threshold.
    for i, first in enumerate(labels):
        for second in labels[i+1:]:
            if abs(float(first.get("y", "0")) - float(second.get("y", "0"))) >= 4:
                continue
            first_box = _label_bounds(first, str(svg_path)); second_box = _label_bounds(second, str(svg_path))
            left, right = (first, second) if first_box[0] < second_box[0] else (second, first)
            left_box = _label_bounds(left, str(svg_path)); right_box = _label_bounds(right, str(svg_path))
            gap = right_box[0] - left_box[2]
            if 0 <= gap < 24:
                needed = 24 - gap
                move_left = min(needed * .75, max(0.0, left_box[0] - 40.0))
                move_right = min(needed - move_left, max(0.0, 440.0 - right_box[2]))
                move_left += min(needed - move_left - move_right, max(0.0, left_box[0] - 40.0 - move_left))
                left.set("x", f"{float(left.get('x', '0'))-move_left:.3f}")
                right.set("x", f"{float(right.get('x', '0'))+move_right:.3f}")
                clamp_label(left); clamp_label(right)

    gradient_count = 0
    edge_count = 0
    element_index = 0
    for node in visual_children:
        for element in node.iter():
            name = local_name(element.tag)
            if name == "text":
                size = float(element.get("font-size", "16"))
                if size < 18:
                    element.set("font-size", "18")
                fill = element.get("fill")
                if fill and color_rgb(fill) and contrast_ratio(color_rgb(fill)) < 4.5:
                    element.set("fill", ensure_edge_contrast(fill, 4.6))
                continue
            if name not in SHAPES:
                continue
            element_index += 1
            if _gradient_for(element, ident, element_index, defs):
                gradient_count += 1
            stroke = element.get("stroke")
            if stroke and stroke != "none":
                if color_rgb(stroke):
                    element.set("stroke", ensure_edge_contrast(stroke, 3.2))
                current = float(element.get("stroke-width", "1"))
                box = _shape_bounds(element, str(svg_path))
                large = box and max(box[2]-box[0], box[3]-box[1]) >= 18
                minimum = 1.65 if large and name in {"polygon", "rect", "path"} else 1.15
                if current < minimum:
                    element.set("stroke-width", f"{minimum:.2f}")
            if name in {"polygon", "rect"}:
                box = _shape_bounds(element, str(svg_path))
                if box and (polygon_area(element) >= 125 if name == "polygon" else (box[2]-box[0])*(box[3]-box[1]) >= 560):
                    element.set("filter", f"url(#{ident}-edge-glow)")
                    element.set("class", (element.get("class", "") + " depth-emphasis").strip())
                    edge_count += 1

    bbox = (min(b[0] for b in art_boxes), min(b[1] for b in art_boxes), max(b[2] for b in art_boxes), max(b[3] for b in art_boxes))
    if shadow is not None:
        shadow_box = next((box for element, box in geometry if element is ground_shadow), None)
        if shadow_box:
            bbox = (min(bbox[0], shadow_box[0]), min(bbox[1], shadow_box[1]), max(bbox[2], shadow_box[2]), max(bbox[3], shadow_box[3]))
    width, height = bbox[2] - bbox[0], bbox[3] - bbox[1]
    if width <= 0 or height <= 0:
        raise ValueError(f"{svg_path}: zone de dessin vide")
    # Reserve genuine vertical clearance between the enlarged scene and header/footer labels.
    header_bottom = max((_label_bounds(label, str(svg_path))[3] for label in labels if float(label.get("y", "0")) <= 100), default=SAFE[1])
    footer_top = min((_label_bounds(label, str(svg_path))[1] for label in labels if float(label.get("y", "0")) >= 200), default=SAFE[3])
    safe_top = max(SAFE[1], header_bottom + 8.0)
    safe_bottom = min(SAFE[3], footer_top - 8.0)
    if safe_bottom <= safe_top:
        raise ValueError(f"{svg_path}: aucun espace sûr entre titre et légendes")
    available_width = SAFE[2]-SAFE[0]
    available_height = safe_bottom-safe_top
    scale = min(scale_cap, available_width/width, available_height/height)
    scale = max(.82, scale)
    cx, cy = (bbox[0]+bbox[2])/2, (bbox[1]+bbox[3])/2
    target_cx, target_cy = (SAFE[0]+SAFE[2])/2, (safe_top+safe_bottom)/2
    dx, dy = target_cx-cx*scale, target_cy-cy*scale
    transformed = (target_cx-width*scale/2, target_cy-height*scale/2, target_cx+width*scale/2, target_cy+height*scale/2)
    wrapper = ET.Element(f"{NS}g", {
        "class": "depth-scene", "data-safe-bounds": f"{transformed[0]:.3f} {transformed[1]:.3f} {transformed[2]-transformed[0]:.3f} {transformed[3]-transformed[1]:.3f}",
        "transform": f"translate({dx:.4f} {dy:.4f}) scale({scale:.4f})",
    })
    if shadow is not None:
        wrapper.append(shadow)
    for node in visual_children:
        root.remove(node)
        wrapper.append(node)
    child_list = list(root)
    first_text = min((i for i, node in enumerate(child_list) if local_name(node.tag) == "text"), default=len(child_list))
    after_headers = max((i + 1 for i, node in enumerate(child_list) if local_name(node.tag) in {"title", "desc", "defs", "style"}), default=0)
    root.insert(min(first_text, after_headers), wrapper)
    root.set("data-depth-pass", "1")
    root.set("data-depth-gradient-count", str(gradient_count))
    tree.write(svg_path, encoding="utf-8", xml_declaration=True)
    return {
        "gradients": gradient_count, "emphasis_edges": edge_count,
        "scale": round(scale, 4), "scene_width_390": round(width*scale*390/480, 1),
        "scene_height_390": round(height*scale*390/480, 1),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("svg", nargs="+", type=Path, help="SVG paths to improve (apply only to explicitly named drawings)")
    args = parser.parse_args()
    try:
        for svg_path in args.svg:
            print(f"{svg_path}: {enhance_svg(svg_path)}")
    except (OSError, ValueError, ET.ParseError) as exc:
        print(f"ÉCHEC — passe de relief : {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
