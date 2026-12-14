#!/usr/bin/env python3
"""Serve only the live electronics-domain tracker and its two read-only reports."""
from __future__ import annotations

from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import unquote, urlsplit

SITE = Path(__file__).resolve().parent
ROOT = SITE.parents[2]
ASSET_DIR = ROOT / "domains/002-electronique/holograms"
ROUTES = {
    "/": (SITE / "index.html", "text/html; charset=utf-8"),
    "/index.html": (SITE / "index.html", "text/html; charset=utf-8"),
    "/catalogue": (SITE / "catalogue.html", "text/html; charset=utf-8"),
    "/catalogue.html": (SITE / "catalogue.html", "text/html; charset=utf-8"),
    "/catalogue.json": (SITE / "catalogue.json", "application/json; charset=utf-8"),
    "/status.json": (SITE / "status.json", "application/json; charset=utf-8"),
    "/report": (ROOT / "docs/reports/DOMAIN-2-RESEARCH-BATCH-09.md", "text/markdown; charset=utf-8"),
    "/report/09": (ROOT / "docs/reports/DOMAIN-2-RESEARCH-BATCH-09.md", "text/markdown; charset=utf-8"),
    "/report/08": (ROOT / "docs/reports/DOMAIN-2-RESEARCH-BATCH-08.md", "text/markdown; charset=utf-8"),
    "/report/07": (ROOT / "docs/reports/DOMAIN-2-RESEARCH-BATCH-07.md", "text/markdown; charset=utf-8"),
    "/report/06": (ROOT / "docs/reports/DOMAIN-2-RESEARCH-BATCH-06.md", "text/markdown; charset=utf-8"),
    "/report/03": (ROOT / "docs/reports/DOMAIN-2-RESEARCH-BATCH-03.md", "text/markdown; charset=utf-8"),
    "/report/04": (ROOT / "docs/reports/DOMAIN-2-RESEARCH-BATCH-04.md", "text/markdown; charset=utf-8"),
    "/report/05": (ROOT / "docs/reports/DOMAIN-2-RESEARCH-BATCH-05.md", "text/markdown; charset=utf-8"),
    "/report/01": (ROOT / "docs/reports/DOMAIN-2-RESEARCH-BATCH-01.md", "text/markdown; charset=utf-8"),
    "/report/02": (ROOT / "docs/reports/DOMAIN-2-RESEARCH-BATCH-02.md", "text/markdown; charset=utf-8"),
    "/topics": (ROOT / "domains/002-electronique/sujets.md", "text/markdown; charset=utf-8"),
}


class Handler(BaseHTTPRequestHandler):
    def do_GET(self) -> None:  # noqa: N802
        route = unquote(urlsplit(self.path).path)
        target = ROUTES.get(route)
        if route.startswith("/assets/"):
            filename = route.removeprefix("/assets/")
            candidate = ASSET_DIR / filename
            if Path(filename).name == filename and filename.endswith(".svg") and candidate.is_file():
                target = (candidate, "image/svg+xml; charset=utf-8")
        if target is None:
            self.send_error(404)
            return
        path, content_type = target
        try:
            content = path.read_bytes()
        except OSError:
            self.send_error(404)
            return
        self.send_response(200)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(content)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(content)

    def log_message(self, format: str, *args: object) -> None:
        print(f"{self.address_string()} - {format % args}")


if __name__ == "__main__":
    ThreadingHTTPServer(("0.0.0.0", 8080), Handler).serve_forever()
