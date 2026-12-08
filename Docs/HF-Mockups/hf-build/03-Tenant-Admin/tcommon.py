"""tcommon.py - shared sample data, small charts and the Viewer rule for the Tenant Admin (TEN) set.
One set of people, numbers and dates for every TEN page (tenant ABC Industries TEN-001, demo date 2026-12-05).
Sample numbers are illustrative."""
from hfkit import *

TENANT = 'ABC Industries'
ALLOWANCE = 300000          # monthly allowance shown as a planning figure (CQ-related, illustrative)
USED = 186400               # checks so far this month (illustrative)

GROUPS = [('Pune Plant - Gate 1', 212, 'Active'), ('Pune Plant - Gate 2', 188, 'Active'), ('Chennai Plant', 164, 'Active'),
          ('Head Office', 96, 'Active'), ('Contractors', 41, 'Active')]
EMPLOYEES = [  # id, name, group, state
    ('E-1001', 'Asha Verma', 'Pune Plant - Gate 1', 'Active'), ('E-1002', 'Rahul Menon', 'Pune Plant - Gate 1', 'Active'),
    ('E-1003', 'Sneha Kulkarni', 'Pune Plant - Gate 2', 'Active'), ('E-1004', 'Imran Qureshi', 'Chennai Plant', 'Active'),
    ('E-1005', 'Priya Nair', 'Chennai Plant', 'Active'), ('E-1006', 'Karan Desai', 'Contractors', 'Active'),
    ('E-1007', 'Divya Rao', 'Head Office', 'Deactivated'), ('E-1008', 'Tarun Bose', 'Head Office', 'Active')]
KEYS = [('fdk_8f2a', 'Pune gate 1 terminal', 120, 'Active', 'Today, 09:41'), ('fdk_c41d', 'Chennai gate terminal', 120, 'Active', 'Today, 09:38'),
        ('fdk_77e1', 'Sandbox test key', 30, 'Revoked', '28-Nov-2026')]
USERS = [('Meera Nair', 'meera.nair@abc-industries.example', 'Administrator', 'Registered'),
         ('Rohan Iyer', 'rohan.iyer@abc-industries.example', 'Viewer', 'Registered'),
         ('Kavita Joshi', 'kavita.joshi@abc-industries.example', 'Viewer', 'Not registered yet')]

# The Viewer rule (T-D9): a Viewer reads Dashboard, Usage, Audit log and Accuracy and speed and changes nothing.
# Anything that changes data carries class "adm-only"; for a Tenant Viewer it is hidden and a read-only note shows.
VIEWER_JS = r"""
(function(){var r=(A.user&&A.user.roles)||[];
 if(r.indexOf('Tenant Viewer')>=0){[].forEach.call(document.querySelectorAll('.adm-only'),function(e){e.style.display='none'});
  [].forEach.call(document.querySelectorAll('.viewer-note'),function(e){e.hidden=false});}})();
"""
VIEWER_NOTE = '<div class="viewer-note" hidden>' + '<div class="alert info">' + ic('eye') + '<div><b>Read only</b>You are signed in as a Viewer. You can read this page and export it; you cannot change anything (T-D9).</div></div><div style="height:16px"></div></div>'

SUSPENDED = ('<div class="alert warning" id="suspBanner" hidden>' + ic('ban') + '<div><b>This tenant is suspended</b>'
             'The platform administrator suspended ' + TENANT + '. Its administrators can sign in and read everything here, but nothing can be changed and device calls are stopped (P-D4).</div></div>')
SUSPENDED_JS = r"""
function susp(on){var b=$('suspBanner');if(b)b.hidden=!on;[].forEach.call(document.querySelectorAll('.adm-only'),function(e){e.style.opacity=on?'.45':'';e.style.pointerEvents=on?'none':''});}
"""


def switch(on):
    """Graph / Table switch + CSV button (P-D9: exports are CSV). on = 'graph' or 'table'."""
    g, t = ('btn-primary', 'btn-neutral') if on == 'graph' else ('btn-neutral', 'btn-primary')
    return (f'<div style="display:flex;gap:8px;flex-wrap:wrap"><button class="btn sm {g}" type="button" data-go="main">Graph</button>'
            f'<button class="btn sm {t}" type="button" data-go="table-view">Table</button>'
            f'<button class="btn sm btn-outline" type="button" data-csv="1">{ic("download")} Export CSV</button></div>')


GO_JS = r"""
document.addEventListener('click',function(e){var g=e.target.closest('[data-go]');if(g)A.state(g.dataset.go);
 var c=e.target.closest('[data-csv]');if(c)A.toast('success','CSV exported','The table is downloaded as a CSV file that opens in Excel (P-D9).');});
"""


def meter(pct, label, sub=''):
    tone = 'var(--danger-default)' if pct >= 95 else 'var(--warning-default)' if pct >= 80 else 'var(--primary-600)'
    return (f'<div><div style="display:flex;justify-content:space-between;font-size:var(--fs-2)"><b>{label}</b><span>{pct}%</span></div>'
            f'<div style="height:12px;background:var(--neutral-100);border-radius:6px;margin:6px 0"><div style="width:{pct}%;height:12px;background:{tone};border-radius:6px"></div></div>'
            f'<span class="muted" style="font-size:var(--fs-1)">{sub}</span></div>')


