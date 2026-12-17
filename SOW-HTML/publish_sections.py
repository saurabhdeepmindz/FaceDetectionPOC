"""
Copies the document sets that are not part of the FRD site into the site folder, turns Markdown into HTML pages,
and writes the landing page with a left menu and a right panel that lists the links of the chosen item.

Run:  python SOW-HTML/publish_sections.py     (after publish.py; deploy.bat runs both)

What is copied (copies only, edit the documents in Docs/, never the copies):
  Customer testing, LLD (epic low-level designs), Modules, Reports, Project structure, Pipeline.
What is never copied: secret files and folders (testing-keys, .env, keys), pseudo-code and source files
(.py .ts .tsx .js .json .csv .log), Word copies of pages that already have an HTML page.
Safety stop: if a copied file holds something that looks like a real API key or a private key, nothing is published.
"""
import html
import json
import os
import re
import shutil
import sys

import markdown

HERE = os.path.dirname(os.path.abspath(__file__))
DOCS = os.path.abspath(os.path.join(HERE, "..", "Docs"))
ALLOWED = {".html", ".md", ".png", ".svg", ".jpg", ".jpeg", ".xlsx", ".pdf", ".docx", ".py"}
NEVER_DIRS = {"testing-keys", "__pycache__", ".git", "node_modules", "_build", "wireframes-src", "pseudo-code"}
NEVER_NAMES = {".env", ".env.local", "project-status.md"}
SECRET = re.compile(r"fdk_[A-Za-z0-9]{24,}|-----BEGIN [A-Z ]*PRIVATE KEY-----|sk-[A-Za-z0-9]{32,}")
CSS = """body{font:15px/1.55 system-ui,Segoe UI,Arial,sans-serif;color:#1b2a2f;background:#f6f8f9;margin:0}
main{max-width:1000px;margin:0 auto;padding:32px 24px 64px;background:#fff;min-height:100vh}
h1{font-size:26px;color:#00646b;border-bottom:3px solid #00646b;padding-bottom:8px}h2{font-size:20px;margin-top:32px;color:#00646b}
table{border-collapse:collapse;width:100%;margin:12px 0;font-size:14px}th,td{border:1px solid #cfd8dc;padding:6px 10px;text-align:left;vertical-align:top}
th{background:#e6f1f2}code{background:#eef2f3;padding:1px 4px;border-radius:3px;font-size:13px}pre{background:#eef2f3;padding:10px;overflow:auto}li{margin:4px 0}"""

# key, menu title, description, [source folders under Docs], filter for which files, site folder
SECTIONS = [
    ("customer-testing", "Customer testing", "The steps a customer follows to test the service, the checklist (with the API address and body of every step), the helper script and the results of the test runs.", ["customer-testing"], "Customer-Testing"),
    ("lld", "LLD (low-level designs)", "The low-level design of each epic: what is built, where, and how it is tested.", ["Epics/_work"], "LLD"),
    ("modules", "Modules", "Per module (API, LGN, PLT, SEC, TEN): epics, stories, sub-tasks, test cases, traceability and coverage.", ["modules"], "Modules"),
    ("reports", "Reports", "Gap analysis, recommendations, picture check, defect trends and security defect reports.", ["reports"], "Reports"),
    ("project-structure", "Project structure", "How the code is organised: folders, layers, rules and the check that enforces them.", ["ProjectStructure"], "ProjectStructure"),
    ("aws", "Cloud deployment (AWS and Azure)", "Step-by-step guides to deploy FDAPI on AWS (Mumbai) and on Azure (Central India), each with a checklist workbook.", ["AWS-Cloud-Deployment"], "AWS-Cloud-Deployment"),
    ("releases", "Releases", "Release notes, sprint papers, test results and defect reports of every release, newest last.", ["releases"], "Releases"),
    ("pipeline", "Pipeline status", "Which epics are built, partly built or pending, and what is next.", ["Pipeline"], "Pipeline"),
]
# the pages that were on the site before (the cards of the old landing page)
EXISTING = [
    ("frd", "Feature list (FRD)", "Features in plain language with a technical description, workflows, information architecture and the questions for ABC.", [("Open the FRD site", "FRD/index.html")]),
    ("hld", "High-level design (HLD)", "How FDAPI is built and hosted: architecture, computer-vision models, live-person design, security, deployment and data.", [("Open the HLD site", "HLD/index.html"), ("HLD annexes A to G (gap analysis, models and licences, data model, API contract, validation plan, capacity, security and privacy)", "HLD/annexes/index.html")]),
    ("api", "API documentation (Swagger)", "The admin API and the recognition API as generated from the code.", [("Open the API pages", "openapi/index.html")]),
    ("mockups", "High-fidelity mockups", "Clickable screens of the sign-in, platform administrator and tenant administrator areas, with every state.", [("Open the mockups", "HF-Mockups/index.html")]),
    ("design", "System design", "Visual style guide for the admin console wireframes.", [("Open system design", "system-design/index.html")]),
]


