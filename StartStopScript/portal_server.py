"""
Small web server for the demo portal: the start page, the static Swagger page and the admin console screen designs.
Serves only these folders (nothing else of the project):
  /          -> StartStopScript/portal/        (start page with links, demo keys and sample calls)
  /admin/    -> SOW-HTML/HF-Mockups/           (clickable high-fidelity designs of the admin console; NOT a working application)
  /openapi/  -> Docs/openapi/                  (Swagger page of both APIs, works offline)
Run:  python portal_server.py [port]
"""
import http.server
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
MOUNTS = {"/admin/": ROOT / "SOW-HTML" / "HF-Mockups", "/openapi/": ROOT / "Docs" / "openapi", "/": HERE / "portal"}


class Handler(http.server.SimpleHTTPRequestHandler):
    def translate_path(self, path: str) -> str:
        clean = path.split("?", 1)[0].split("#", 1)[0]
        folder, rest = MOUNTS["/"], clean.lstrip("/")
        for prefix, mounted in MOUNTS.items():
            if prefix != "/" and (clean.startswith(prefix) or clean + "/" == prefix):
                folder, rest = mounted, clean[len(prefix):].lstrip("/")
        target = (folder / rest).resolve()
        if folder.resolve() not in (target, *target.parents):  # a path with .. that leaves the folder gets nothing
            return str(HERE / "no-such-file")
        return str(target)

    def end_headers(self) -> None:
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        super().end_headers()

    def list_directory(self, path):  # no folder listings
        self.send_error(404)


if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8080
    http.server.ThreadingHTTPServer(("127.0.0.1", port), Handler).serve_forever()
