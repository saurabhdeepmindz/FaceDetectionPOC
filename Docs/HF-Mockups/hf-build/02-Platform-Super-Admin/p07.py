from hfkit import *

# WF-07 Platform Usage Report (HF-PLT-07). P-D6: a check of several photos counts once; photos received are shown too.
# P-D9: export is CSV, which opens in Excel. Figures are the same as the Platform Overview (TEN-001..TEN-007).
CSS = '[hidden]{display:none!important}'
DATA = [  # name, code, matched, not matched, refused, spoof, photos received
    ('ABC Industries', 'TEN-001', 241200, 9800, 5900, 1500, 612400),
    ('Northwind Logistics', 'TEN-002', 104900, 4100, 2700, 600, 268500),
    ('Sahyadri Textiles', 'TEN-003', 39200, 1500, 1000, 200, 97800),
    ('Kaveri Pharma', 'TEN-004', 90100, 3400, 2100, 450, 231900),
    ('Lotus Retail', 'TEN-007', 29300, 1100, 700, 100, 74200),
    ('Orion Steel (suspended)', 'TEN-005', 0, 0, 0, 0, 0)]
f = lambda n: f'{n:,}'
rows, tot = [], [0] * 6
for n, c, m, nm, r, sp, ph in DATA:
    ch = m + nm + r + sp
    rows.append([f'<b>{n}</b> <span class="muted mono">{c}</span>', f(ch), f(m), f(nm), f(r), f(sp), f(ph)])
    for i, v in enumerate((ch, m, nm, r, sp, ph)):
        tot[i] += v
rows.append('<tr style="font-weight:600"><td>All tenants</td>' + ''.join(f'<td class="num">{f(v)}</td>' for v in tot) + '</tr>')
heads = ['Tenant', 'num:Checks', 'num:Matched', 'num:Not matched', 'num:Refused', 'num:Spoof', 'num:Photos received']
toolbar = ('<div class="toolbar"><select class="select" id="per" aria-label="Period"><option>This month (1-5 Dec 2026)</option><option>November 2026</option><option>October 2026</option><option>Choose dates...</option></select>'
           '<select class="select" id="ten" aria-label="Tenant"><option>All tenants</option>' + ''.join(f'<option>{n}</option>' for n, *_ in DATA) + '</select>'
           '<button class="btn btn-outline" type="button" id="exp" style="margin-left:auto">' + ic('download') + ' Export CSV</button></div>')
bc = crumbs(('Platform Overview', 'HF-PLT-02-platform-overview.html'), 'Platform Usage Report')
hd = head('Platform Usage Report', 'Checks per tenant in a period, split by outcome. Invoicing happens outside the product.')
note = alert('info', 'How checks are counted (P-D6)', 'A check of several photos counts as one check. The photos received are recorded too and shown in the last column. The export is a CSV file that opens in Excel (P-D9).', 'info')
empty = card('', toolbar + '<div style="text-align:center;padding:32px 12px">' + ic('calendar') + '<h2 style="margin:12px 0 4px">No checks in this period</h2><p class="muted">No tenant made a check between the selected dates. Choose another period.</p></div>', pad=False)
main = bc + hd + views(**{'main': note + '<div style="height:16px"></div>' + card('', toolbar + table(heads, rows), pad=False), 'no-data-for-period': empty})
js = r"""
$('exp').onclick=function(){A.toast('success','CSV export ready','platform-usage-2026-12.csv opens in Excel.')};
$('per').onchange=function(){if(this.value==='October 2026')A.state('no-data-for-period')};
window.onState=function(s,v){};
"""
page('HF-PLT-07-platform-usage-report.html', 'Platform Usage Report', 'platform-usa', sid('07'), 'wf-07-platform-usage-report.html',
     states(('main', 'Platform Usage Report'), ('no-data-for-period', 'No data for period')), main, '', js, css=CSS,
     desc='Checks per tenant and outcome for a period, photos received, CSV export (P-D6, P-D9).')
