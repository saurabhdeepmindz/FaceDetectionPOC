"""
@file     scripts/render_openapi_page.py
@module   API documentation
@description
  Writes `index.html` next to the exported OpenAPI files: one static Swagger page with both APIs inside it and a left
  menu. Every script and style is a local file in `vendor/` (no outside address), the descriptions are inside the page.
  In plain words: makes the readable API page for the team; it opens offline and sends nothing anywhere.
@author   Deepmindz
@version  0.1.0
@lld      EPIC-SEC-01
@lld-synced v0.1
@status   built
@story    US-SEC01-026
@subtask  SW-3

Usage: python -m scripts.render_openapi_page [folder]   (default: ../../docs/openapi from backend/)
"""
import html
import json
import sys
from pathlib import Path

from scripts.export_openapi import APPS

PAGE = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>FaceDetectAPI - API documentation</title>
<link rel="stylesheet" href="vendor/swagger-ui.css">
<style>
body{{margin:0;font-family:system-ui,sans-serif}}
#wrap{{display:flex;min-height:100vh}}
#menu{{width:240px;flex:none;background:#0b2545;color:#fff;padding:16px;position:sticky;top:0;align-self:flex-start;height:100vh;box-sizing:border-box}}
#menu h1{{font-size:16px;margin:0 0 12px}} #menu button{{display:block;width:100%;text-align:left;margin:4px 0;padding:8px;border:0;border-radius:4px;background:#13315c;color:#fff;cursor:pointer}}
#menu button[aria-current="true"]{{background:#1d6fa5}} #menu p{{font-size:12px;opacity:.8}}
#ui{{flex:1;min-width:0}}
@media (max-width:700px){{#wrap{{display:block}} #menu{{width:auto;height:auto;position:static}}}}
</style></head><body>
<div id="wrap"><nav id="menu"><h1>FaceDetectAPI</h1>{buttons}<p>Generated from the code. The production servers do not serve this page.</p></nav><main id="ui"></main></div>
{data}
<script src="vendor/swagger-ui-bundle.js"></script>
<script>
var specs = {{}};
document.querySelectorAll('script[type="application/json"]').forEach(function (s) {{ specs[s.id.replace('spec-', '')] = JSON.parse(s.textContent); }});
function show(name) {{
  document.querySelectorAll('#menu button').forEach(function (b) {{ b.setAttribute('aria-current', String(b.dataset.api === name)); }});
  SwaggerUIBundle({{ spec: specs[name], dom_id: '#ui', deepLinking: false }});
}}
document.querySelectorAll('#menu button').forEach(function (b) {{ b.addEventListener('click', function () {{ show(b.dataset.api); }}); }});
show('{first}');
</script></body></html>
"""


def _inline(spec: dict) -> str:
    """JSON that cannot close its own script tag."""
    return json.dumps(spec).replace("<", "\u003c").replace(">", "\u003e").replace("&", "\u0026")


def render_page(folder: Path | str) -> Path:
    """Reads the exported files in the folder and writes index.html there."""
    out = Path(folder)
    buttons, data = [], []
    for name in APPS:
        spec = json.loads((out / f"{name}.json").read_text(encoding="utf-8"))
        title = html.escape(spec["info"]["title"])
        buttons.append(f'<button type="button" data-api="{name}">{title}</button>')
        data.append(f'<script type="application/json" id="spec-{name}">{_inline(spec)}</script>')
    page = PAGE.format(buttons="".join(buttons), data="\n".join(data), first=next(iter(APPS)))
    target = out / "index.html"
    target.write_text(page, encoding="utf-8")
    return target


def main(argv: list[str]) -> int:
    print("wrote", render_page(argv[1] if len(argv) > 1 else "../../docs/openapi"))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
