#!/usr/bin/env python3
"""Validate Atlas metadata and self-contained, responsive animated SVG assets."""
from __future__ import annotations

import argparse
import json
import math
import re
import sys
import unicodedata
import xml.etree.ElementTree as ET
from pathlib import Path, PurePosixPath
from typing import Any

MAX_SVG_BYTES = 200_000
MIN_LABEL_FONT_SIZE = 16.0
MOBILE_VIEWPORT_WIDTH = 390.0
MIN_RENDERED_LABEL_PX = 9.0
MIN_SVG_LABELS = 3
MAX_SVG_LABELS = 8
LABEL_CLEARANCE = 1.5
VIEWBOX = (0.0, 0.0, 480.0, 300.0)
SAFE_MARGIN_PERCENT = 8.0
MAX_SVG_FILTERS = 2
MAX_SVG_GAUSSIAN_BLURS = 2
MAX_GAUSSIAN_BLUR_SIGMA = 2.4
MAX_SVG_GRADIENTS = 32
MAX_SVG_ANIMATED_ELEMENTS = 14
SVG_NS = "http://www.w3.org/2000/svg"
SVG_TAG = f"{{{SVG_NS}}}svg"
FORBIDDEN_TAGS = {"script", "foreignObject", "image", "feImage", "audio", "video", "iframe", "textPath", "use"}
SAFE_FONT_FAMILIES = {"Arial, Helvetica, sans-serif", "Arial, sans-serif", "sans-serif"}
COMPOSITION_SIMILARITY_WARNING_THRESHOLD = 0.95
COMPOSITION_GRID_COLUMNS = 12
COMPOSITION_GRID_ROWS = 12
ISOMETRIC_TOLERANCE_DEG = 3.0
ISOMETRIC_REQUIRED_IDS = {
    "cpu-048-interruptions-exceptions-traps", "cpu-049-atomiques-barrieres-memoire",
    "cpu-023-format-instruction-binaire", "cpu-036-ligne-cache-localite",
    "cpu-024-cycle-instruction",
    "cpu-037-ensembles-voies-tags", "cpu-056-extensions-vectorielles",
    "cpu-061-bus-address-data-control", "cpu-062-ring-mesh-fabric", "cpu-063-pcie-cpu-lanes",
    "cpu-065-cpu-chipset-link", "cpu-066-integrated-discrete-gpu", "cpu-067-nvme-dma",
    "cpu-068-socket-chipset-bios", "cpu-069-vrm-eps-power", "cpu-070-reset-vector-post",
    "cpu-071-quartz-clock-pll", "cpu-072-frequency-ghz", "cpu-074-ipc",
    "cpu-075-latency-throughput", "cpu-076-benchmark-reproducible", "cpu-077-amdahl-parallel-speedup",
    "cpu-078-resource-bottleneck", "cpu-079-tdp-package-power", "cpu-080-dvfs-cstates",
    "cpu-081-die-ihs-heatsink-path", "cpu-082-thermal-paste-contact", "cpu-083-heatpipes-heatsink",
    "cpu-084-case-airflow-noise", "cpu-085-aio-liquid-loop", "cpu-086-thermal-sensor-limit",
    "cpu-088-overclock-stability", "cpu-089-undervolting-stability", "cpu-090-install-remove-socket",
    "cpu-091-read-cpu-name-specs", "cpu-092-choose-by-workload", "cpu-093-identify-linux-cpu",
    "cpu-094-linux-monitoring", "cpu-095-cpu-100-percent", "cpu-096-no-post-diagnostic",
    "cpu-097-bent-pins-socket-damage", "cpu-098-spectre-speculative-execution",
    "cpu-099-meltdown-privilege-check", "cpu-100-classical-quantum-processor",
}
# Narrow grandfathering for the 61 visually rechecked legacy drawings; every new subject
# must opt into the structural isometry contract, rather than silently passing as a flat SVG.
ISOMETRIC_REVIEWED_LEGACY_NUMBERS = set(range(1, 37)) | set(range(38, 56)) | set(range(57, 61)) | {64, 73, 87}
AUDIT_PENDING_ISOMETRIC_IDS: set[str] = set()
FORBIDDEN_TRIGGER_TERMS = (
    "isométrique", "isometric", "exemple", "example", "capacité", "capacity",
    "placement", "hologramme", "asset", "batch", "gabarit", "template", "projet",
)
PATH_TOKEN = re.compile(r"[A-Za-z]|[-+]?(?:\d*\.\d+|\d+\.?\d*)(?:[eE][-+]?\d+)?")
EXTERNAL_SCHEME = re.compile(r"(?:https?:|data:|file:|javascript:|//)", re.IGNORECASE)
URL_RE = re.compile(r"url\(\s*(['\"]?)(.*?)\1\s*\)", re.IGNORECASE)


class ValidationError(Exception):
    pass


def _local_name(tag: str) -> str:
    return tag.rsplit("}", 1)[-1]


def _number(value: str, context: str) -> float:
    try:
        number = float(value)
    except (TypeError, ValueError) as exc:
        raise ValidationError(f"{context}: valeur numérique invalide {value!r}") from exc
    if not math.isfinite(number):
        raise ValidationError(f"{context}: valeur non finie interdite {value!r}")
    return number


def _safe_path(path_value: str) -> PurePosixPath:
    path = PurePosixPath(path_value)
    if path.is_absolute() or ".." in path.parts or not path.parts:
        raise ValidationError(f"chemin non sûr dans le manifeste : {path_value!r}")
    return path


