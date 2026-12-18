#!/usr/bin/env python3
"""Build separate GitHub Pages galleries for each Atlas domain."""
from __future__ import annotations

import argparse
import html
import shutil
import tempfile
from pathlib import Path

from build_gallery import build_gallery

DOMAINS = (
    ("001-processeur", "Processeur", "Circuits, architecture et fonctionnement des processeurs."),
    ("002-electronique", "Matériel électronique", "Composants, circuits et mesures électroniques."),
    ("003-informatique", "Informatique", "Programmation, algorithmes, systèmes, données et sécurité logicielle."),
    ("004-reseaux", "Réseaux et télécommunications", "Protocoles, topologies, accès filaire et sans fil, routage et sécurité réseau."),
    ("005-cybersecurite", "Cybersécurité et protection des systèmes", "Gouvernance, identités, développement sécurisé, protection des systèmes et réponse aux incidents."),
    ("006-sante", "Santé et corps humain", "Anatomie, physiologie, prévention, soins et santé publique."),
    ("007-histoire", "Histoire et civilisations", "Sociétés, réseaux, techniques, conflits, indépendances et traces du passé."),
    ("008-geographie", "Géographie et cartographie", "Cartes, milieux, populations, villes et représentation critique des territoires."),
    ("009-mathematiques-statistiques", "Mathématiques et statistiques", "Nombres, algèbre, géométrie, calcul, probabilités et analyse statistique."),
    ("010-plantes", "Plantes et botanique", "Cellules, croissance, reproduction, diversité et interactions des plantes avec leur milieu."),
)


def _selector(counts: dict[str, int]) -> str:
    cards = "\n".join(
        f'''<a class="card" href="{slug}/">
  <span class="count">{counts[slug]} dessins animés</span>
  <h2>{html.escape(title)}</h2>
  <p>{html.escape(description)}</p>
  <span class="open">Ouvrir ce catalogue →</span>
</a>'''
        for slug, title, description in DOMAINS
    )
    return f'''<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#07131c"><title>Atlas — choisir un catalogue</title>
<style>
:root{{color-scheme:dark;font-family:system-ui,sans-serif;background:#07131c;color:#eaf6f7;--line:#285460;--cyan:#72e5e5;--muted:#b2c8ce}}
*{{box-sizing:border-box}}body{{margin:0;min-height:100vh;background:radial-gradient(ellipse at 70% 0,#13333e,#07131c 48rem)}}
header{{padding:clamp(1.5rem,5vw,4rem);border-bottom:1px solid var(--line);background:#0b1c25cc}}
.eyebrow{{color:var(--cyan);font-size:.8rem;font-weight:750;letter-spacing:.15em;text-transform:uppercase}}
h1{{font-size:clamp(2.2rem,6vw,4rem);margin:.5rem 0}}header p{{max-width:55rem;color:var(--muted);line-height:1.6}}
main{{max-width:1050px;margin:auto;padding:2rem clamp(1rem,4vw,2.5rem)}}.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,20rem),1fr));gap:1rem}}
.card{{display:block;padding:1.5rem;border:1px solid var(--line);border-radius:1rem;background:linear-gradient(145deg,#102630,#0a1921);color:inherit;text-decoration:none;transition:transform .15s,border-color .15s}}
.card:hover,.card:focus-visible{{transform:translateY(-2px);border-color:var(--cyan);outline:none}}
.count{{color:var(--cyan);font-size:.85rem}}h2{{margin:.8rem 0 .4rem}}.card p{{color:var(--muted);line-height:1.55;min-height:3rem}}.open{{color:#9ceae5;font-weight:700}}
</style></head><body><header><div class="eyebrow">Atlas · galeries séparées</div><h1>Choisir un catalogue</h1><p>Chaque domaine possède sa propre galerie. Les dessins et animations restent séparés pour faciliter l’exploration et les tests.</p></header><main><section class="grid" aria-label="Catalogues disponibles">{cards}</section></main></body></html>'''


def build_split_galleries(repo_root: Path, output_dir: Path, *, allow_pending_isometric: bool = False) -> dict[str, int]:
    domains_root = repo_root / "domains"
    output_dir.mkdir(parents=True, exist_ok=True)
    counts: dict[str, int] = {}
    with tempfile.TemporaryDirectory(prefix="atlas-split-gallery-") as temp:
        staging_root = Path(temp)
        for slug, _title, _description in DOMAINS:
            source = domains_root / slug
            if not (source / "manifest.json").is_file():
                raise FileNotFoundError(f"Manifeste de domaine absent : {source / 'manifest.json'}")
            staged = staging_root / slug
            staged.mkdir(parents=True)
            shutil.copytree(source, staged / slug)
            gallery_dir = output_dir / slug
            counts[slug] = build_gallery(
                staged,
                gallery_dir,
                allow_pending_isometric=allow_pending_isometric,
            )
            page = gallery_dir / "index.html"
            content = page.read_text(encoding="utf-8")
            content = content.replace(
                "<header>\n",
                '<header>\n  <p><a href="../" style="color:#8fe8e6;text-underline-offset:3px">← Choisir un autre catalogue</a></p>\n',
                1,
            )
            page.write_text(content, encoding="utf-8")
    (output_dir / ".nojekyll").write_text("", encoding="utf-8")
    (output_dir / "index.html").write_text(_selector(counts), encoding="utf-8")
    return counts


def main() -> int:
    repo_root = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=repo_root / "_site")
    parser.add_argument("--allow-pending-isometric", action="store_true")
    args = parser.parse_args()
    if args.output.exists():
        shutil.rmtree(args.output)
    counts = build_split_galleries(repo_root, args.output, allow_pending_isometric=args.allow_pending_isometric)
    print("OK — catalogues séparés : " + ", ".join(f"{slug}={count}" for slug, count in counts.items()))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
