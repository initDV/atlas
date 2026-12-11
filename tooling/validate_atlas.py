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
MIN_SVG_LABELS = 3
MAX_SVG_LABELS = 8
LABEL_CLEARANCE = 1.5
VIEWBOX = (0.0, 0.0, 480.0, 300.0)
SAFE_MARGIN_PERCENT = 8.0
SVG_NS = "http://www.w3.org/2000/svg"
SVG_TAG = f"{{{SVG_NS}}}svg"
FORBIDDEN_TAGS = {"script", "foreignObject", "image", "feImage", "audio", "video", "iframe", "textPath", "use"}
SAFE_FONT_FAMILIES = {"Arial, Helvetica, sans-serif", "Arial, sans-serif", "sans-serif"}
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
                label_boxes.append((label_text,_label_bounds(element,str(svg_path))))
            except (ValueError,ValidationError):
                pass
        elif name in {"path","rect","circle","ellipse","line","polyline","polygon"}:
            opacity=_number(element.attrib.get("opacity","1"),str(svg_path))
            if opacity > 0:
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
        fields = {"id", "title_fr", "domain_id", "description_fr", "triggers", "svg"}
        if not isinstance(meta, dict) or not fields.issubset(meta):
            errors.append(f"{metadata_path}: champs requis: {sorted(fields)}")
            continue
        if meta["domain_id"] != manifest["domain_id"]:
            errors.append(f"{metadata_path}: domain_id différent du manifeste")
        if meta["svg"] != str(svg_rel):
            errors.append(f"{metadata_path}: svg doit correspondre à {svg_rel}")
        valid_entry = True
        for field in ("id", "title_fr", "description_fr"):
            if not isinstance(meta[field], str) or not meta[field].strip():
                errors.append(f"{metadata_path}: {field} doit être une chaîne non vide")
                valid_entry = False
        if isinstance(meta.get("id"), str) and not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", meta["id"]):
            errors.append(f"{metadata_path}: id doit utiliser des minuscules, chiffres et tirets")
            valid_entry = False
        if not isinstance(meta["triggers"], list) or not meta["triggers"] or any(not isinstance(t, str) or not t.strip() for t in meta["triggers"]):
            errors.append(f"{metadata_path}: triggers doit contenir des expressions non vides")
            valid_entry = False
        if not valid_entry:
            continue
        errors.extend(validate_svg(svg_path))
        validated.append({"manifest": manifest, "metadata": meta, "metadata_path": metadata_path, "svg_path": svg_path, "domain_dir": domain_dir})
    return errors, validated


def validate_tree(domains_dir: Path) -> tuple[list[str], list[dict[str, Any]]]:
    errors: list[str] = []
    records: list[dict[str, Any]] = []
    manifests = sorted(domains_dir.glob("*/manifest.json")) if domains_dir.exists() else []
    for path in manifests:
        domain_errors, domain_records = validate_domain(path.parent)
        errors.extend(domain_errors)
        records.extend(domain_records)
    ids: dict[str, str] = {}
    triggers: dict[str, str] = {}
    for item in records:
        meta = item["metadata"]
        ident = meta.get("id", "")
        if ident in ids:
            errors.append(f"ID d'hologramme dupliqué {ident!r} ({ids[ident]} et {item['metadata_path']})")
        ids[ident] = str(item["metadata_path"])
        for trigger in meta.get("triggers", []) if isinstance(meta.get("triggers", []), list) else []:
            key = normalize_trigger(trigger)
            if key in triggers:
                errors.append(f"Déclencheur en collision {trigger!r} ({triggers[key]} et {item['metadata_path']})")
            else:
                triggers[key] = str(item["metadata_path"])
    return errors, records


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--domains", type=Path, default=Path(__file__).resolve().parents[1] / "domains")
    args = parser.parse_args()
    errors, records = validate_tree(args.domains)
    if errors:
        print("ÉCHEC — contrôles Atlas :", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1
    print(f"OK — {len(records)} hologramme(s) contrôlé(s) dans {len(list(args.domains.glob('*/manifest.json')))} domaine(s).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