def _check_path_data(data: str, safe: tuple[float, float, float, float], where: str, stroke: float = 0.0) -> None:
    tokens = PATH_TOKEN.findall(data)
    remainder = PATH_TOKEN.sub("", data)
    if remainder.strip(" ,\t\r\n"):
        raise ValidationError(f"{where}: commande SVG inconnue ou mal formée")
    if not tokens:
        raise ValidationError(f"{where}: chemin vide")
    min_x, min_y, max_x, max_y = safe
    min_x += stroke
    min_y += stroke
    max_x -= stroke
    max_y -= stroke
    arity = {"M": 2, "L": 2, "H": 1, "V": 1, "C": 6, "S": 4, "Q": 4, "T": 2}
    i = 0
    command: str | None = None
    first_move = False
    while i < len(tokens):
        if tokens[i].isalpha():
            command = tokens[i]
            i += 1
            if command in ("Z", "z"):
                command = None
                continue
            if command not in arity or command.islower():
                raise ValidationError(f"{where}: seules les commandes de chemin absolues simples sont admises")
            first_move = command == "M"
        elif command is None:
            raise ValidationError(f"{where}: nombres sans commande")

        count = arity[command]
        if i + count > len(tokens) or any(token.isalpha() for token in tokens[i:i + count]):
            raise ValidationError(f"{where}: coordonnées incomplètes")
        nums = [float(token) for token in tokens[i:i + count]]
        i += count
        if command == "H":
            points = [(nums[0], 240.0)]
        elif command == "V":
            points = [(240.0, nums[0])]
        else:
            points = list(zip(nums[0::2], nums[1::2]))
        for x, y in points:
            if not (min_x <= x <= max_x and min_y <= y <= max_y):
                raise ValidationError(f"{where}: point ({x:g}, {y:g}) hors de la zone centrale de sécurité")
        if first_move:
            command = "L"  # SVG treats subsequent coordinate pairs after M as L.
            first_move = False


def _label_bounds(element: ET.Element, where: str) -> tuple[float, float, float, float]:
    attrs = element.attrib
    text = (element.text or "").strip()
    size = _number(attrs.get("font-size", "0"), where)
    width = sum(size * (0.34 if char.isspace() else 0.32 if char in "ilI.,:;!'|" else 0.90 if char in "MW@%" else 0.68 if char.isupper() else 0.60) for char in text)
    x = _number(attrs.get("x", "0"), where)
    y = _number(attrs.get("y", "0"), where)
    anchor = attrs.get("text-anchor", "start")
    x0 = x if anchor == "start" else x - width / 2 if anchor == "middle" else x - width
    stroke = _number(attrs.get("stroke-width", "0"), where) / 2
    return x0 - stroke, y - size * 1.05 - stroke, x0 + width + stroke, y + size * 0.35 + stroke


def _shape_bounds(element: ET.Element, where: str) -> tuple[float, float, float, float] | None:
    name = _local_name(element.tag)
    attrs = element.attrib
    if name == "rect":
        x,y,w,h=(_number(attrs.get(key, "0"), where) for key in ("x","y","width","height"))
        return x,y,x+w,y+h
    if name in {"circle","ellipse"}:
        cx=_number(attrs.get("cx","0"),where); cy=_number(attrs.get("cy","0"),where)
        rx=_number(attrs.get("r","0"),where) if name=="circle" else _number(attrs.get("rx","0"),where)
        ry=rx if name=="circle" else _number(attrs.get("ry","0"),where)
        return cx-rx,cy-ry,cx+rx,cy+ry
    if name == "line":
        x1=_number(attrs.get("x1","0"),where); y1=_number(attrs.get("y1","0"),where)
        x2=_number(attrs.get("x2","0"),where); y2=_number(attrs.get("y2","0"),where)
        return min(x1,x2),min(y1,y2),max(x1,x2),max(y1,y2)
    if name in {"polyline","polygon"}:
        vals=[float(v) for v in re.findall(r"[-+]?(?:\d*\.\d+|\d+\.?\d*)(?:[eE][-+]?\d+)?",attrs.get("points",""))]
    elif name == "path":
        vals=[float(v) for v in PATH_TOKEN.findall(attrs.get("d","")) if not v.isalpha()]
    else:
        return None
    if len(vals)<4 or len(vals)%2:
        return None
    xs,ys=vals[0::2],vals[1::2]
    return min(xs),min(ys),max(xs),max(ys)


def _overlap(a: tuple[float,float,float,float], b: tuple[float,float,float,float], clearance: float = 0) -> bool:
    return not (a[2]+clearance <= b[0] or b[2]+clearance <= a[0] or a[3]+clearance <= b[1] or b[3]+clearance <= a[1])


