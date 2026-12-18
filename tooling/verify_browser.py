#!/usr/bin/env python3
"""Verify all production SVG CSS motion and gallery controls in headless Chromium."""
from __future__ import annotations

import json
import os
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from tempfile import TemporaryDirectory
from functools import partial

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    from build_gallery import build_gallery

    with TemporaryDirectory(prefix="atlas-browser-") as temp:
        site = Path(temp) / "gallery"
        count = build_gallery(ROOT / "domains", site, allow_pending_isometric=True)
        handler = partial(SimpleHTTPRequestHandler, directory=str(site))
        server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        base = f"http://127.0.0.1:{server.server_port}"
        try:
            artifact_dir = Path(os.environ.get("ATLAS_BROWSER_ARTIFACTS", Path(temp) / "previews"))
            artifact_dir.mkdir(parents=True, exist_ok=True)
            with sync_playwright() as playwright:
                browser = playwright.chromium.launch()
                page = browser.new_page(viewport={"width": 390, "height": 844}, device_scale_factor=1)
                page_errors: list[str] = []
                page.on("pageerror", lambda error: page_errors.append(str(error)))
                page.goto(base, wait_until="networkidle")
                check = lambda condition, message: (_ for _ in ()).throw(AssertionError(message)) if not condition else None
                check(page.locator(".card").count() == count, f"gallery cards expected {count}, got {page.locator('.card').count()}")
                check(page.locator(".preview-toggle").count() == count, f"preview controls expected {count}, got {page.locator('.preview-toggle').count()}")
                print(f"Chromium: galerie responsive chargée avec {count} commandes individuelles", flush=True)

                # The growing one-card-per-item catalogue can exceed Chromium's maximum
                # full-page texture height; capture a representative mobile viewport.
                page.screenshot(path=str(artifact_dir / "gallery-mobile.png"), full_page=False)
                page.locator(".preview-toggle").first.click()
                check(page.locator(".card").first.locator(".still").is_visible(), "per-card button did not show the still preview")
                check(page.locator(".card").first.locator(".preview-toggle").get_attribute("aria-pressed") == "true", "per-card aria-pressed not true")
                check(not page_errors, f"gallery JavaScript errors: {page_errors}")
                page.locator("#motion-toggle").click()
                check(page.locator(".card .still").count() == count, "still asset count changed")
                check(page.locator(".card .still").evaluate_all("nodes => nodes.every(node => !node.hidden)"), "global motion control did not pause every card")
                page.locator("#motion-toggle").click()
                print("Chromium: commandes individuelle et globale vérifiées", flush=True)

                results = []
                svg_paths = sorted(ROOT.glob("domains/*/holograms/*.svg"))
                check(len(svg_paths) == count, f"expected {count} SVGs, found {len(svg_paths)}")
                for svg_path in svg_paths:
                    print(f"Chromium: contrôle {svg_path.name}", flush=True)
                    svg_page = browser.new_page(viewport={"width": 390, "height": 844}, device_scale_factor=1)
                    svg_page.goto(f"{base}/animated/{svg_path.name}", wait_until="load")
                    svg_page.wait_for_timeout(220)
                    active = svg_page.evaluate("""() => document.getAnimations()
                      .filter(animation => animation.playState === 'running').length""")
                    assert active > 0, f"Aucune animation CSS active dans {svg_path.name}"
                    svg_page.screenshot(path=str(artifact_dir / f"{svg_path.stem}.png"), full_page=True)
                    label_nodes = svg_page.locator("text")
                    labels = label_nodes.count()
                    assert labels >= 3, f"Libellés absents dans {svg_path.name}"
                    rendered_heights = label_nodes.evaluate_all("nodes => nodes.map(node => node.getBoundingClientRect().height)")
                    min_rendered_height = min(rendered_heights, default=0)
                    assert min_rendered_height >= 9, (
                        f"Libellé trop petit à 390px dans {svg_path.name}: "
                        f"hauteur rendue minimale {min_rendered_height:.2f}px (minimum 9px)"
                    )
                    svg_page.evaluate("document.documentElement.classList.add('atlas-motion-off')")
                    svg_page.wait_for_timeout(80)
                    paused = svg_page.evaluate("""() => document.getAnimations()
                      .every(animation => animation.playState !== 'running')""")
                    assert paused, f"L'arrêt du mouvement échoue dans {svg_path.name}"
                    results.append({"svg": svg_path.name, "viewport": "390x844", "running_animations": active, "french_labels": labels, "min_rendered_label_height_px": round(min_rendered_height, 2), "pausable": paused})
                    svg_page.close()
                browser.close()
                report = {"browser": "Chromium", "gallery_cards": count, "mobile_viewport": "390x844", "gallery_individual_and_global_controls": "passed", "svgs": results}
                report_json = json.dumps(report, ensure_ascii=False, indent=2)
                (artifact_dir / "browser-report.json").write_text(report_json + "\n", encoding="utf-8")
                summary_path = os.environ.get("GITHUB_STEP_SUMMARY")
                if summary_path:
                    rows = "\n".join(
                        f"| `{item['svg']}` | {item['running_animations']} | {item['french_labels']} | {item['min_rendered_label_height_px']:.2f}px | {'OK' if item['pausable'] else 'ÉCHEC'} |"
                        for item in results
                    )
                    with open(summary_path, "a", encoding="utf-8") as summary:
                        summary.write(
                            f"\n## Vérification Chromium mobile\n\n"
                            f"- Galerie : **{count}** actifs, commandes individuelle et globale vérifiées.\n"
                            f"- Viewport SVG : **390 × 844 px**; hauteur rendue minimale des textes : **9 px**.\n\n"
                            f"| SVG | Animations actives | Libellés | Hauteur rendue min. | Pause |\n"
                            f"|---|---:|---:|---:|---|\n{rows}\n"
                            f"\nLe JSON détaillé et les captures par dessin sont conservés dans l'artefact `atlas-browser-previews`.\n"
                        )
                print(report_json)
        finally:
            server.shutdown()
            server.server_close()
            thread.join(timeout=2)


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"::error title=Chromium browser check::{type(exc).__name__}: {exc}", flush=True)
        raise