def title_of(path, text):
    if path.endswith(".html"):
        m = re.search(r"<h1[^>]*>(.*?)</h1>", text, re.S) or re.search(r"<title[^>]*>(.*?)</title>", text, re.S)
        if m:
            return html.unescape(re.sub(r"<[^>]+>", "", m.group(1))).strip()[:140]
    elif path.endswith(".md"):
        m = re.match(r"\s*#\s+(.+)", text)
        if m:
            return m.group(1).strip()[:140]
    return os.path.splitext(os.path.basename(path))[0].replace("-", " ").replace("_", " ")


def render_md(text, title):
    text = re.sub(r"\]\(([^)#\s]+)\.md(#[^)]*)?\)", lambda m: "](" + m.group(1) + ".html" + (m.group(2) or "") + ")", text)
    body = markdown.markdown(text, extensions=["tables", "sane_lists", "fenced_code"])
    return ('<!DOCTYPE html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>{html.escape(title)}</title><style>{CSS}</style></head><body><main>{body}</main></body></html>\n')


def copy_section(sources, dst_name):
    dst = os.path.join(HERE, dst_name)
    if os.path.isdir(dst):
        shutil.rmtree(dst)
    files = []
    for src in sources:
        root = os.path.join(DOCS, src)
        for d, dirs, names in os.walk(root):
            dirs[:] = sorted(x for x in dirs if x not in NEVER_DIRS and not x.startswith("."))
            for n in sorted(names):
                ext = os.path.splitext(n)[1].lower()
                if n in NEVER_NAMES or n.startswith("~$") or ext not in ALLOWED:
                    continue
                full = os.path.join(d, n)
                rel = os.path.relpath(full, root).replace(os.sep, "/")
                if src == "Epics/_work" and not (n.startswith("LLD-") and ext in (".html", ".md")):
                    continue  # only the low-level designs of the epic working folders
                if ext == ".docx" and os.path.exists(os.path.splitext(full)[0] + ".html"):
                    continue  # the page exists, skip the Word copy
                if ext == ".py" and src != "customer-testing":
                    continue  # pseudo-code is not published
                if ext == ".md" and os.path.exists(os.path.splitext(full)[0] + ".html"):
                    continue  # the HTML twin is published
                files.append((full, rel))
    items = []
    for full, rel in files:
        out_rel = rel[:-3] + ".html" if rel.endswith(".md") else rel
        out = os.path.join(dst, out_rel)
        os.makedirs(os.path.dirname(out), exist_ok=True)
        if full.endswith((".html", ".md", ".py")):
            text = open(full, encoding="utf-8", errors="replace").read()
            if SECRET.search(text):
                sys.exit(f"STOP: {full} looks like it holds a key or a private key. Nothing was published.")
            title = title_of(full, text)
            if full.endswith(".md"):
                open(out, "w", encoding="utf-8").write(render_md(text, title))
            else:
                shutil.copy2(full, out)
        else:
            if os.path.getsize(full) > 8_000_000:
                continue
            shutil.copy2(full, out)
            title = os.path.basename(full)
        items.append((out_rel, title))
    return items


def group_of(key, rel):
    parts = rel.split("/")
    if key == "modules":
        return " / ".join(parts[:2]) if len(parts) > 2 else (parts[0] if len(parts) > 1 else "Overview")
    if key == "lld":
        return "Epic low-level designs"
    return parts[0] if len(parts) > 1 else "Main"


def main():
    menu = []
    for key, title, desc, links in EXISTING:
        menu.append({"id": key, "title": title, "desc": desc, "groups": [{"name": "", "links": [{"t": t, "h": h} for t, h in links]}]})
    total = 0
    for key, title, desc, sources, folder in SECTIONS:
        items = copy_section(sources, folder)
        total += len(items)
        groups = {}
        for rel, t in items:
            groups.setdefault(group_of(key, rel), []).append({"t": t, "h": f"{folder}/{rel}"})
        order = sorted(groups, key=lambda g: (g not in ("Main", "Overview", "Epic low-level designs"), [int(x) if x.isdigit() else x for x in re.split(r"(\d+)", g)]))
        menu.append({"id": key, "title": title, "desc": desc, "groups": [{"name": g, "links": sorted(groups[g], key=lambda x: x["h"])} for g in order]})
        print(f"{title}: {len(items)} files -> {folder}/")
    page = LANDING.replace("__MENU__", json.dumps(menu, ensure_ascii=False).replace("</", "<\\/"))
    open(os.path.join(HERE, "index.html"), "w", encoding="utf-8").write(page)
    print("landing page written;", total, "files published in the new sections")


