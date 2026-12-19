from __future__ import annotations

import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tooling"))

from add_domain_atmosphere import DOMAINS, update_svg  # noqa: E402


FIXTURE = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 300">
<defs><linearGradient id="base" /></defs>
<g><rect x="100" y="100" width="40" height="40" fill="#44aacc" /></g>
</svg>'''


class DomainAtmosphereTests(unittest.TestCase):
    def test_all_ten_domains_have_distinct_visual_tokens(self) -> None:
        self.assertEqual(len(DOMAINS), 10)
        self.assertEqual(len(set(DOMAINS.values())), 10)

    def test_pass_is_transparent_safe_and_idempotent(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "fixture.svg"
            path.write_text(FIXTURE, encoding="utf-8")
            self.assertTrue(update_svg(path, *DOMAINS["007-histoire"]))
            rendered = path.read_text(encoding="utf-8")
            self.assertIn('data-domain-atmosphere="1"', rendered)
            self.assertIn('stop-opacity=".025"', rendered)
            self.assertIn('pointer-events="none"', rendered)
            root = ET.parse(path).getroot()
            ns = "{http://www.w3.org/2000/svg}"
            children = list(root)
            defs = next(node for node in children if node.tag == ns + "defs")
            aura = next(node for node in children if node.get("class") == "atlas-domain-aura")
            art = next(node for node in children if node.tag == ns + "g")
            self.assertLess(children.index(defs), children.index(aura))
            self.assertLess(children.index(aura), children.index(art))
            self.assertFalse(update_svg(path, *DOMAINS["007-histoire"]))
            self.assertEqual(path.read_text(encoding="utf-8"), rendered)


if __name__ == "__main__":
    unittest.main()
