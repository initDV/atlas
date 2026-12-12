#!/usr/bin/env python3
"""Generate a responsive, offline-capable HTML gallery and fixed SVG previews."""
from __future__ import annotations

import argparse
import html
import json
import shutil
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

from validate_atlas import SVG_NS, validate_tree

ET.register_namespace("", SVG_NS)


def _static_svg(source: Path, destination: Path) -> None:
    root = ET.fromstring(source.read_bytes())
    classes = root.attrib.get("class", "").split()
    if "atlas-motion-off" not in classes:
        classes.append("atlas-motion-off")
    root.set("class", " ".join(classes))
    destination.write_bytes(ET.tostring(root, encoding="utf-8", xml_declaration=True))


def _page(records: list[dict]) -> str:
    cards: list[str] = []
    for item in records:
        meta = item["metadata"]
        ident = html.escape(meta["id"], quote=True)
        title = html.escape(meta["title_fr"])
        domain = html.escape(meta["domain_id"])
        description = html.escape(meta["description_fr"])
        triggers = ", ".join(html.escape(t) for t in meta["triggers"])
        cards.append(f'''<article class="card" data-search="{title} {domain} {description} {triggers}">
  <div class="visual">
    <img class="animated" src="animated/{ident}.svg" alt="{title}, aperçu animé" loading="lazy">
    <img class="still" src="static/{ident}.svg" alt="{title}, image fixe" loading="lazy" hidden>
    <button class="preview-toggle" type="button" aria-pressed="false" aria-label="Arrêter l’aperçu animé : {title}">Arrêter l’aperçu animé</button>
  </div>
  <div class="details"><p class="domain">{domain}</p><h2>{title}</h2><p>{description}</p><p class="triggers"><strong>Déclencheurs :</strong> {triggers}</p></div>
</article>''')
    cards_html = "\n".join(cards)
    empty = "" if cards else '<p class="empty">Aucun hologramme de production n’est encore publié. La galerie se remplira lorsque les lots seront validés.</p>'
    count = len(cards)
    intro = "Prévisualisez les hologrammes animés et leurs images fixes." if cards else "La galerie est en préparation; aucun hologramme de production n’est encore publié."
    return f'''<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#07131c">
<title>Atlas de Lectura — galerie</title>
<style>
:root {{ color-scheme: dark; font-family: system-ui, sans-serif; background: #07131c; color: #e4f4f7; }}
* {{ box-sizing: border-box; }}
body {{ margin: 0; }}
header {{ padding: 1rem clamp(1rem, 4vw, 3rem); background: #0c202a; border-bottom: 1px solid #2b6470; }}
header h1 {{ color: #75e5e9; margin: .2rem 0; }}
header p {{ margin: .4rem 0 1rem; }}
.controls {{ display: flex; flex-wrap: wrap; align-items: center; gap: .65rem; }}
input, button {{ color: inherit; background: #102a35; border: 1px solid #397b84; border-radius: .5rem; padding: .65rem .8rem; font: inherit; }}
input {{ min-width: min(100%, 18rem); }}
button {{ cursor: pointer; }}
button:focus-visible, input:focus-visible {{ outline: 3px solid #ffbf69; outline-offset: 2px; }}
#count {{ margin-left: auto; color: #aed7dc; }}
main {{ padding: 1.2rem clamp(1rem, 4vw, 3rem) 3rem; }}
.grid {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(min(100%, 18rem), 1fr)); gap: 1rem; }}
.card {{ overflow: hidden; border: 1px solid #2b6470; border-radius: .9rem; background: #0c202a; }}
.visual {{ display: grid; grid-template-rows: 1fr auto; justify-items: center; min-height: 15rem; padding: .4rem; background: radial-gradient(ellipse at center, #102a35 0, #091a22 72%); }}
.visual img {{ grid-area: 1 / 1; display: block; width: min(100%, 22rem); height: auto; aspect-ratio: 16 / 10; object-fit: contain; }}
.visual img[hidden] {{ display: none; }}
.preview-toggle {{ grid-area: 2 / 1; justify-self: end; margin: .25rem; padding: .4rem .55rem; font-size: .82rem; }}
.details {{ padding: .9rem 1rem 1rem; }}
.details h2 {{ margin: .25rem 0 .5rem; font-size: 1.15rem; }}
.details p {{ line-height: 1.5; }}
.domain, .triggers {{ color: #a8cbd0; font-size: .9rem; }}
.empty {{ padding: 1.4rem; border: 1px solid #2b6470; border-radius: .75rem; line-height: 1.6; }}
</style>
</head>
<body>
<header>
  <h1>Atlas de Lectura</h1>
  <p>{intro}</p>
  <div class="controls">
    <label for="search">Rechercher</label><input id="search" type="search" autocomplete="off" placeholder="Titre, domaine, déclencheur…">
    <button id="motion-toggle" type="button" aria-pressed="false">Réduire le mouvement</button>
    <span id="count" aria-live="polite">{count} hologramme(s)</span>
  </div>
</header>
<main>{empty}<section class="grid" aria-label="Hologrammes">{cards_html}</section></main>
<script>
(() => {{
  const toggle = document.getElementById('motion-toggle');
  const search = document.getElementById('search');
  const cards = [...document.querySelectorAll('.card')];
  const count = document.getElementById('count');
  let reduced = false;
  const setCardMotion = (card, stopped) => {{
    const button = card.querySelector('.preview-toggle');
    button.setAttribute('aria-pressed', String(stopped));
    button.textContent = stopped ? 'Lire l’aperçu animé' : 'Arrêter l’aperçu animé';
    button.setAttribute('aria-label', stopped ? 'Lire l’aperçu animé : ' + card.querySelector('h2').textContent : 'Arrêter l’aperçu animé : ' + card.querySelector('h2').textContent);
    card.querySelector('.animated').hidden = stopped;
    card.querySelector('.still').hidden = !stopped;
  }};
  cards.forEach(card => card.querySelector('.preview-toggle').addEventListener('click', () => {{
    setCardMotion(card, card.querySelector('.preview-toggle').getAttribute('aria-pressed') !== 'true');
  }}));
  toggle.addEventListener('click', () => {{
    reduced = !reduced;
    toggle.setAttribute('aria-pressed', String(reduced));
    toggle.textContent = reduced ? 'Lire les animations' : 'Réduire le mouvement';
    cards.forEach(card => setCardMotion(card, reduced));
  }});
  search.addEventListener('input', () => {{
    const query = search.value.trim().toLocaleLowerCase('fr');
    let visible = 0;
    cards.forEach(card => {{
      const matches = card.dataset.search.toLocaleLowerCase('fr').includes(query);
      card.hidden = !matches;
      if (matches) visible += 1;
    }});
    count.textContent = `${{visible}} hologramme(s)`;
  }});
}})();
</script>
</body>
</html>
'''


