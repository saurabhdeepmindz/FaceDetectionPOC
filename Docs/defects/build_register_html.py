"""Builds DEFECT-REGISTER.html from DEFECT-REGISTER.csv. Run: python build_register_html.py (from this folder). Do not edit the html by hand."""
import csv, html, collections, datetime
rows = list(csv.DictReader(open("DEFECT-REGISTER.csv", encoding="utf-8-sig", newline="")))
E = lambda x: html.escape(x or "", quote=True)
OPEN = {"Open", "Reopened", "In progress"}
sev = collections.Counter(r["Severity"] for r in rows); st = collections.Counter(r["Status"] for r in rows)
cards = []
for r in rows:
    fields = [("Story", r["Story"]), ("Found in", f'{r["Found in release"]} / {r["Found in sprint"]}'), ("Reopen count", r["Reopen count"]),
              ("Root cause category", r["RCA category"]), ("Escape point", r["Escape point"]), ("Why it was missed", r["Escaped from"]),
              ("Security class", r["Security class"] + (f' ({r["OWASP class"]})' if r["OWASP class"] else "")), ("Weakness", r["Weakness"]),
              ("Prevention action", f'{r["Prevention action ID"]} - {r["Prevention status"]}'), ("Prevention recommendation", r["Prevention recommendation"]),
              ("Where the prevention is done", r["Prevention sprint and tasks"]), ("Artifacts to update", r["Artifacts to update"])]
    body = "".join(f"<tr><th>{E(k)}</th><td>{E(v)}</td></tr>" for k, v in fields if v)
    cards.append(f'<details class="card" data-sev="{E(r["Severity"])}" data-status="{E(r["Status"])}" data-text="{E((r["ID"]+" "+r["Title"]).lower())}">'
                 f'<summary><span class="id">{E(r["ID"])}</span><span class="pill s{E(r["Severity"])}">{E(r["Severity"])}</span>'
                 f'<span class="pill st{"open" if r["Status"] in OPEN else "done"}">{E(r["Status"])}</span><span class="t">{E(r["Title"])}</span></summary>'
                 f'<table>{body}</table></details>')
tiles = "".join(f'<div class="tile"><b>{n}</b><span>{E(k)}</span></div>' for k, n in [("Defects", len(rows)), ("Open", sum(1 for r in rows if r["Status"] in OPEN))] + [(f"Severity {k}", sev[k]) for k in sorted(sev)])
status_opts = "".join(f'<option>{E(k)}</option>' for k in sorted(st)); sev_opts = "".join(f'<option>{E(k)}</option>' for k in sorted(sev))
page = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Defect register - FaceDetectAPI</title><style>
:root{{--teal:#0B5F5F;--bg:#f6f8f8;--ink:#1c2b2b;--line:#cfdede}}*{{box-sizing:border-box}}body{{margin:0;font:15px/1.55 'Segoe UI',Calibri,Arial,sans-serif;color:var(--ink);background:var(--bg)}}
header{{background:var(--teal);color:#fff;padding:20px 24px}}header h1{{margin:0 0 4px;font-size:24px}}header p{{margin:0;opacity:.9;font-size:13.5px}}.wrap{{max-width:1100px;margin:0 auto;padding:16px}}
.tiles{{display:flex;flex-wrap:wrap;gap:10px;margin:6px 0 14px}}.tile{{background:#fff;border:1px solid var(--line);border-radius:8px;padding:10px 16px;min-width:110px}}.tile b{{display:block;font-size:24px;color:var(--teal)}}.tile span{{font-size:12.5px}}
.bar{{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:12px}}.bar input,.bar select{{padding:7px 9px;border:1px solid var(--line);border-radius:6px;font:inherit}}.bar input{{flex:1;min-width:200px}}
.card{{background:#fff;border:1px solid var(--line);border-radius:8px;margin:8px 0}}summary{{cursor:pointer;padding:10px 12px;display:flex;flex-wrap:wrap;gap:8px;align-items:center}}.id{{font-weight:600;color:var(--teal)}}.t{{flex:1 1 360px}}
.pill{{font-size:12px;border-radius:10px;padding:1px 9px;color:#fff;background:#6b7c7c}}.pill.sS1{{background:#a31515}}.pill.sS2{{background:#c4570a}}.pill.sS3{{background:#9a7b00}}.pill.sS4{{background:#4d6f6f}}.pill.stopen{{background:#a31515}}.pill.stdone{{background:#2e7d32}}
.card table{{border-collapse:collapse;width:100%;font-size:13.5px}}.card th{{text-align:left;width:210px;vertical-align:top;padding:5px 12px;color:#456}}.card td{{padding:5px 12px;border-top:1px solid #eef3f3}}
.none{{display:none;padding:14px;color:#456}}footer{{padding:14px 24px;color:#456;font-size:12.5px}}</style></head><body>
<header><h1>Defect register - FaceDetectAPI</h1><p>Written from <code>DEFECT-REGISTER.csv</code> on {datetime.date.today().isoformat()}; the csv is the source, change it there and run <code>build_register_html.py</code>. Open a row to read the cause and the prevention.</p></header>
<div class="wrap"><div class="tiles">{tiles}</div>
<div class="bar"><input id="q" placeholder="Search id or title"><select id="s"><option value="">All severities</option>{sev_opts}</select><select id="t"><option value="">All statuses</option>{status_opts}</select></div>
<div id="list">{''.join(cards)}</div><div class="none" id="none">No defect matches.</div></div>
<footer>Severity: S1 blocks use, S2 serious, S3 moderate, S4 minor. A release cannot go with an open S1 or S2.</footer>
<script>var q=document.getElementById('q'),s=document.getElementById('s'),t=document.getElementById('t');function f(){{var n=0;document.querySelectorAll('.card').forEach(function(c){{var ok=(!q.value||c.dataset.text.indexOf(q.value.toLowerCase())>-1)&&(!s.value||c.dataset.sev===s.value)&&(!t.value||c.dataset.status===t.value);c.style.display=ok?'':'none';if(ok)n++;}});document.getElementById('none').style.display=n?'none':'block';}}[q,s,t].forEach(function(e){{e.addEventListener('input',f);}});</script></body></html>"""
open("DEFECT-REGISTER.html", "w", encoding="utf-8", newline="\n").write(page)
print("ok", len(rows))
