from tcommon import *

# WF-03 Dashboard (T-D1: one menu entry "Dashboard" = landing page; the KPI Dashboard is merged in). States as in the wireframe plus the suspended variant (P-D4).
filters = ('<div class="toolbar" style="border:0;padding:0 0 16px"><select class="select" aria-label="Period"><option>Today</option><option>This week</option><option selected>This month</option></select>'
           '<select class="select" aria-label="Gate"><option>All gates</option><option>Pune Plant - Gate 1</option><option>Pune Plant - Gate 2</option><option>Chennai Plant</option></select>'
           '<span class="muted" style="font-size:var(--fs-2)">December 2026 · data to 05-Dec 10:00</span></div>')
tl = tiles(kpi('Checks this month', '186,400', 'a check of several photos counts as one (P-D6)', 'activity'), kpi('Spoof attempts blocked', '1,142', 'photo or screen attempts stopped', 'shield', 'warn'),
           kpi('Response time p95', '212 ms', 'target 250 ms · met', 'clock', 'ok'), kpi('Refused (all reasons)', '3,906', '2.1% of checks', 'ban'))
hours = ['07', '08', '09', '10', '11', '12', '13', '14', '15', '16', '17', '18']
avg = [138, 152, 171, 149, 144, 160, 158, 147, 142, 155, 163, 140]
p95 = [196, 214, 235, 205, 198, 221, 217, 203, 199, 212, 226, 194]
refusals = hbars([('HEAD_TURNED_AWAY', 41, '41%'), ('FACE_TOO_SMALL', 27, '27%'), ('LOW_LIGHT', 14, '14%'), ('SPOOF_SUSPECTED', 10, '10%'), ('MULTIPLE_FACES', 8, '8%')])
mix = donut([('Verified', 78, 'var(--success-default)'), ('Passers-by filtered', 12, 'var(--primary-300)'), ('No match', 6, 'var(--warning-default)'), ('Spoof blocked', 4, 'var(--danger-default)')])
allow = meter(round(USED / ALLOWANCE * 100), 'Allowance used', f'{USED:,} of {ALLOWANCE:,} checks this month. A warning at 80% is a suggestion [S].')
graph = (SUSPENDED + VIEWER_NOTE + head('Dashboard', 'How the gates are performing. Each graph can be read as a table and exported as CSV.', switch('graph')) + filters + tl +
         '<div class="g2" style="margin-bottom:24px">' + card('Outcome mix', mix) + card('Refusals by reason', refusals, 'Share per reason code') + '</div>'
         '<div class="g2">' + card('Response time over time', line([('Average', avg), ('p95', p95)], hours, 300, 250, ' ms · hours of 05-Dec', tlabel='target 250 ms'), '250 ms target line') + card('Allowance', allow) + '</div>')
tab = (VIEWER_NOTE + head('Dashboard', 'The same numbers as a table.', switch('table')) + filters + card('Outcome mix', table(['Outcome', 'num:Share'], [['Verified', '78%'], ['Passers-by filtered', '12%'], ['No match', '6%'], ['Spoof blocked', '4%']])) +
       '<div style="height:24px"></div>' + card('Response time over time', table(['Hour', 'num:Average (ms)', 'num:p95 (ms)'], [[h + ':00', str(a), str(b)] for h, a, b in zip(hours, avg, p95)])) +
       '<div style="height:24px"></div>' + card('Refusals by reason', table(['Reason code', 'num:Share'], [['HEAD_TURNED_AWAY', '41%'], ['FACE_TOO_SMALL', '27%'], ['LOW_LIGHT', '14%'], ['SPOOF_SUSPECTED', '10%'], ['MULTIPLE_FACES', '8%']])))
nodata = head('Dashboard', 'How the gates are performing.') + card('', empty('No checks yet', 'The figures appear as soon as the first device sends a check. Create an API key and connect a terminal first.',
         '<a class="btn btn-primary adm-only" href="HF-TEN-12-api-keys.html">Go to API Keys</a>'))
main = crumbs('Dashboard') + views(**{'main': graph, 'table-view': tab, 'no-data-yet': nodata})
js = VIEWER_JS + SUSPENDED_JS + GO_JS + r"""
window.onState=function(s,v){susp(s==='tenant-suspended');};"""
page('HF-TEN-03-tenant-dashboard.html', 'Dashboard', 'tenant-dashb', sid('03'), 'wf-03-tenant-dashboard.html',
     states(('main', 'Dashboard'), ('table-view', 'Graph switched to table'), ('no-data-yet', 'No data yet'), ('tenant-suspended', 'Tenant suspended (P-D4)', 'main')), main, '', js,
     desc='Dashboard (landing page, T-D1): checks, outcome mix, refusals, response time and allowance; graph or table; suspended variant (P-D4).')