def build_gallery(domains_dir: Path, output_dir: Path, *, allow_pending_isometric: bool = False) -> int:
    errors, records = validate_tree(domains_dir, allow_pending_isometric=allow_pending_isometric)
    if errors:
        raise ValueError("\n".join(errors))
    if output_dir.exists():
        shutil.rmtree(output_dir)
    (output_dir / "animated").mkdir(parents=True)
    (output_dir / "static").mkdir(parents=True)
    for item in records:
        ident = item["metadata"]["id"]
        (output_dir / "animated" / f"{ident}.svg").write_bytes(item["svg_path"].read_bytes())
        _static_svg(item["svg_path"], output_dir / "static" / f"{ident}.svg")
    (output_dir / "index.html").write_text(_page(records), encoding="utf-8")
    (output_dir / ".nojekyll").write_text("", encoding="utf-8")
    return len(records)


def main() -> int:
    repo_root = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--domains", type=Path, default=repo_root / "domains")
    parser.add_argument("--output", type=Path, default=repo_root / "dist" / "gallery")
    parser.add_argument("--allow-pending-isometric", action="store_true", help="ignore uniquement les scènes en attente de reprise de l’audit visuel approuvé")
    args = parser.parse_args()
    try:
        count = build_gallery(args.domains, args.output, allow_pending_isometric=args.allow_pending_isometric)
    except (OSError, ValueError, ET.ParseError) as exc:
        print(f"ÉCHEC — génération de la galerie : {exc}", file=sys.stderr)
        return 1
    print(f"OK — galerie générée pour {count} hologramme(s) : {args.output / 'index.html'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