def _check_geometry(element: ET.Element, safe: tuple[float, float, float, float], where: str) -> None:
    name = _local_name(element.tag)
    attrs = element.attrib
    min_x, min_y, max_x, max_y = safe
    stroke = _number(attrs.get("stroke-width", "0"), where) / 2

    def inside(x0: float, y0: float, x1: float, y1: float) -> None:
        if x0 - stroke < min_x or y0 - stroke < min_y or x1 + stroke > max_x or y1 + stroke > max_y:
            raise ValidationError(f"{where}: dessin ou trait [{x0:g}, {y0:g}, {x1:g}, {y1:g}] hors de la zone centrale de sécurité [{min_x:g}, {min_y:g}, {max_x:g}, {max_y:g}]")

    if "transform" in attrs:
        bounds = attrs.get("data-safe-bounds", "").replace(",", " ").split()
        if len(bounds) != 4:
            raise ValidationError(f"{where}: un élément transformé doit déclarer data-safe-bounds='x y largeur hauteur'")
        x, y, width, height = (_number(value, where) for value in bounds)
        if width < 0 or height < 0:
            raise ValidationError(f"{where}: data-safe-bounds doit avoir une largeur et hauteur positives")
        inside(x, y, x + width, y + height)

    if name == "path":
        _check_path_data(attrs.get("d", ""), safe, where, stroke)
    elif name == "rect":
        x = _number(attrs.get("x", "0"), where)
        y = _number(attrs.get("y", "0"), where)
        width = _number(attrs.get("width", "0"), where)
        height = _number(attrs.get("height", "0"), where)
        inside(x, y, x + width, y + height)
    elif name in {"circle", "ellipse"}:
        cx = _number(attrs.get("cx", "0"), where)
        cy = _number(attrs.get("cy", "0"), where)
        rx = _number(attrs.get("r", "0"), where) if name == "circle" else _number(attrs.get("rx", "0"), where)
        ry = rx if name == "circle" else _number(attrs.get("ry", "0"), where)
        inside(cx - rx, cy - ry, cx + rx, cy + ry)
    elif name == "line":
        x1 = _number(attrs.get("x1", "0"), where)
        y1 = _number(attrs.get("y1", "0"), where)
        x2 = _number(attrs.get("x2", "0"), where)
        y2 = _number(attrs.get("y2", "0"), where)
        inside(min(x1, x2), min(y1, y2), max(x1, x2), max(y1, y2))
    elif name in {"polyline", "polygon"}:
        vals = [float(v) for v in re.findall(r"[-+]?(?:\d*\.\d+|\d+\.?\d*)(?:[eE][-+]?\d+)?", attrs.get("points", ""))]
        if len(vals) < 4 or len(vals) % 2:
            raise ValidationError(f"{where}: points invalide")
        xs, ys = vals[0::2], vals[1::2]
        inside(min(xs), min(ys), max(xs), max(ys))
    elif name == "text":
        text = (element.text or "").strip()
        if not text or list(element):
            raise ValidationError(f"{where}: une étiquette doit contenir du texte simple, sans tspan")
        font_size = _number(attrs.get("font-size", "0"), where)
        if font_size < MIN_LABEL_FONT_SIZE:
            raise ValidationError(f"{where}: taille de libellé trop petite; minimum {MIN_LABEL_FONT_SIZE:g} unités")
        if attrs.get("font-family") not in SAFE_FONT_FAMILIES:
            raise ValidationError(f"{where}: utiliser une police système sûre (Arial, Helvetica, sans-serif)")
        anchor = attrs.get("text-anchor", "start")
        if anchor not in {"start", "middle", "end"}:
            raise ValidationError(f"{where}: text-anchor invalide")
        x0,y0,x1,y1=_label_bounds(element,where)
        inside(x0,y0,x1,y1)


def _isometric_face_errors(root: ET.Element, svg_path: Path) -> list[str]:
    """Check explicit iso faces, projected axes and a connected, three-sided component."""
    if root.attrib.get("data-isometric-scene") != "true":
        return []
    errors: list[str] = []
    faces = [element for element in root.iter() if _local_name(element.tag) == "polygon" and element.attrib.get("data-iso-face") == "true"]
    if len(faces) < 6:
        errors.append(f"{svg_path}: une scène isométrique doit contenir au moins six faces contrôlées")
        return errors

    parsed: list[tuple[list[tuple[float, float]], tuple[float, float]]] = []
    valid_geometry = True
    for index, face in enumerate(faces, start=1):
        raw_points = face.attrib.get("points", "").replace(",", " ").split()
        try:
            values = [_number(value, str(svg_path)) for value in raw_points]
            if len(values) < 6 or len(values) % 2:
                raise ValueError("polygone isométrique mal formé")
            points = list(zip(values[0::2], values[1::2]))
        except (ValueError, ValidationError) as exc:
            errors.append(f"{svg_path}: face isométrique {index} invalide ({exc})")
            valid_geometry = False
            continue
        orientations: list[float] = []
        for edge, (start, end) in enumerate(zip(points, points[1:] + points[:1]), start=1):
            dx, dy = end[0] - start[0], end[1] - start[1]
            if math.hypot(dx, dy) < 1e-6:
                errors.append(f"{svg_path}: arête nulle sur la face isométrique {index}")
                valid_geometry = False
                continue
            angle = math.degrees(math.atan2(abs(dy), abs(dx)))
            nearest_axis = min((30.0, 90.0), key=lambda axis: abs(angle - axis))
            if abs(angle - nearest_axis) > ISOMETRIC_TOLERANCE_DEG:
                errors.append(
                    f"{svg_path}: arête {edge} de la face isométrique {index} à {angle:.1f}°; "
                    f"axes attendus ±30° ou verticale 90° (tolérance ±{ISOMETRIC_TOLERANCE_DEG:g}°)"
                )
                valid_geometry = False
            # Keep an undirected orientation family for testing the three distinct visible planes.
            direction = math.degrees(math.atan2(dy, dx)) % 180
            orientations.append(direction)
        unique_axes: list[float] = []
        for direction in orientations:
            axis = min((0.0, 30.0, 90.0, 150.0), key=lambda value: min(abs(direction-value), 180-abs(direction-value)))
            if not any(min(abs(axis-old), 180-abs(axis-old)) < 1e-3 for old in unique_axes):
                unique_axes.append(axis)
        if len(points) != 4 or len(unique_axes) != 2:
            errors.append(f"{svg_path}: chaque face contrôlée doit être un parallélogramme à quatre arêtes isométriques")
            valid_geometry = False
        parsed.append((points, tuple(sorted(unique_axes[:2])) if len(unique_axes) >= 2 else (0.0, 0.0)))

    if not valid_geometry or len(parsed) != len(faces):
        return errors

    def edge_key(start: tuple[float, float], end: tuple[float, float]) -> tuple[tuple[float, float], tuple[float, float]]:
        return tuple(sorted(((round(start[0], 2), round(start[1], 2)), (round(end[0], 2), round(end[1], 2)))))

    face_edges = [
        {edge_key(start, end) for start, end in zip(points, points[1:] + points[:1])}
        for points, _ in parsed
    ]
    has_three_connected_faces = False
    for first in range(len(parsed)):
        for second in range(first + 1, len(parsed)):
            if parsed[first][1] == parsed[second][1] or not face_edges[first].intersection(face_edges[second]):
                continue
            for third in range(second + 1, len(parsed)):
                orientations = {parsed[first][1], parsed[second][1], parsed[third][1]}
                if (
                    len(orientations) == 3
                    and face_edges[first].intersection(face_edges[third])
                    and face_edges[second].intersection(face_edges[third])
                ):
                    points = parsed[first][0] + parsed[second][0] + parsed[third][0]
                    width = max(point[0] for point in points) - min(point[0] for point in points)
                    height = max(point[1] for point in points) - min(point[1] for point in points)
                    if width >= 30.0 and height >= 20.0:
                        has_three_connected_faces = True
                        break
            if has_three_connected_faces:
                break
        if has_three_connected_faces:
            break
    if not has_three_connected_faces:
        errors.append(f"{svg_path}: faces isométriques non reliées ou trop petites; montrer trois faces distinctes d’un même composant en volume (au moins 30 × 20 unités)")
    return errors


