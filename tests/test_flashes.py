from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from tooling.check_flashes import check_file


class FlashFrequencyTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp_dir = tempfile.TemporaryDirectory(prefix="atlas-flash-test-")
        self.addCleanup(self.temp_dir.cleanup)
        self.path = Path(self.temp_dir.name) / "fixture.svg"

    def check_css(self, animation: str, keyframes: str) -> list[str]:
        self.path.write_text(
            f'<svg xmlns="http://www.w3.org/2000/svg"><style>{keyframes}.pulse{{animation:{animation}}}</style></svg>',
            encoding="utf-8",
        )
        return check_file(self.path)

    def test_rejects_infinite_opacity_flash_over_three_per_second(self) -> None:
        errors = self.check_css(
            "pulse 0.2s linear infinite",
            "@keyframes pulse{0%{opacity:0}50%{opacity:1}100%{opacity:0}}",
        )
        self.assertEqual(len(errors), 1)
        self.assertIn("3 flashs/s", errors[0])

    def test_accepts_three_flashes_per_second_boundary(self) -> None:
        errors = self.check_css(
            "pulse 0.333333333333s linear infinite",
            "@keyframes pulse{0%{opacity:0}50%{opacity:1}100%{opacity:0}}",
        )
        self.assertEqual(errors, [])

    def test_accepts_slow_opacity_pulse(self) -> None:
        errors = self.check_css(
            "pulse 1.5s ease-in-out infinite",
            "@keyframes pulse{0%{opacity:.2}50%{opacity:1}100%{opacity:.2}}",
        )
        self.assertEqual(errors, [])

    def test_ignores_fast_motion_animation_without_flash_properties(self) -> None:
        errors = self.check_css(
            "move 0.05s linear infinite",
            "@keyframes move{from{transform:translateX(0)}to{transform:translateX(10px)}}",
        )
        self.assertEqual(errors, [])

    def test_rejects_finite_burst_with_more_than_three_flashes_inside_one_second(self) -> None:
        errors = self.check_css(
            "pulse 0.2s linear 4",
            "@keyframes pulse{0%{fill:#000}50%{fill:#fff}100%{fill:#000}}",
        )
        self.assertEqual(len(errors), 1)

    def test_accepts_finite_burst_of_three_flashes(self) -> None:
        errors = self.check_css(
            "pulse 0.2s linear 3",
            "@keyframes pulse{0%{fill:#000}50%{fill:#fff}100%{fill:#000}}",
        )
        self.assertEqual(errors, [])

    def test_rejects_fast_inline_animation_using_declared_keyframes(self) -> None:
        self.path.write_text(
            '<svg xmlns="http://www.w3.org/2000/svg"><style>'
            '@keyframes pulse{0%{opacity:0}50%{opacity:1}100%{opacity:0}}'
            '</style><circle style="animation:pulse 0.1s linear infinite"/></svg>',
            encoding="utf-8",
        )
        self.assertEqual(len(check_file(self.path)), 1)

    def test_rejects_fast_repeating_smil_opacity_animation(self) -> None:
        self.path.write_text(
            '<svg xmlns="http://www.w3.org/2000/svg"><circle cx="1" cy="1" r="1">'
            '<animate attributeName="opacity" values="0;1;0" dur="200ms" repeatCount="indefinite"/>'
            '</circle></svg>',
            encoding="utf-8",
        )
        self.assertEqual(len(check_file(self.path)), 1)

    def test_reports_malformed_svg(self) -> None:
        self.path.write_text("<svg>", encoding="utf-8")
        self.assertIn("SVG illisible", check_file(self.path)[0])


if __name__ == "__main__":
    unittest.main()
