"""
Renders RELEASE.md of a release to RELEASE.html in the same folder.
Usage: python Docs/releases/render_release_html.py R40 [R41 ...]   (or a path to a RELEASE.md)
Needs the `markdown` package. The HTML is one self-contained file (no script, no outside address).
"""
import html
import pathlib
import re
import sys

import markdown

ROOT = pathlib.Path(__file__).resolve().parent
CSS = """body{font:15px/1.55 system-ui,Segoe UI,Arial,sans-serif;color:#1b2a2f;background:#f6f8f9;margin:0}
main{max-width:980px;margin:0 auto;padding:32px 24px 64px;background:#fff;min-height:100vh}
h1{font-size:26px;color:#00646b;border-bottom:3px solid #00646b;padding-bottom:8px}h2{font-size:20px;margin-top:32px;color:#00646b}
table{border-collapse:collapse;width:100%;margin:12px 0;font-size:14px}th,td{border:1px solid #cfd8dc;padding:6px 10px;text-align:left;vertical-align:top}
th{background:#e6f1f2}code{background:#eef2f3;padding:1px 4px;border-radius:3px;font-size:13px}li{margin:4px 0}
.go{font-weight:700;color:#1b7a3d}"""


def render(md_path: pathlib.Path) -> pathlib.Path:
    text = md_path.read_text(encoding="utf-8")
    title = (re.match(r"#\s+(.+)", text) or [None, md_path.parent.name])[1]
    body = markdown.markdown(text, extensions=["tables", "sane_lists"])
    out = md_path.with_suffix(".html")
    out.write_text(
        f'<!DOCTYPE html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
        f"<title>{html.escape(title)}</title><style>{CSS}</style></head><body><main>{body}</main></body></html>\n", encoding="utf-8")
    return out


if __name__ == "__main__":
    for arg in sys.argv[1:] or []:
        path = pathlib.Path(arg)
        path = path if path.suffix == ".md" else ROOT / arg / "RELEASE.md"
        print(render(path))