def _render_complexity_errors(root: ET.Element, svg_path: Path) -> list[str]:
    errors: list[str] = []
    filters = [element for element in root.iter() if _local_name(element.tag) == "filter"]
    blurs = [element for element in root.iter() if _local_name(element.tag) == "feGaussianBlur"]
    gradients = [element for element in root.iter() if _local_name(element.tag) in {"linearGradient", "radialGradient"}]
    animated = [element for element in root.iter() if "atlas-motion" in element.attrib.get("class", "").split()]
    if len(filters) > MAX_SVG_FILTERS:
        errors.append(f"{svg_path}: {len(filters)} filtres; maximum de complexité {MAX_SVG_FILTERS}")
    if len(blurs) > MAX_SVG_GAUSSIAN_BLURS:
        errors.append(f"{svg_path}: {len(blurs)} flous gaussiens; maximum {MAX_SVG_GAUSSIAN_BLURS}")
    for blur in blurs:
        values = blur.attrib.get("stdDeviation", "0").replace(",", " ").split()
        try:
            sigmas = [_number(value, str(svg_path)) for value in values]
        except ValidationError as exc:
            errors.append(str(exc))
            continue
        if not sigmas or any(sigma < 0 for sigma in sigmas):
            errors.append(f"{svg_path}: stdDeviation de flou doit être positif ou nul")
        elif max(sigmas) > MAX_GAUSSIAN_BLUR_SIGMA:
            errors.append(f"{svg_path}: rayon de flou {max(sigmas):g}; maximum {MAX_GAUSSIAN_BLUR_SIGMA:g}")
    for filter_element in filters:
        if filter_element.attrib.get("filterUnits", "objectBoundingBox") != "objectBoundingBox":
            errors.append(f"{svg_path}: les filtres doivent rester bornés à l'objet (filterUnits='objectBoundingBox')")
            continue
        region: list[float] = []
        defaults = ("-10%", "-10%", "120%", "120%")
        for name, default in zip(("x", "y", "width", "height"), defaults):
            value = filter_element.attrib.get(name, default)
            match = re.fullmatch(r"\s*([-+]?(?:\d*\.\d+|\d+\.?\d*))%\s*", value)
            if not match:
                errors.append(f"{svg_path}: zone de filtre {name} doit être une borne en pourcentage de l'objet")
                region = []
                break
            region.append(float(match.group(1)))
        if region:
            x, y, width, height = region
            if (width <= 0 or height <= 0 or x < -50 or y < -50
                    or x + width > 160 or y + height > 160
                    or width > 210 or height > 210):
                errors.append(f"{svg_path}: zone de filtre trop large; elle doit rester localisée à l'objet visé")
    # One reserved, low-opacity discipline aura adds a radial gradient to each
    # production SVG; allow exactly that one visual token without relaxing the cap.
    gradient_limit = MAX_SVG_GRADIENTS + (1 if root.attrib.get("data-domain-atmosphere") == "1" else 0)
    if len(gradients) > gradient_limit:
        errors.append(f"{svg_path}: {len(gradients)} dégradés; maximum de complexité {gradient_limit}")
    if len(animated) > MAX_SVG_ANIMATED_ELEMENTS:
        errors.append(f"{svg_path}: {len(animated)} éléments animés; maximum de complexité {MAX_SVG_ANIMATED_ELEMENTS}")
    return errors