def hbars(rows):
    """rows: (label, pct, text)"""
    return '<div style="display:grid;gap:10px">' + ''.join(
        f'<div><div style="display:flex;justify-content:space-between;font-size:var(--fs-2)"><span class="mono">{a}</span><span>{t}</span></div>'
        f'<div style="height:10px;background:var(--neutral-100);border-radius:5px"><div style="width:{p}%;height:10px;background:var(--primary-500);border-radius:5px"></div></div></div>'
        for a, p, t in rows) + '</div>'


def donut(parts):
    """parts: (label, pct, colour var)"""
    import math
    r, c, off, segs, leg = 54, 2 * math.pi * 54, 0.0, '', ''
    for lab, p, col in parts:
        ln = c * p / 100
        segs += f'<circle cx="70" cy="70" r="{r}" fill="none" stroke="{col}" stroke-width="22" stroke-dasharray="{ln:.1f} {c - ln:.1f}" stroke-dashoffset="{-off:.1f}" transform="rotate(-90 70 70)"/>'
        off += ln
        leg += f'<li style="display:flex;gap:8px;align-items:center"><span style="width:12px;height:12px;border-radius:2px;background:{col}"></span>{lab} <b>{p}%</b></li>'
    return (f'<div style="display:flex;gap:24px;align-items:center;flex-wrap:wrap"><svg width="140" height="140" viewBox="0 0 140 140" role="img" aria-label="Outcome mix">{segs}</svg>'
            f'<ul style="list-style:none;margin:0;padding:0;display:grid;gap:6px;font-size:var(--fs-2)">{leg}</ul></div>')


def line(series, xs, ymax, target=None, unit='', w=560, h=200, colours=('var(--primary-600)', 'var(--secondary-400)', 'var(--danger-default)'), tlabel=''):
    """series: [(name, [values])]; xs: x labels; target: a horizontal line."""
    L, B, T, R = 40, 28, 10, 10
    iw, ih = w - L - R, h - T - B
    X = lambda i: L + iw * i / max(1, len(xs) - 1)
    Y = lambda v: T + ih * (1 - v / ymax)
    s = ''.join(f'<line x1="{L}" x2="{w - R}" y1="{Y(ymax * k / 4):.1f}" y2="{Y(ymax * k / 4):.1f}" stroke="var(--stroke-100)"/><text x="{L - 6}" y="{Y(ymax * k / 4) + 4:.1f}" font-size="10" text-anchor="end" fill="var(--text-muted)">{round(ymax * k / 4, 2):g}</text>' for k in range(5))
    s += ''.join(f'<text x="{X(i):.1f}" y="{h - 8}" font-size="10" text-anchor="middle" fill="var(--text-muted)">{x}</text>' for i, x in enumerate(xs) if i % max(1, len(xs) // 8) == 0 or i == len(xs) - 1)
    if target is not None:
        s += f'<line x1="{L}" x2="{w - R}" y1="{Y(target):.1f}" y2="{Y(target):.1f}" stroke="var(--danger-default)" stroke-dasharray="5 4"/><text x="{w - R}" y="{Y(target) - 4:.1f}" font-size="10" text-anchor="end" fill="var(--danger-default)">{tlabel}</text>'
    leg = ''
    for k, (nm, vals) in enumerate(series):
        pts = ' '.join(f'{X(i):.1f},{Y(v):.1f}' for i, v in enumerate(vals))
        s += f'<polyline points="{pts}" fill="none" stroke="{colours[k]}" stroke-width="2.5"/>'
        leg += f'<span style="display:inline-flex;gap:6px;align-items:center;margin-right:14px"><span style="width:14px;height:3px;background:{colours[k]}"></span>{nm}</span>'
    return f'<svg viewBox="0 0 {w} {h}" width="100%" role="img" aria-label="Line chart">{s}</svg><div style="font-size:var(--fs-1);color:var(--text-muted)">{leg}{unit}</div>'


def stacked(rows):
    """rows: (step, ms, colour)"""
    tot = sum(r[1] for r in rows)
    bar = ''.join(f'<div title="{a} {b} ms" style="width:{b / tot * 100:.1f}%;background:{c};height:28px"></div>' for a, b, c in rows)
    leg = ''.join(f'<li style="display:flex;gap:8px;align-items:center"><span style="width:12px;height:12px;border-radius:2px;background:{c}"></span>{a} <b>{b} ms</b></li>' for a, b, c in rows)
    return f'<div style="display:flex;border-radius:4px;overflow:hidden">{bar}</div><ul style="list-style:none;margin:12px 0 0;padding:0;display:grid;grid-template-columns:repeat(3,1fr);gap:6px;font-size:var(--fs-2)">{leg}</ul><p class="muted" style="font-size:var(--fs-1)">Total {tot} ms on average.</p>'


def empty(title, body, action=''):
    return f'<div style="text-align:center;padding:40px 20px">{ic("info")}<h3 style="margin:8px 0 4px">{title}</h3><p class="muted" style="margin:0 0 12px">{body}</p>{action}</div>'


def status_badge(s):
    return badge(s, {'Active': 'b-success', 'Registered': 'b-success', 'Deactivated': 'b-neutral', 'Revoked': 'b-danger', 'Not registered yet': 'b-warning', 'Pending': 'b-warning'}.get(s, 'b-neutral'))
