from __future__ import annotations

import hashlib
import json
import sys
import tempfile
import unittest
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path
from unittest.mock import patch

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tooling"))

from build_domain_catalogs import build_catalogs  # noqa: E402
from build_domain_assets import validate_catalog  # noqa: E402
from build_gallery import build_gallery  # noqa: E402
from build_split_galleries import DOMAINS, build_split_galleries  # noqa: E402
from build_packs import build_packs  # noqa: E402
import generate_domain_003 as generate_info_domain  # noqa: E402
from check_versioned_pack_svgs import assert_version_bump_changes_svgs  # noqa: E402
from optimize_thumbnails import optimize_directory  # noqa: E402
from validate_atlas import AUDIT_PENDING_ISOMETRIC_IDS, MAX_SVG_BYTES, find_similar_compositions, validate_svg, validate_tree  # noqa: E402


SVG_TEMPLATE = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 300" preserveAspectRatio="xMidYMid meet" data-safe-margin="8%">
<title>Fixture de test</title><desc>Fichier temporaire pour tester les outils, pas un dessin de production.</desc>
<text x="90" y="60" font-family="Arial, Helvetica, sans-serif" font-size="16" font-weight="700" text-anchor="middle">CPU</text>
<text x="190" y="60" font-family="Arial, Helvetica, sans-serif" font-size="16" font-weight="700" text-anchor="middle">RAM</text>
<text x="290" y="60" font-family="Arial, Helvetica, sans-serif" font-size="16" font-weight="700" text-anchor="middle">ALU</text>
<text x="390" y="60" font-family="Arial, Helvetica, sans-serif" font-size="16" font-weight="700" text-anchor="middle">Cache</text>
<style>
@keyframes flow { from { opacity: .5; } to { opacity: 1; } }
.atlas-motion { animation: flow 3s linear infinite; }
.atlas-motion-off .atlas-motion { animation: none !important; }
</style>
<path d="M 90 80 L 390 80 L 390 220 L 90 220 Z" fill="none" stroke="#55e6e8" stroke-width="3"/>
<path class="atlas-motion" d="M 110 240 L 240 180 L 370 240" fill="none" stroke="#ffbf69" stroke-width="4"/>
</svg>'''


class AtlasToolingTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.domains = self.root / "domains"
        self.domain = self.domains / "001-processeur"
        (self.domain / "holograms").mkdir(parents=True)
        self.ids = ["fixture-cpu", "fixture-cache", "fixture-bus"]
        self.triggers = [["fixture cpu"], ["fixture cache"], ["fixture bus"]]
        entries = []
        for index, ident in enumerate(self.ids, start=1):
            svg_rel = f"holograms/{ident}.svg"
            meta_rel = f"holograms/{ident}.json"
            svg = SVG_TEMPLATE
            if index == 2:
                svg = svg.replace("M 90 80 L 390 80 L 390 220 L 90 220 Z", "M 70 85 L 180 85 L 180 205 L 70 205 Z", 1)
                svg = svg.replace("M 110 240 L 240 180 L 370 240", "M 70 235 L 125 180 L 180 235", 1)
            elif index == 3:
                svg = svg.replace("M 90 80 L 390 80 L 390 220 L 90 220 Z", "M 300 90 L 420 90 L 420 205 L 300 205 Z", 1)
                svg = svg.replace("M 110 240 L 240 180 L 370 240", "M 300 235 L 360 180 L 420 235", 1)
            (self.domain / svg_rel).write_text(svg, encoding="utf-8")
            metadata = {
                "id": ident,
                "title_fr": f"Fixture {index}",
                "domain_id": "processor",
                "description_fr": "Élément de test temporaire; ce n'est pas un hologramme de production.",
                "animation_description_fr": f"Le symbole {index} se déplace pour illustrer son effet unique.",
                "triggers": self.triggers[index - 1],
                "svg": svg_rel,
            }
            (self.domain / meta_rel).write_text(json.dumps(metadata, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            entries.append({"metadata": meta_rel, "svg": svg_rel})
        manifest = {"domain_id": "processor", "version": "0.1.0", "holograms": entries}
        (self.domain / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
        catalog_dir = self.root / "catalog"
        catalog_dir.mkdir()
        published_domains = {
            "schema_version": 1,
            "domains": [{
                "domain_id": "processor",
                "slug": "001-processeur",
                "title_fr": "Processeur",
                "manifest": "../domains/001-processeur/manifest.json",
                "version": "0.1.0",
                "hologram_count": len(entries),
            }],
        }
        (catalog_dir / "domains.json").write_text(json.dumps(published_domains, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def test_thumbnail_optimizer_keeps_alpha_dimensions_and_uses_small_palette_png(self) -> None:
        directory = self.root / "thumbnails"
        directory.mkdir()
        path = directory / "fixture.png"
        image = Image.new("RGBA", (240, 150), (0, 0, 0, 0))
        for x in range(20, 220):
            color = (x % 255, (x * 3) % 255, (x * 7) % 255, 255)
            for y in range(40, 110):
                image.putpixel((x, y), color)
        image.save(path, compress_level=0)
        before, after = optimize_directory(directory)
        self.assertLess(after, before)
        first_bytes = path.read_bytes()
        _, second_size = optimize_directory(directory)
        self.assertEqual(path.read_bytes(), first_bytes)
        self.assertEqual(second_size, after)
        with Image.open(path) as optimized:
            self.assertEqual(optimized.format, "PNG")
            self.assertIn(optimized.mode, {"P", "RGBA"})
            self.assertEqual(optimized.size, (240, 150))
            if optimized.mode == "P":
                self.assertIn("transparency", optimized.info)
            self.assertEqual(optimized.convert("RGBA").getchannel("A").getextrema()[0], 0)

    def test_version_bump_is_rejected_when_all_pack_svg_hashes_are_identical(self) -> None:
        old = {"version": "0.7.0", "holograms": [{"svg": "one.svg"}, {"svg": "two.svg"}]}
        new = {"version": "0.7.1", "holograms": [{"svg": "renamed.svg"}, {"svg": "two.svg"}]}
        old_svgs = {"one.svg": b"same drawing A", "two.svg": b"same drawing B"}
        new_svgs = {"renamed.svg": b"same drawing A", "two.svg": b"same drawing B"}
        with self.assertRaisesRegex(ValueError, "neither the complete multiset of SVG nor metadata SHA-256 hashes changed"):
            assert_version_bump_changes_svgs("001-processeur", old, new, old_svgs.__getitem__, new_svgs.__getitem__)

    def test_metadata_only_version_bump_is_allowed(self) -> None:
        old = {"version": "0.1.0", "holograms": [{"metadata": "one.json", "svg": "one.svg"}]}
        new = {"version": "0.2.0", "holograms": [{"metadata": "one.json", "svg": "one.svg"}]}
        self.assertTrue(assert_version_bump_changes_svgs(
            "002-electronique", old, new, lambda _: b"same drawing",
            lambda _: b"same drawing", lambda _: b"old description", lambda _: b"new description",
        ))

    def test_version_bump_passes_when_svg_artwork_changes(self) -> None:
        old = {"version": "0.7.1", "holograms": [{"svg": "one.svg"}]}
        new = {"version": "0.7.2", "holograms": [{"svg": "one.svg"}]}
        self.assertTrue(assert_version_bump_changes_svgs("001-processeur", old, new, lambda _: b"before", lambda _: b"after"))

    def test_published_hologram_catalogs_are_svg_free_and_match_metadata(self) -> None:
        generated = build_catalogs(ROOT)
        self.assertIn("001-processeur-catalog.json", generated)
        self.assertIn("003-informatique-catalog.json", generated)
        info_path = ROOT / "catalog" / "003-informatique-catalog.json"
        self.assertEqual(info_path.read_bytes(), generated[info_path.name])
        info_catalog = json.loads(info_path.read_text(encoding="utf-8"))
        self.assertEqual(info_catalog["domain_id"], "computer-science")
        self.assertEqual(len(info_catalog["holograms"]), 100)
        self.assertTrue(all(item["id"].startswith("info-") for item in info_catalog["holograms"]))
        stored_path = ROOT / "catalog" / "001-processeur-catalog.json"
        self.assertEqual(stored_path.read_bytes(), generated[stored_path.name])
        catalog = json.loads(stored_path.read_text(encoding="utf-8"))
        self.assertEqual(catalog["schema_version"], 1)
        self.assertEqual(catalog["domain_id"], "processor")
        self.assertEqual(len(catalog["holograms"]), 100)
        self.assertEqual(catalog["holograms"][0], {
            "id": "cpu-001-system-overview",
            "title_fr": "Les composants d’un ordinateur",
            "thumb": "cpu-001-system-overview.png",
            "weight": 1,
        })
        self.assertEqual(catalog["schema_version"], 1)
        self.assertTrue(all(set(item) == {"id", "title_fr", "thumb", "weight"} for item in catalog["holograms"]))
        self.assertTrue(all(item["weight"] == 1 for item in catalog["holograms"]))

    def test_catalog_weight_is_optional_for_schema_version_one_consumers(self) -> None:
        payload = {
            "schema_version": 1,
            "domain_id": "legacy",
            "holograms": [{"id": "legacy-001", "title_fr": "Ancien", "thumb": "legacy-001.png"}],
        }
        encoded = json.dumps(payload).encode("utf-8")
        path = self.root / "legacy-catalog.json"
        path.write_bytes(encoded)
        self.assertEqual(validate_catalog("legacy", path, encoded), payload)

    def test_catalog_weight_must_be_a_positive_finite_number(self) -> None:
        path = self.root / "weighted-catalog.json"
        for weight in (0, -1, True, "1", float("inf")):
            with self.subTest(weight=weight):
                payload = {
                    "schema_version": 1,
                    "domain_id": "weighted",
                    "holograms": [{"id": "weighted-001", "title_fr": "Pondéré", "thumb": "weighted-001.png", "weight": weight}],
                }
                encoded = json.dumps(payload).encode("utf-8")
                path.write_bytes(encoded)
                with self.assertRaisesRegex(ValueError, "weight doit être un nombre fini strictement positif"):
                    validate_catalog("weighted", path, encoded)

    def test_informatique_visual_cues_are_topic_specific_and_visible(self) -> None:
        self.assertEqual(len(generate_info_domain.VISUAL_EXAMPLES), 100)
        self.assertEqual(len(generate_info_domain.VISUAL_CUES), 100)
        self.assertEqual(len(set(generate_info_domain.VISUAL_CUES)), 100)
        manifest = json.loads((ROOT / "domains/003-informatique/manifest.json").read_text(encoding="utf-8"))
        self.assertEqual(len(manifest["holograms"]), 100)
        for index, item in enumerate(manifest["holograms"]):
            svg_path = ROOT / "domains/003-informatique" / item["svg"]
            svg_root = ET.parse(svg_path).getroot()
            visible_labels = [node.text or "" for node in svg_root.iter() if node.tag.endswith("}text")]
            self.assertIn(generate_info_domain.VISUAL_CUES[index], visible_labels, svg_path.name)
            report = ROOT / "docs/reports" / f"DOMAIN-3-RESEARCH-BATCH-{index // 10 + 1:02d}.md"
            self.assertIn(generate_info_domain.VISUAL_EXAMPLES[index], report.read_text(encoding="utf-8"), svg_path.name)

    def test_published_domain_icons_are_small_single_color_strokes(self) -> None:
        catalog = json.loads((ROOT / "catalog" / "domains.json").read_text(encoding="utf-8"))
        for domain in catalog["domains"]:
            icon_path = ROOT / "domains" / domain["slug"] / "icon.svg"
            self.assertLess(icon_path.stat().st_size, 2048)
            root = ET.parse(icon_path).getroot()
            self.assertEqual(root.get("viewBox"), "0 0 24 24")
            strokes = {element.get("stroke") for element in root.iter() if element.get("stroke")}
            fills = {element.get("fill") for element in root.iter() if element.get("fill")}
            self.assertEqual(strokes, {"#000000"})
            self.assertEqual(fills, {"none"})
            self.assertFalse(any(element.tag.endswith("}style") or "style" in element.attrib for element in root.iter()))
            self.assertFalse(any(element.tag.rsplit("}", 1)[-1].lower().startswith("animate") for element in root.iter()))
            self.assertFalse(any(name.endswith("}href") or name == "href" for element in root.iter() for name in element.attrib))

    def test_three_temporary_svg_records_pass_validation(self) -> None:
        errors, records = validate_tree(self.domains)
        self.assertEqual(errors, [])
        self.assertEqual(len(records), 3)
        self.assertTrue(all(item["svg_path"].stat().st_size < MAX_SVG_BYTES for item in records))

    def test_rejects_fixed_root_size_external_resource_and_unsafe_geometry(self) -> None:
        svg_path = self.domain / "holograms" / f"{self.ids[0]}.svg"
        original = svg_path.read_text(encoding="utf-8")
        svg_path.write_text(original.replace('viewBox="0 0 480 300"', 'width="480" viewBox="0 0 480 300"', 1), encoding="utf-8")
        self.assertTrue(any("width/height" in error for error in validate_svg(svg_path)))
        svg_path.write_text(original.replace('data-safe-margin="8%"', 'data-safe-margin="8%" href="https://example.invalid/x.svg"', 1), encoding="utf-8")
        self.assertTrue(any("référence externe" in error for error in validate_svg(svg_path)))
        svg_path.write_text(original.replace("M 90 80", "M 20 80", 1), encoding="utf-8")
        self.assertTrue(any("zone centrale de sécurité" in error for error in validate_svg(svg_path)))
        svg_path.write_text(original.replace(".atlas-motion { animation: flow 3s linear infinite; }", ".atlas-motion { animation: none; }"), encoding="utf-8")
        self.assertTrue(any("active par défaut" in error for error in validate_svg(svg_path)))
        svg_path.write_text(original.replace("@keyframes flow", "@media (prefers-reduced-motion: reduce) { .atlas-motion { animation: none; } } @keyframes flow"), encoding="utf-8")
        self.assertTrue(any("préférence système" in error for error in validate_svg(svg_path)))

    def test_render_complexity_budget_caps_blurs_gradients_animation_and_filter_region(self) -> None:
        svg_path = self.domain / "holograms" / f"{self.ids[0]}.svg"
        original = svg_path.read_text(encoding="utf-8")
        within_budget = original.replace(
            "</svg>",
            '<defs><filter id="local" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="2.4"/></filter></defs></svg>',
            1,
        )
        svg_path.write_text(within_budget, encoding="utf-8")
        self.assertEqual(validate_svg(svg_path), [])

        excessive_filters = within_budget.replace(
            "</defs>", '<filter id="second"/><filter id="third"/></defs>', 1
        )
        svg_path.write_text(excessive_filters, encoding="utf-8")
        self.assertTrue(any("3 filtres; maximum de complexité 2" in error for error in validate_svg(svg_path)))

        excessive_blurs = within_budget.replace(
            "</filter>", '<feGaussianBlur stdDeviation="2.5"/><feGaussianBlur stdDeviation="1"/></filter>', 1
        )
        svg_path.write_text(excessive_blurs, encoding="utf-8")
        errors = validate_svg(svg_path)
        self.assertTrue(any("flous gaussiens; maximum 2" in error for error in errors))
        self.assertTrue(any("rayon de flou 2.5" in error for error in errors))

        broad_filter = within_budget.replace('x="-20%"', 'x="-80%"', 1)
        svg_path.write_text(broad_filter, encoding="utf-8")
        self.assertTrue(any("zone de filtre trop large" in error for error in validate_svg(svg_path)))
        user_space_filter = within_budget.replace('<filter id="local"', '<filter filterUnits="userSpaceOnUse" id="local"', 1)
        svg_path.write_text(user_space_filter, encoding="utf-8")
        self.assertTrue(any("bornés à l'objet" in error for error in validate_svg(svg_path)))

        too_many_gradients = original.replace(
            "</svg>", "<defs>" + "".join(f'<linearGradient id="g{i}"/>' for i in range(33)) + "</defs></svg>", 1
        )
        svg_path.write_text(too_many_gradients, encoding="utf-8")
        self.assertTrue(any("33 dégradés; maximum de complexité 32" in error for error in validate_svg(svg_path)))
        too_many_animated = original.replace(
            "</svg>", "".join('<path class="atlas-motion" d="M 90 80 L 100 80"/>' for _ in range(14)) + "</svg>", 1
        )
        svg_path.write_text(too_many_animated, encoding="utf-8")
        self.assertTrue(any("15 éléments animés; maximum de complexité 14" in error for error in validate_svg(svg_path)))

    def test_requires_16_10_viewbox_and_eight_percent_per_edge(self) -> None:
        svg_path = self.domain / "holograms" / f"{self.ids[0]}.svg"
        original = svg_path.read_text(encoding="utf-8")
        self.assertEqual(validate_svg(svg_path), [])

        svg_path.write_text(original.replace('viewBox="0 0 480 300"', 'viewBox="0 0 480 480"'), encoding="utf-8")
        self.assertTrue(any("viewBox='0 0 480 300'" in error for error in validate_svg(svg_path)))

        svg_path.write_text(original.replace('data-safe-margin="8%"', 'data-safe-margin="7.9%"'), encoding="utf-8")
        self.assertTrue(any("au moins 8 % de chaque bord" in error for error in validate_svg(svg_path)))

        svg_path.write_text(original.replace('data-safe-margin="8%"', 'data-safe-margin="24"'), encoding="utf-8")
        self.assertTrue(any("doit être un pourcentage" in error for error in validate_svg(svg_path)))

        svg_path.write_text(original.replace("M 90 80", "M 90 20"), encoding="utf-8")
        self.assertTrue(any("zone centrale de sécurité" in error for error in validate_svg(svg_path)))
        svg_path.write_text(original, encoding="utf-8")

    def test_enforces_mobile_labels_safe_fonts_and_200kb_limit(self) -> None:
        svg_path = self.domain / "holograms" / f"{self.ids[0]}.svg"
        original = svg_path.read_text(encoding="utf-8")
        self.assertEqual(validate_svg(svg_path), [])

        svg_path.write_text(original.replace('font-size="16"', 'font-size="10"', 1), encoding="utf-8")
        self.assertTrue(any("taille de libellé trop petite" in error for error in validate_svg(svg_path)))

        svg_path.write_text(original.replace('font-family="Arial, Helvetica, sans-serif"', 'font-family="FancyWebFont"', 1), encoding="utf-8")
        self.assertTrue(any("police système sûre" in error for error in validate_svg(svg_path)))

        without_labels = "\n".join(line for line in original.splitlines() if not line.startswith("<text "))
        svg_path.write_text(without_labels, encoding="utf-8")
        self.assertTrue(any("au moins 3 libellés français" in error for error in validate_svg(svg_path)))

        raw = original.encode("utf-8")
        svg_path.write_bytes(raw + b" " * (MAX_SVG_BYTES - len(raw)))
        self.assertEqual(svg_path.stat().st_size, MAX_SVG_BYTES)
        self.assertTrue(any("limite stricte 200000" in error for error in validate_svg(svg_path)))

    def test_rejects_label_label_and_label_artwork_collisions(self) -> None:
        svg_path = self.domain / "holograms" / f"{self.ids[0]}.svg"
        original = svg_path.read_text(encoding="utf-8")
        colliding_labels = original.replace('x="190" y="60"', 'x="90" y="60"', 1)
        svg_path.write_text(colliding_labels, encoding="utf-8")
        self.assertTrue(any("collision entre libellés" in error for error in validate_svg(svg_path)))
        overlapping_art = original.replace('x="90" y="60"', 'x="90" y="100"', 1)
        svg_path.write_text(overlapping_art, encoding="utf-8")
        self.assertTrue(any("chevauche un élément" in error for error in validate_svg(svg_path)))

    def test_checks_transformed_bounds_against_rectangular_safe_area(self) -> None:
        svg_path = self.domain / "holograms" / f"{self.ids[0]}.svg"
        original = svg_path.read_text(encoding="utf-8")
        group = '<g transform="translate(0 0)" data-safe-bounds="50 25 20 20"><path d="M 60 40 L 70 40"/></g>'
        svg_path.write_text(original.replace("</svg>", group + "</svg>"), encoding="utf-8")
        self.assertEqual(validate_svg(svg_path), [])

        svg_path.write_text(svg_path.read_text(encoding="utf-8").replace('data-safe-bounds="50 25 20 20"', 'data-safe-bounds="50 20 20 20"'), encoding="utf-8")
        self.assertTrue(any("hors de la zone de sécurité" in error for error in validate_svg(svg_path)))

        svg_path.write_text(svg_path.read_text(encoding="utf-8").replace('data-safe-bounds="50 20 20 20"', 'data-safe-bounds="50 NaN 20 20"'), encoding="utf-8")
        self.assertTrue(any("valeur non finie interdite" in error for error in validate_svg(svg_path)))

    def test_audited_flat_asset_is_rejected_without_explicit_isometric_scene(self) -> None:
        metadata_path = self.domain / "holograms" / f"{self.ids[0]}.json"
        metadata = json.loads(metadata_path.read_text(encoding="utf-8"))
        metadata["id"] = "cpu-061-bus-address-data-control"
        metadata_path.write_text(json.dumps(metadata), encoding="utf-8")
        errors, _ = validate_tree(self.domains)
        self.assertTrue(any("doit déclarer et contrôler sa scène isométrique" in error for error in errors))

    def test_isometric_scene_requires_plus_minus_30_degree_axes_and_verticals(self) -> None:
        svg_path = self.domain / "holograms" / f"{self.ids[0]}.svg"
        faces = []
        for x in (100.0, 160.0):
            y, w, h, depth = 170.0, 24.0, 22.0, 12.0
            ux, uy = w * 0.8660254, w * 0.5
            vx, vy = depth * 0.8660254, -depth * 0.5
            a, b = (x, y), (x + ux, y + uy)
            c, d = (b[0] + vx, b[1] + vy), (x + vx, y + vy)
            A, B = (a[0], a[1] - h), (b[0], b[1] - h)
            C, D = (c[0], c[1] - h), (d[0], d[1] - h)
            for points in ([A, B, C, D], [B, b, c, C], [A, B, b, a]):
                encoded = " ".join(f"{px:.2f},{py:.2f}" for px, py in points)
                faces.append(f'<polygon data-iso-face="true" points="{encoded}"/>')
        valid = SVG_TEMPLATE.replace('data-safe-margin="8%"', 'data-safe-margin="8%" data-isometric-scene="true"')
        valid = valid.replace("</svg>", "".join(faces) + "</svg>")
        svg_path.write_text(valid, encoding="utf-8")
        self.assertEqual(validate_svg(svg_path), [])

        # Change a known projected edge to horizontal while keeping the scene marker.
        first = faces[0].split('points="', 1)[1].split('"', 1)[0]
        first_horizontal = first.replace("120.78,160.00", "120.78,148.00", 1)
        invalid = valid.replace(first, first_horizontal, 1)
        svg_path.write_text(invalid, encoding="utf-8")
        self.assertTrue(any("axes attendus ±30°" in error for error in validate_svg(svg_path)))

        disconnected = []
        for x in (55, 115, 175, 235, 295, 355):
            points = f"{x},120 {x+20},132 {x+20},152 {x},140"
            disconnected.append(f'<polygon data-iso-face="true" points="{points}"/>')
        flat_scene = SVG_TEMPLATE.replace('data-safe-margin="8%"', 'data-safe-margin="8%" data-isometric-scene="true"')
        flat_scene = flat_scene.replace("</svg>", "".join(disconnected) + "</svg>")
        svg_path.write_text(flat_scene, encoding="utf-8")
        self.assertTrue(any("trois faces distinctes" in error for error in validate_svg(svg_path)))

    def test_similarity_screen_blocks_repeated_scene_geometry(self) -> None:
        for ident in self.ids:
            (self.domain / "holograms" / f"{ident}.svg").write_text(SVG_TEMPLATE, encoding="utf-8")
        errors, records = validate_tree(self.domains)
        findings = find_similar_compositions(records)
        self.assertEqual(len(findings), 3)
        self.assertTrue(all(finding["score"] >= 0.95 for finding in findings))
        self.assertEqual(sum("Composition trop similaire" in error for error in errors), 3)
        self.assertEqual({finding["first_id"] for finding in findings} | {finding["second_id"] for finding in findings}, set(self.ids))

    def test_rejects_duplicate_ids_and_triggers(self) -> None:
        metadata_path = self.domain / "holograms" / f"{self.ids[1]}.json"
        metadata = json.loads(metadata_path.read_text(encoding="utf-8"))
        metadata["id"] = self.ids[0]
        metadata["triggers"] = self.triggers[0]
        metadata_path.write_text(json.dumps(metadata), encoding="utf-8")
        errors, _ = validate_tree(self.domains)
        self.assertTrue(any("ID d'hologramme dupliqué" in error for error in errors))
        self.assertTrue(any("Déclencheur en collision" in error for error in errors))

    def test_production_isometry_audit_rejects_only_unfinished_approved_reworks(self) -> None:
        # Keep this processor-only audit scoped to the processor domain; other
        # published domains add their own production records and are validated
        # separately by the all-domain CI check.
        errors, all_records = validate_tree(ROOT / "domains")
        records = [record for record in all_records if record["metadata"]["domain_id"] == "processor"]
        pending_ids = {
            Path(error.split(": ce sujet prioritaire", 1)[0]).stem
            for error in errors if ": ce sujet prioritaire doit déclarer et contrôler sa scène isométrique" in error
        }
        self.assertEqual(pending_ids, AUDIT_PENDING_ISOMETRIC_IDS)
        self.assertEqual(len(pending_ids), 0)
        self.assertEqual(len(errors), 0)
        self.assertEqual(len(records), 100)
        self.assertFalse(any("ce sujet prioritaire" in error for error in errors if Path(error.split(":", 1)[0]).stem not in AUDIT_PENDING_ISOMETRIC_IDS))
        all_errors, all_records = validate_tree(ROOT / "domains", allow_pending_isometric=True)
        self.assertEqual(all_errors, [])
        output = self.root / "production-gallery"
        self.assertEqual(build_gallery(ROOT / "domains", output, allow_pending_isometric=True), len(all_records))
        animated = sorted((output / "animated").glob("*.svg"))
        static = sorted((output / "static").glob("*.svg"))
        self.assertEqual(len(animated), len(all_records))
        self.assertEqual(len(static), len(all_records))
        self.assertIn("elec-080-dissipateur-chemin-thermique.svg", {path.name for path in animated})
        self.assertTrue(all(path.stat().st_size < MAX_SVG_BYTES for path in animated + static))
        self.assertIn("aspect-ratio: 16 / 10", (output / "index.html").read_text(encoding="utf-8"))

    def test_builds_independent_domain_galleries_for_pages(self) -> None:
        output = self.root / "split-pages"
        counts = build_split_galleries(ROOT, output, allow_pending_isometric=True)
        expected = {}
        for slug, _title, _description in DOMAINS:
            domain = ROOT / "domains" / slug
            manifest = json.loads((domain / "manifest.json").read_text(encoding="utf-8"))
            expected[slug] = len(manifest["holograms"])
            expected_ids = {
                json.loads((domain / entry["metadata"]).read_text(encoding="utf-8"))["id"]
                for entry in manifest["holograms"]
            }
            gallery_ids = {path.stem for path in (output / slug / "animated").glob("*.svg")}
            self.assertEqual(gallery_ids, expected_ids)
            self.assertIn('href="../"', (output / slug / "index.html").read_text(encoding="utf-8"))
        self.assertEqual(counts, expected)
        selector = (output / "index.html").read_text(encoding="utf-8")
        self.assertIn('href="001-processeur/"', selector)
        self.assertIn('href="002-electronique/"', selector)
        self.assertIn('href="003-informatique/"', selector)
        self.assertIn('href="006-sante/"', selector)
        self.assertIn("Santé et corps humain", selector)
        self.assertIn("50 dessins animés", selector)

    def test_builds_repeatable_offline_pack_and_hash_index(self) -> None:
        output = self.root / "packs"
        first = build_packs(self.domains, output)
        pack = output / first["packs"][0]["file"]
        first_hash = hashlib.sha256(pack.read_bytes()).hexdigest()
        second = build_packs(self.domains, output)
        second_hash = hashlib.sha256(pack.read_bytes()).hexdigest()
        self.assertEqual(first_hash, second_hash)
        self.assertEqual(first["packs"][0]["sha256"], second["packs"][0]["sha256"])
        self.assertEqual(first["packs"][0]["size_bytes"], pack.stat().st_size)
        with zipfile.ZipFile(pack) as archive:
            names = archive.namelist()
            self.assertIn("manifest.json", names)
            self.assertEqual(sum(name.endswith(".svg") for name in names), 3)
            self.assertEqual(sum(name.endswith(".json") for name in names), 4)
        stored_index = json.loads((output / "packs-index.json").read_text(encoding="utf-8"))
        self.assertEqual(stored_index, second)
        pack_info = second["packs"][0]
        self.assertEqual(pack_info["title_fr"], "Processeur")
        self.assertEqual(pack_info["url"], "https://github.com/initDV/atlas/releases/latest/download/001-processeur-latest.zip")

    def test_indexes_every_published_domain_in_the_release(self) -> None:
        _, processor_records = validate_tree(self.domains)
        second_domain = self.domains / "002-memoire"
        (second_domain / "holograms").mkdir(parents=True)
        metadata_path = second_domain / "holograms" / "memory-basics.json"
        svg_path = second_domain / "holograms" / "memory-basics.svg"
        metadata_path.write_text("{}\n", encoding="utf-8")
        svg_path.write_text("<svg/>\n", encoding="utf-8")
        manifest = {"domain_id": "memory", "version": "0.2.0", "holograms": [{"metadata": "holograms/memory-basics.json", "svg": "holograms/memory-basics.svg"}]}
        manifest_path = second_domain / "manifest.json"
        manifest_path.write_text(json.dumps(manifest), encoding="utf-8")

        catalog_path = self.root / "catalog" / "domains.json"
        catalog = json.loads(catalog_path.read_text(encoding="utf-8"))
        catalog["domains"].append({
            "domain_id": "memory",
            "slug": "002-memoire",
            "title_fr": "Mémoire",
            "manifest": "../domains/002-memoire/manifest.json",
            "version": "0.2.0",
            "hologram_count": 1,
        })
        catalog_path.write_text(json.dumps(catalog, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

        processor = self.domain
        records = [record for record in processor_records if record["domain_dir"] == processor]
        records.append({"domain_dir": second_domain, "metadata_path": metadata_path, "svg_path": svg_path})
        with patch("build_packs.validate_tree", return_value=([], records)):
            index = build_packs(self.domains, self.root / "multi-packs", catalog_path)

        self.assertEqual([pack["slug"] for pack in index["packs"]], ["001-processeur", "002-memoire"])
        self.assertEqual([pack["title_fr"] for pack in index["packs"]], ["Processeur", "Mémoire"])
        self.assertEqual(index["packs"][1]["url"], "https://github.com/initDV/atlas/releases/latest/download/002-memoire-latest.zip")
        self.assertTrue((self.root / "multi-packs" / index["packs"][1]["file"]).is_file())

    def test_generates_animated_and_static_gallery_views(self) -> None:
        output = self.root / "gallery"
        count = build_gallery(self.domains, output)
        self.assertEqual(count, 3)
        self.assertTrue((output / "index.html").is_file())
        self.assertTrue((output / ".nojekyll").is_file())
        self.assertEqual(len(list((output / "animated").glob("*.svg"))), 3)
        static_files = list((output / "static").glob("*.svg"))
        self.assertEqual(len(static_files), 3)
        self.assertTrue(all('class="atlas-motion-off"' in path.read_text(encoding="utf-8") for path in static_files))
        page = (output / "index.html").read_text(encoding="utf-8")
        self.assertIn("Réduire le mouvement", page)
        self.assertIn("static/fixture-cpu.svg", page)
        self.assertEqual(page.count('class="preview-toggle"'), 3)
        self.assertIn("Arrêter l’aperçu animé", page)
        self.assertNotIn("https://", page)


if __name__ == "__main__":
    unittest.main()
