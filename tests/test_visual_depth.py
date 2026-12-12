from __future__ import annotations

import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tooling"))

from boost_visual_depth import BG, contrast_ratio, color_rgb, enhance_svg, ensure_edge_contrast  # noqa: E402


FIXTURE = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 300" data-safe-margin="8%">
<title>Volume</title><desc>Test de relief local</desc>
<defs/><style>.x{fill:#0a2731}</style>
<text x="240" y="45" font-family="Arial, Helvetica, sans-serif" font-size="16" text-anchor="middle" fill="#dfffff">Volume</text>
<g><polygon points="145,120 275,120 300,105 170,105" fill="#123440" stroke="#16404b" stroke-width=".8"/><polygon points="145,120 275,120 275,180 145,180" fill="#0b2934" stroke="#16404b" stroke-width=".8"/><polygon points="275,120 300,105 300,165 275,180" fill="#071a24" stroke="#16404b" stroke-width=".8"/></g>
</svg>'''


class VisualDepthTests(unittest.TestCase):
    def test_edge_contrast_is_raised_without_leaving_cyan_family(self) -> None:
        old = "#16404b"
        new = ensure_edge_contrast(old)
        self.assertGreaterEqual(contrast_ratio(color_rgb(new)), 3.2)
        self.assertNotEqual(old, new)

    def test_enhancement_adds_three_tone_faces_scale_and_ground_shadow(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "cpu-fixture.svg"
            path.write_text(FIXTURE, encoding="utf-8")
            stats = enhance_svg(path)
            root = ET.parse(path).getroot()
            self.assertEqual(root.get("data-depth-pass"), "1")
            self.assertGreaterEqual(stats["gradients"], 3)
            gradients = [e for e in root.iter() if e.tag.endswith("linearGradient") and e.get("data-volume-tone-count") == "3"]
            self.assertTrue(all(sum(stop.tag.endswith("stop") for stop in gradient) == 3 for gradient in gradients))
            self.assertTrue(any("depth-ground-shadow" in e.get("class", "") for e in root.iter()))
            self.assertTrue(any("depth-scene" in e.get("class", "") for e in root.iter()))
            text = next(e for e in root.iter() if e.tag.endswith("text"))
            self.assertGreaterEqual(float(text.get("font-size")), 18)
            with self.assertRaises(ValueError):
                enhance_svg(path)


if __name__ == "__main__":
    unittest.main()