def validate_svg(svg_path: Path) -> list[str]:
    errors: list[str] = []
    try:
        raw = svg_path.read_bytes()
    except OSError as exc:
        return [f"SVG illisible {svg_path}: {exc}"]
    if len(raw) >= MAX_SVG_BYTES:
        errors.append(f"{svg_path}: {len(raw)} octets, limite stricte {MAX_SVG_BYTES}")
    source = raw.decode("utf-8", errors="replace")
    if re.search(r"<!\s*(?:DOCTYPE|ENTITY)", source, re.IGNORECASE):
        errors.append(f"{svg_path}: DOCTYPE et ENTITY sont interdits")
    try:
        root = ET.fromstring(raw)
    except ET.ParseError as exc:
        return errors + [f"{svg_path}: XML invalide: {exc}"]
    if root.tag != SVG_TAG:
        errors.append(f"{svg_path}: la racine doit être un SVG dans l'espace de noms SVG")
        return errors
    errors.extend(_isometric_face_errors(root, svg_path))
    errors.extend(_render_complexity_errors(root, svg_path))
    if any(name.lower() in {"width", "height"} for name in root.attrib):
        errors.append(f"{svg_path}: ne pas fixer width/height sur la racine; le conteneur fournit la taille")
    root_style = root.attrib.get("style", "")
    if re.search(r"(?:^|;)\s*(?:width|height)\s*:", root_style, re.IGNORECASE):
        errors.append(f"{svg_path}: ne pas fixer width/height dans le style racine")
    vb = root.attrib.get("viewBox", "").replace(",", " ").split()
    safe = (38.4, 24.0, 441.6, 276.0)
    if len(vb) != 4:
        errors.append(f"{svg_path}: viewBox requis au format x y largeur hauteur")
    else:
        try:
            vx, vy, vw, vh = map(float, vb)
            if (vx, vy, vw, vh) != VIEWBOX:
                errors.append(f"{svg_path}: la base de dessin doit être viewBox='0 0 480 300'")
            if vw <= 0 or vh <= 0:
                errors.append(f"{svg_path}: viewBox doit avoir une taille positive")
            margin_text = root.attrib.get("data-safe-margin", "")
            margin_match = re.fullmatch(r"\s*([-+]?(?:\d*\.\d+|\d+\.?\d*))%\s*", margin_text)
            if not margin_match:
                raise ValidationError(f"{svg_path}: data-safe-margin doit être un pourcentage, par exemple '8%'")
            margin = float(margin_match.group(1))
            if not 0 <= margin < 50:
                raise ValidationError(f"{svg_path}: data-safe-margin doit être compris entre 0 % et 50 %")
            if margin < SAFE_MARGIN_PERCENT:
                errors.append(f"{svg_path}: data-safe-margin doit réserver au moins 8 % de chaque bord")
            safe = (vx + vw * margin / 100, vy + vh * margin / 100,
                    vx + vw * (1 - margin / 100), vy + vh * (1 - margin / 100))
        except (ValueError, ValidationError) as exc:
            errors.append(str(exc))
    if root.attrib.get("preserveAspectRatio") != "xMidYMid meet":
        errors.append(f"{svg_path}: preserveAspectRatio='xMidYMid meet' requis pour éviter découpe et déformation")
    if "background" in root.attrib.get("style", "").lower():
        errors.append(f"{svg_path}: le fond doit rester transparent")

    seen_ids: set[str] = set()
    motion_count = 0
    label_count = 0
    label_boxes: list[tuple[str,tuple[float,float,float,float]]] = []
    shape_boxes: list[tuple[str,tuple[float,float,float,float]]] = []
    style_text = "\n".join((node.text or "") for node in root.iter() if _local_name(node.tag) == "style")
    if "prefers-reduced-motion" in style_text:
        errors.append(f"{svg_path}: la préférence système ne doit pas arrêter l'animation; Lectura contrôle ce réglage")
    animation_rule = re.search(r"(?:^|})\s*\.atlas-motion\s*\{([^}]*)\}", style_text, re.IGNORECASE | re.DOTALL)
    if not animation_rule or not re.search(r"animation\s*:", animation_rule.group(1), re.IGNORECASE):
        errors.append(f"{svg_path}: la classe .atlas-motion doit définir une animation CSS par défaut")
    elif re.search(r"animation\s*:\s*none|animation-play-state\s*:\s*paused", animation_rule.group(1), re.IGNORECASE):
        errors.append(f"{svg_path}: l'animation doit être active par défaut")
    if not re.search(r"\.atlas-motion-off\s+\.atlas-motion\s*\{[^}]*animation\s*:\s*none\s*!important", style_text, re.IGNORECASE | re.DOTALL):
        errors.append(f"{svg_path}: ajouter .atlas-motion-off .atlas-motion {{ animation: none !important; }}")

    for element in root.iter():
        name = _local_name(element.tag)
        if not element.tag.startswith(f"{{{SVG_NS}}}"):
            errors.append(f"{svg_path}: élément hors de l'espace de noms SVG: <{name}>")
        if name in FORBIDDEN_TAGS or name.lower().startswith("animate"):
            errors.append(f"{svg_path}: élément interdit: <{name}>")
        if "id" in element.attrib:
            item_id = element.attrib["id"]
            if item_id in seen_ids:
                errors.append(f"{svg_path}: id SVG dupliqué {item_id!r}")
            seen_ids.add(item_id)
        if name == "text":
            label_count += 1
            label_text=(element.text or "").strip()
            try:
                label_font_size = _number(element.attrib.get("font-size", "0"), str(svg_path))
                rendered_size = label_font_size * MOBILE_VIEWPORT_WIDTH / VIEWBOX[2]
                if rendered_size < MIN_RENDERED_LABEL_PX:
                    errors.append(f"{svg_path}: libellé rendu à {rendered_size:.2f}px sur 390px; minimum {MIN_RENDERED_LABEL_PX:g}px")
                label_boxes.append((label_text,_label_bounds(element,str(svg_path))))
            except (ValueError,ValidationError):
                pass
        elif name in {"path","rect","circle","ellipse","line","polyline","polygon"}:
            opacity=_number(element.attrib.get("opacity","1"),str(svg_path))
            decorative_background = "atlas-domain-aura" in element.attrib.get("class", "").split()
            if opacity > 0 and not decorative_background:
                bounds=_shape_bounds(element,str(svg_path))
                if bounds:
                    shape_boxes.append((f"<{name}>",bounds))
        if "atlas-motion" in element.attrib.get("class", "").split():
            motion_count += 1
        if "transform" in element.attrib and name not in {"path", "rect", "circle", "ellipse", "line", "polyline", "polygon"}:
            bounds = element.attrib.get("data-safe-bounds", "").replace(",", " ").split()
            try:
                if len(bounds) != 4:
                    raise ValueError("attendu : x y largeur hauteur")
                x, y, width, height = (_number(value, str(svg_path)) for value in bounds)
                if width < 0 or height < 0:
                    raise ValueError("largeur et hauteur doivent être positives")
                if x < safe[0] or y < safe[1] or x + width > safe[2] or y + height > safe[3]:
                    raise ValueError("boîte déclarée hors de la zone de sécurité")
            except (ValueError, ValidationError) as exc:
                errors.append(f"{svg_path}: <{name}> transformé : data-safe-bounds invalide ({exc})")
        for attr, value in element.attrib.items():
            attr_name = _local_name(attr).lower()
            if attr_name.startswith("on"):
                errors.append(f"{svg_path}: gestionnaire d'événement interdit ({attr_name})")
            if attr_name in {"href", "src"} and value and not value.startswith("#"):
                errors.append(f"{svg_path}: référence externe interdite ({value})")
            for target in URL_RE.findall(value):
                url = target[1].strip(" '\"")
                if not url.startswith("#"):
                    errors.append(f"{svg_path}: URL externe interdite ({url})")
        if name in {"path", "rect", "circle", "ellipse", "line", "polyline", "polygon", "text"}:
            try:
                _check_geometry(element, safe, f"{svg_path}: <{name}>")
            except (ValueError, ValidationError) as exc:
                errors.append(str(exc))
        if name == "rect" and element in list(root):
            if (element.attrib.get("x", "0"), element.attrib.get("y", "0"),
                element.attrib.get("width"), element.attrib.get("height")) == ("0", "0", "480", "480"):
                fill = element.attrib.get("fill", "#000")
                if fill not in {"none", "transparent"} and element.attrib.get("opacity") != "0":
                    errors.append(f"{svg_path}: fond opaque couvrant le viewBox; le fond doit être transparent")
    if motion_count == 0:
        errors.append(f"{svg_path}: au moins un élément doit porter la classe .atlas-motion")
    if label_count < MIN_SVG_LABELS:
        errors.append(f"{svg_path}: ajouter au moins {MIN_SVG_LABELS} libellés français visibles dans le dessin")
    if label_count > MAX_SVG_LABELS:
        errors.append(f"{svg_path}: {label_count} libellés; maximum recommandé {MAX_SVG_LABELS} pour garder une lecture mobile claire")
    for i,(label_a,bounds_a) in enumerate(label_boxes):
        for label_b,bounds_b in label_boxes[i+1:]:
            if _overlap(bounds_a,bounds_b,LABEL_CLEARANCE):
                errors.append(f"{svg_path}: collision entre libellés {label_a!r} et {label_b!r}")
        for shape,bounds_shape in shape_boxes:
            if _overlap(bounds_a,bounds_shape):
                errors.append(f"{svg_path}: le libellé {label_a!r} chevauche un élément {shape}")
    for match in URL_RE.findall(style_text):
        url = match[1].strip(" '\"")
        if not url.startswith("#"):
            errors.append(f"{svg_path}: URL CSS externe interdite ({url})")
    if re.search(r"@import|https?:|data:|file:", style_text, re.IGNORECASE):
        errors.append(f"{svg_path}: import ou ressource externe dans le CSS")
    return errors