LANDING = """<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>ABC FDAPI: documents</title><meta name="robots" content="noindex,nofollow">
<style>
*{box-sizing:border-box}body{margin:0;background:#F5F5F5;color:#171717;font:15px/1.5 system-ui,sans-serif}
header{background:#00646B;color:#fff;padding:18px 24px}header h1{margin:0;font-size:22px}header div{opacity:.9;font-size:14px}.s{height:6px;background:linear-gradient(90deg,#F2B705 0 33%,#22B7BF 33% 66%,#04939A 66%)}
.layout{display:flex;min-height:calc(100vh - 90px)}
nav{width:290px;flex:none;background:#fff;border-right:1px solid #D9D9D9;padding:12px 0;overflow:auto}
nav a{display:block;padding:9px 20px;color:#171717;text-decoration:none;border-left:4px solid transparent;font-weight:500}
nav a:hover{background:#eef6f6}nav a.on{background:#e3f2f3;border-left-color:#00646B;color:#00646B;font-weight:700}
nav .h{padding:14px 20px 4px;font-size:12px;letter-spacing:.06em;text-transform:uppercase;color:#555}
nav .n{float:right;color:#777;font-size:12px;font-weight:400}
main{flex:1;padding:24px 32px;max-width:1100px}
main h2{margin:0 0 4px;color:#00646B}main p.d{margin:0 0 18px;color:#404040}
.g{background:#fff;border:1px solid #D9D9D9;border-radius:8px;margin:0 0 14px}.g>summary{cursor:pointer;padding:10px 16px;font-weight:600;color:#00646B}
.g ul{margin:0;padding:4px 16px 12px 36px}.g li{margin:3px 0}a{color:#00646B}
.f{background:#fff;border:1px solid #D9D9D9;border-radius:8px;padding:6px 16px;margin:0 0 14px}
input{width:100%;padding:9px 12px;border:1px solid #bbb;border-radius:6px;margin:0 0 16px;font:inherit}
footer{color:#404040;font-size:13px;padding:14px 24px}
@media(max-width:760px){.layout{flex-direction:column}nav{width:auto;border-right:0;border-bottom:1px solid #D9D9D9}}
</style></head><body>
<header><h1>FaceDetectAPI (FDAPI) for ABC</h1><div>Deepmindz Innovations: documents for review</div></header><div class="s"></div>
<div class="layout"><nav id="nav" aria-label="Documents"></nav><main id="panel" tabindex="-1"></main></div>
<footer>Confidential: for ABC and Deepmindz only</footer>
<script>
var MENU=__MENU__;
var nav=document.getElementById('nav'),panel=document.getElementById('panel');
function count(m){var n=0;m.groups.forEach(function(g){n+=g.links.length});return n}
function show(id){
  var m=MENU.filter(function(x){return x.id===id})[0]||MENU[0];
  Array.prototype.forEach.call(nav.querySelectorAll('a'),function(a){a.classList.toggle('on',a.dataset.id===m.id)});
  panel.innerHTML='';
  var h=document.createElement('h2');h.textContent=m.title;panel.appendChild(h);
  var p=document.createElement('p');p.className='d';p.textContent=m.desc;panel.appendChild(p);
  var total=count(m);
  if(total>12){var q=document.createElement('input');q.type='search';q.placeholder='Filter the '+total+' links';q.setAttribute('aria-label','Filter links');panel.appendChild(q);q.oninput=function(){filter(q.value.toLowerCase())}}
  m.groups.forEach(function(g,i){
    var box=document.createElement(g.name?'details':'div');box.className=g.name?'g':'f';
    if(g.name){var s=document.createElement('summary');s.textContent=g.name+' ('+g.links.length+')';box.appendChild(s);if(m.groups.length<=3||i===0)box.open=true}
    var ul=document.createElement('ul');ul.style.listStyle=g.name?'disc':'none';if(!g.name)ul.style.padding='4px 0 8px 0';
    g.links.forEach(function(l){var li=document.createElement('li');var a=document.createElement('a');a.href=l.h;a.textContent=l.t;a.target='_blank';a.rel='noopener';li.appendChild(a);ul.appendChild(li)});
    box.appendChild(ul);panel.appendChild(box)});
}
function filter(t){Array.prototype.forEach.call(panel.querySelectorAll('li'),function(li){li.style.display=li.textContent.toLowerCase().indexOf(t)>-1?'':'none'});
  Array.prototype.forEach.call(panel.querySelectorAll('details'),function(d){var any=Array.prototype.some.call(d.querySelectorAll('li'),function(li){return li.style.display!=='none'});d.style.display=any?'':'none';if(t&&any)d.open=true})}
var heads={frd:'Design papers',customer_testing:'Testing and delivery'};
MENU.forEach(function(m,i){
  if(i===0){var h=document.createElement('div');h.className='h';h.textContent='Design and releases';nav.appendChild(h)}
  if(m.id==='customer-testing'){var h2=document.createElement('div');h2.className='h';h2.textContent='Testing, design detail and status';nav.appendChild(h2)}
  var a=document.createElement('a');a.href='#'+m.id;a.dataset.id=m.id;a.textContent=m.title;
  var c=count(m);if(c>1){var n=document.createElement('span');n.className='n';n.textContent=c;a.appendChild(n)}
  a.onclick=function(e){e.preventDefault();location.hash=m.id;show(m.id)};nav.appendChild(a)});
window.onhashchange=function(){show(location.hash.slice(1))};
show(location.hash.slice(1)||MENU[0].id);
</script></body></html>
"""

if __name__ == "__main__":
    main()
