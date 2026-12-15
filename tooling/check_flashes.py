#!/usr/bin/env python3
"""Block SVG animations that can flash more than three times per second.

This is a conservative source-level WCAG 2.3.1 guard: it detects repeated
changes to visual intensity/color properties. It cannot replace pixel-area and
luminance analysis of the final rendered animation.
"""
from __future__ import annotations

import argparse
import math
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

MAX_FLASHES_PER_SECOND = 3.0
FLASH_PERIOD_SECONDS = 1.0 / MAX_FLASHES_PER_SECOND
FLASH_PROPERTIES = {
    "opacity", "fill", "stroke", "color", "visibility", "display",
    "filter", "flood-color", "stop-color", "background-color",
}
TIME_RE = re.compile(r"^(\d+(?:\.\d+)?)(ms|s)$", re.IGNORECASE)
KEYFRAMES_RE = re.compile(r"@(?:-webkit-)?keyframes\s+([\w-]+)\s*\{", re.IGNORECASE)
RULE_RE = re.compile(r"([^{}]+)\{([^{}]*)\}")
DECL_RE = re.compile(r"([\w-]+)\s*:\s*([^;]+)")


def _duration_seconds(value: str) -> float | None:
    match = TIME_RE.fullmatch(value.strip())
    if not match:
        return None
    amount = float(match.group(1))
    return amount / 1000.0 if match.group(2).lower() == "ms" else amount


def _blocks(text: str, pattern: re.Pattern[str]) -> list[tuple[re.Match[str], str, int, int]]:
    """Return regex match, body, and full span for balanced CSS blocks."""
    found = []
    for match in pattern.finditer(text):
        opening = match.end() - 1
        depth = 0
        quote: str | None = None
        escaped = False
        closing = None
        for index in range(opening, len(text)):
            char = text[index]
            if quote:
                if escaped:
                    escaped = False
                elif char == "\\":
                    escaped = True
                elif char == quote:
                    quote = None
                continue
            if char in {'"', "'"}:
                quote = char
            elif char == "{":
                depth += 1
            elif char == "}":
                depth -= 1
                if depth == 0:
                    closing = index
                    break
        if closing is not None:
            found.append((match, text[opening + 1:closing], match.start(), closing + 1))
    return found


def _keyframe_flash_properties(body: str) -> set[str]:
    properties: dict[str, set[str]] = {}
    for _selector, declarations, _start, _end in _blocks(body, re.compile(r"[^{}]+\{")):
        for prop, value in DECL_RE.findall(declarations):
            prop = prop.strip().lower()
            if prop in FLASH_PROPERTIES:
                properties.setdefault(prop, set()).add(value.strip().lower())
    return {prop for prop, values in properties.items() if len(values) > 1}


def _animation_groups(declarations: dict[str, str]) -> list[tuple[str, float, float | None]]:
    """Return (name, duration, iterations); None iterations means infinite."""
    results: list[tuple[str, float, float | None]] = []
    shorthand = declarations.get("animation") or declarations.get("-webkit-animation")
    if shorthand:
        for group in shorthand.split(","):
            tokens = group.strip().split()
            durations = [_duration_seconds(token) for token in tokens]
            durations = [duration for duration in durations if duration is not None]
            if not durations:
                continue
            duration = durations[0]
            count: float | None = 1.0
            for token in tokens:
                if token.lower() == "infinite":
                    count = None
                elif re.fullmatch(r"\d+(?:\.\d+)?", token):
                    # A bare number in animation shorthand is iteration-count.
                    count = float(token)
            for token in tokens:
                if token not in {"ease", "linear", "ease-in", "ease-out", "ease-in-out", "step-start", "step-end", "normal", "reverse", "alternate", "alternate-reverse", "none", "forwards", "backwards", "both", "running", "paused", "infinite"} and _duration_seconds(token) is None and not re.fullmatch(r"\d+(?:\.\d+)?", token):
                    results.append((token, duration, count))
                    break
    else:
        names = (declarations.get("animation-name") or declarations.get("-webkit-animation-name") or "").split(",")
        durations = (declarations.get("animation-duration") or declarations.get("-webkit-animation-duration") or "").split(",")
        counts = (declarations.get("animation-iteration-count") or declarations.get("-webkit-animation-iteration-count") or "1").split(",")
        for index, name in enumerate(names):
            duration = _duration_seconds(durations[min(index, len(durations) - 1)].strip()) if durations else None
            if not name.strip() or duration is None:
                continue
            count_value = counts[min(index, len(counts) - 1)].strip().lower()
            count = None if count_value == "infinite" else float(count_value) if re.fullmatch(r"\d+(?:\.\d+)?", count_value) else 1.0
            results.append((name.strip(), duration, count))
    return results