def _load_json(path: Path) -> Any:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ValidationError(f"JSON illisible ou invalide {path}: {exc}") from exc


def normalize_trigger(text: str) -> str:
    return " ".join(unicodedata.normalize("NFKC", text).casefold().split())


def _fold_forbidden_term(text: str) -> str:
    decomposed = unicodedata.normalize("NFKD", text.casefold())
    return "".join(char for char in decomposed if not unicodedata.combining(char))


def _composition_signature(svg_path: Path) -> tuple[set[tuple[int, int]], tuple[int, ...]]:
    """Build a coarse geometry-only signature, excluding labels and the shared display plinth."""
    root = ET.parse(svg_path).getroot()
    occupied: set[tuple[int, int]] = set()
    horizontal_profile = [0] * COMPOSITION_GRID_COLUMNS
    view_x, view_y, view_width, view_height = VIEWBOX
    cell_width = view_width / COMPOSITION_GRID_COLUMNS
    cell_height = view_height / COMPOSITION_GRID_ROWS
    for element in root.iter():
        name = _local_name(element.tag)
        if name in {"svg", "text", "title", "desc", "style", "defs", "ellipse"}:
            continue
        try:
            bounds = _shape_bounds(element, str(svg_path))
        except (ValidationError, ValueError):
            continue
        if bounds is None:
            continue
        x0, y0, x1, y1 = bounds
        width, height = x1 - x0, y1 - y0
        if width <= 0 or height <= 0 or width * height < 24 or max(width, height) < 7:
            continue
        # Every current illustration uses a long, thin base/plinth near the bottom;
        # it is stage furniture, not the subject's composition.
        if y0 >= 205 and width >= 180 and height <= 35:
            continue
        left = max(0, min(COMPOSITION_GRID_COLUMNS - 1, int((x0 - view_x) / cell_width)))
        right = max(0, min(COMPOSITION_GRID_COLUMNS - 1, int((x1 - view_x) / cell_width)))
        top = max(0, min(COMPOSITION_GRID_ROWS - 1, int((y0 - view_y) / cell_height)))
        bottom = max(0, min(COMPOSITION_GRID_ROWS - 1, int((y1 - view_y) / cell_height)))
        for row in range(top, bottom + 1):
            for column in range(left, right + 1):
                occupied.add((column, row))
        horizontal_profile[left] += 1
    return occupied, tuple(horizontal_profile)


def find_similar_compositions(
    records: list[dict[str, Any]], threshold: float = COMPOSITION_SIMILARITY_WARNING_THRESHOLD
) -> list[dict[str, Any]]:
    """Return blocking geometry-signature collisions for collection-wide review.

    The score is a calibrated structural heuristic, not semantic image recognition;
    it complements manual review but cannot prove that a low-scoring pair is distinct.
    """
    signatures: list[tuple[str, Path, set[tuple[int, int]], tuple[int, ...]]] = []
    for item in records:
        try:
            cells, profile = _composition_signature(item["svg_path"])
        except (OSError, ET.ParseError):
            continue
        signatures.append((item["metadata"].get("id", ""), item["svg_path"], cells, profile))

    findings: list[dict[str, Any]] = []
    for index, first in enumerate(signatures):
        for second in signatures[index + 1:]:
            union = first[2] | second[2]
            if not union:
                continue
            jaccard = len(first[2] & second[2]) / len(union)
            dot = sum(a * b for a, b in zip(first[3], second[3]))
            norm_a = math.sqrt(sum(value * value for value in first[3]))
            norm_b = math.sqrt(sum(value * value for value in second[3]))
            cosine = dot / (norm_a * norm_b) if norm_a and norm_b else 0.0
            score = 0.75 * jaccard + 0.25 * cosine
            if score >= threshold:
                findings.append({
                    "first_id": first[0],
                    "first_path": first[1],
                    "second_id": second[0],
                    "second_path": second[1],
                    "score": score,
                })
    return sorted(findings, key=lambda finding: finding["score"], reverse=True)


def validate_domain(domain_dir: Path) -> tuple[list[str], list[dict[str, Any]]]:
    errors: list[str] = []
    validated: list[dict[str, Any]] = []
    manifest_path = domain_dir / "manifest.json"
    try:
        manifest = _load_json(manifest_path)
    except ValidationError as exc:
        return [str(exc)], []
    required = {"domain_id", "version", "holograms"}
    if not required.issubset(manifest):
        return [f"{manifest_path}: champs requis manquants: {sorted(required - set(manifest))}"], []
    if not isinstance(manifest["holograms"], list):
        return [f"{manifest_path}: holograms doit être une liste"], []
    if not re.fullmatch(r"\d+\.\d+\.\d+", str(manifest["version"])):
        errors.append(f"{manifest_path}: version attendue au format MAJEUR.MINEUR.CORRECTIF")
    seen_assets: set[str] = set()
    for entry in manifest["holograms"]:
        if not isinstance(entry, dict) or not {"metadata", "svg"}.issubset(entry):
            errors.append(f"{manifest_path}: chaque hologramme doit référencer metadata et svg")
            continue
        try:
            metadata_rel = _safe_path(entry["metadata"])
            svg_rel = _safe_path(entry["svg"])
        except (TypeError, ValidationError) as exc:
            errors.append(f"{manifest_path}: {exc}")
            continue
        if str(metadata_rel) in seen_assets or str(svg_rel) in seen_assets:
            errors.append(f"{manifest_path}: référence de fichier répétée")
        seen_assets.update((str(metadata_rel), str(svg_rel)))
        metadata_path = domain_dir.joinpath(*metadata_rel.parts)
        svg_path = domain_dir.joinpath(*svg_rel.parts)
        try:
            meta = _load_json(metadata_path)
        except ValidationError as exc:
            errors.append(str(exc))
            continue
        fields = {"id", "title_fr", "domain_id", "description_fr", "triggers", "svg", "animation_description_fr"}
        if not isinstance(meta, dict) or not fields.issubset(meta):
            errors.append(f"{metadata_path}: champs requis: {sorted(fields)}")
            continue
        if meta["domain_id"] != manifest["domain_id"]:
            errors.append(f"{metadata_path}: domain_id différent du manifeste")
        if meta["svg"] != str(svg_rel):
            errors.append(f"{metadata_path}: svg doit correspondre à {svg_rel}")
        valid_entry = True
        for field in ("id", "title_fr", "description_fr", "animation_description_fr"):
            if not isinstance(meta[field], str) or not meta[field].strip():
                errors.append(f"{metadata_path}: {field} doit être une chaîne non vide")
                valid_entry = False
        animation_description = meta.get("animation_description_fr", "")
        if isinstance(animation_description, str) and animation_description.strip():
            endings = re.findall(r"[.!?](?:\s|$)", animation_description.strip())
            if len(endings) != 1 or not animation_description.strip().endswith((".", "!", "?")):
                errors.append(f"{metadata_path}: animation_description_fr doit être une phrase unique")
                valid_entry = False
        if isinstance(meta.get("id"), str) and not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", meta["id"]):
            errors.append(f"{metadata_path}: id doit utiliser des minuscules, chiffres et tirets")
            valid_entry = False
        if not isinstance(meta["triggers"], list) or not meta["triggers"] or any(not isinstance(t, str) or not t.strip() for t in meta["triggers"]):
            errors.append(f"{metadata_path}: triggers doit contenir des expressions non vides")
            valid_entry = False
        elif all(isinstance(trigger, str) for trigger in meta["triggers"]):
            for trigger in meta["triggers"]:
                folded = _fold_forbidden_term(trigger)
                for forbidden in FORBIDDEN_TRIGGER_TERMS:
                    if re.search(rf"(?<!\w){re.escape(_fold_forbidden_term(forbidden))}(?!\w)", folded):
                        errors.append(f"{metadata_path}: terme de projet interdit dans un déclencheur: {forbidden!r} ({trigger!r})")
                        valid_entry = False
        if not valid_entry:
            continue
        subject_match = re.match(r"cpu-(\d+)-", meta["id"])
        reviewed_legacy = bool(subject_match and int(subject_match.group(1)) in ISOMETRIC_REVIEWED_LEGACY_NUMBERS)
        if meta["id"] in ISOMETRIC_REQUIRED_IDS or (subject_match and not reviewed_legacy):
            try:
                svg_root = ET.parse(svg_path).getroot()
                if svg_root.attrib.get("data-isometric-scene") != "true":
                    errors.append(f"{svg_path}: ce sujet prioritaire doit déclarer et contrôler sa scène isométrique")
            except (OSError, ET.ParseError):
                pass  # validate_svg reports the underlying unreadable/invalid SVG.
        errors.extend(validate_svg(svg_path))
        validated.append({"manifest": manifest, "metadata": meta, "metadata_path": metadata_path, "svg_path": svg_path, "domain_dir": domain_dir})
    return errors, validated