def _exceeds_limit(duration: float, iterations: float | None) -> bool:
    if not math.isfinite(duration) or duration <= 0:
        return False
    if iterations == 0:
        return False
    # A complete bright/dark pulse is counted as one flash. At a period below
    # 1/3 s, an infinite repeat can exceed three flashes in a one-second window.
    if iterations is None:
        return duration < FLASH_PERIOD_SECONDS - 1e-9
    if iterations <= 3:
        return False
    # Finite bursts shorter than one second are checked by their total count.
    if duration * iterations <= 1.0 + 1e-9:
        return iterations > MAX_FLASHES_PER_SECOND
    # For longer bursts, cycles are still too rapid only below the 3 Hz limit.
    return duration < FLASH_PERIOD_SECONDS - 1e-9


def _css_violations(css: str, path: Path) -> list[str]:
    keyframes: dict[str, set[str]] = {}
    blocks = _blocks(css, KEYFRAMES_RE)
    spans = []
    for match, body, start, end in blocks:
        name = match.group(1)
        keyframes[name] = _keyframe_flash_properties(body)
        spans.append((start, end))
    for start, end in reversed(spans):
        css = css[:start] + " " * (end - start) + css[end:]

    errors: list[str] = []
    for _selector, body, _start, _end in _blocks(css, re.compile(r"[^{}]+\{")):
        declarations = {prop.strip().lower(): value.strip() for prop, value in DECL_RE.findall(body)}
        for name, duration, iterations in _animation_groups(declarations):
            if name not in keyframes or not keyframes[name]:
                continue
            if _exceeds_limit(duration, iterations):
                repetitions = "infinite" if iterations is None else f"{iterations:g} répétition(s)"
                properties = ", ".join(sorted(keyframes[name]))
                errors.append(
                    f"{path}: animation CSS '{name}' ({properties}) peut dépasser "
                    f"{MAX_FLASHES_PER_SECOND:g} flashs/s : période {duration:g}s, {repetitions}"
                )
    return errors


def _smil_violations(root: ET.Element, path: Path) -> list[str]:
    errors: list[str] = []
    for element in root.iter():
        tag = element.tag.rsplit("}", 1)[-1].lower()
        if tag not in {"animate", "animatecolor", "animatetransform", "set"}:
            continue
        attribute = element.get("attributeName", "").strip().lower()
        if attribute not in FLASH_PROPERTIES:
            continue
        duration = _duration_seconds(element.get("dur", ""))
        if duration is None:
            continue
        repeat = element.get("repeatCount", "1").strip().lower()
        iterations = None if repeat == "indefinite" else float(repeat) if re.fullmatch(r"\d+(?:\.\d+)?", repeat) else 1.0
        if _exceeds_limit(duration, iterations):
            errors.append(
                f"{path}: animation SMIL '{attribute}' peut dépasser {MAX_FLASHES_PER_SECOND:g} "
                f"flashs/s : période {duration:g}s, répétitions {repeat}"
            )
    return errors


def check_file(path: Path) -> list[str]:
    try:
        root = ET.parse(path).getroot()
    except (OSError, ET.ParseError) as exc:
        return [f"{path}: SVG illisible : {exc}"]
    styles = [element.text or "" for element in root.iter() if element.tag.rsplit("}", 1)[-1].lower() == "style"]
    inline_rules = [f".__inline{{{element.get('style')}}}" for element in root.iter() if element.get("style")]
    errors: list[str] = []
    if styles or inline_rules:
        errors.extend(_css_violations("\n".join([*styles, *inline_rules]), path))
    errors.extend(_smil_violations(root, path))
    return errors


def collect_svg_paths(inputs: list[Path]) -> list[Path]:
    paths: set[Path] = set()
    for item in inputs:
        if item.is_dir():
            paths.update(path for path in item.rglob("*.svg") if path.is_file())
        elif item.suffix.lower() == ".svg" and item.is_file():
            paths.add(item)
        else:
            raise FileNotFoundError(f"SVG ou dossier absent : {item}")
    return sorted(paths)


def main() -> int:
    repo = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paths", nargs="*", type=Path, help="SVG ou dossiers à contrôler (défaut : domains)")
    args = parser.parse_args()
    try:
        paths = collect_svg_paths(args.paths or [repo / "domains"])
    except FileNotFoundError as exc:
        print(f"ÉCHEC — contrôle des flashs : {exc}", file=sys.stderr)
        return 1
    errors = [error for path in paths for error in check_file(path)]
    if errors:
        print("ÉCHEC — contrôle des flashs WCAG :", file=sys.stderr)
        print("\n".join(f"- {error}" for error in errors), file=sys.stderr)
        return 1
    print(f"OK — aucune animation visuelle > {MAX_FLASHES_PER_SECOND:g} flashs/s dans {len(paths)} SVG.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