def _is_pending_isometric_marker_error(error: str) -> bool:
    marker_message = ": ce sujet prioritaire doit déclarer et contrôler sa scène isométrique"
    if marker_message not in error:
        return False
    svg_path = error.split(marker_message, 1)[0]
    return Path(svg_path).stem in AUDIT_PENDING_ISOMETRIC_IDS


def validate_tree(domains_dir: Path, *, allow_pending_isometric: bool = False) -> tuple[list[str], list[dict[str, Any]]]:
    errors: list[str] = []
    records: list[dict[str, Any]] = []
    manifests = sorted(domains_dir.glob("*/manifest.json")) if domains_dir.exists() else []
    for path in manifests:
        domain_errors, domain_records = validate_domain(path.parent)
        errors.extend(domain_errors)
        records.extend(domain_records)
    ids: dict[str, str] = {}
    subject_numbers: dict[str, str] = {}
    animation_descriptions: dict[str, str] = {}
    triggers: dict[str, str] = {}
    for item in records:
        meta = item["metadata"]
        ident = meta.get("id", "")
        path = str(item["metadata_path"])
        if ident in ids:
            errors.append(f"ID d'hologramme dupliqué {ident!r} ({ids[ident]} et {path})")
        ids[ident] = path
        subject_match = re.match(r"cpu-(\d+)-", ident) if isinstance(ident, str) else None
        if subject_match:
            subject_number = subject_match.group(1)
            if subject_number in subject_numbers:
                errors.append(f"Sujet CPU-{subject_number} en doublon ({subject_numbers[subject_number]} et {path})")
            subject_numbers[subject_number] = path
        animation = meta.get("animation_description_fr", "")
        if isinstance(animation, str) and animation.strip():
            animation_key = normalize_trigger(animation)
            if animation_key in animation_descriptions:
                errors.append(f"Description d'animation partagée ({animation_descriptions[animation_key]} et {path})")
            else:
                animation_descriptions[animation_key] = path
        for trigger in meta.get("triggers", []) if isinstance(meta.get("triggers", []), list) else []:
            key = normalize_trigger(trigger)
            if key in triggers:
                errors.append(f"Déclencheur en collision {trigger!r} ({triggers[key]} et {path})")
            else:
                triggers[key] = path
    for finding in find_similar_compositions(records):
        errors.append(
            f"Composition trop similaire ({finding['score']:.3f} >= {COMPOSITION_SIMILARITY_WARNING_THRESHOLD:.2f}): "
            f"{finding['first_id']} ({finding['first_path']}) / {finding['second_id']} ({finding['second_path']})"
        )
    if allow_pending_isometric:
        errors = [error for error in errors if not _is_pending_isometric_marker_error(error)]
    return errors, records


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--domains", type=Path, default=Path(__file__).resolve().parents[1] / "domains")
    parser.add_argument("--allow-pending-isometric", action="store_true", help="transition temporaire : tolérer uniquement l’absence de balisage sur la liste de reprises approuvée")
    args = parser.parse_args()
    errors, records = validate_tree(args.domains, allow_pending_isometric=args.allow_pending_isometric)
    if errors:
        print("ÉCHEC — contrôles Atlas :", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1
    pending_count = sum(
        1 for item in records
        if args.allow_pending_isometric
        and item["metadata"].get("id") in AUDIT_PENDING_ISOMETRIC_IDS
        and ET.parse(item["svg_path"]).getroot().attrib.get("data-isometric-scene") != "true"
    )
    suffix = f" ({pending_count} reprise(s) isométrique(s) explicitement en attente)" if pending_count else ""
    print(f"OK — {len(records)} hologramme(s) contrôlé(s) dans {len(list(args.domains.glob('*/manifest.json')))} domaine(s){suffix}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
