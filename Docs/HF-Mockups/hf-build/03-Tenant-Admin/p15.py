from tcommon import *

# WF-15 Tenant Usage. Same numbers as the platform usage report (FR-010.2). P-D6: a check of several photos counts as one check; photos received are recorded too. P-D9: export is CSV.
days = [('05-Dec-2026', 4812, 14436), ('04-Dec-2026', 7460, 22380), ('03-Dec-2026', 7391, 22173), ('02-Dec-2026', 7518, 22554), ('01-Dec-2026', 7203, 21609)]
rows = [[d, f'{c:,}', f'{p:,}'] for d, c, p in days]
pct = round(USED / ALLOWANCE * 100)
meter_card = card('Allowance this month', meter(pct, 'Checks used', f'{USED:,} of {ALLOWANCE:,} checks. A warning at 80% is a suggestion [S].'))
lst = (VIEWER_NOTE + head('Usage', 'Checks against the monthly allowance.', '<button class="btn btn-outline" type="button" id="exp">' + ic('download') + ' Export CSV</button>') + meter_card +
       '<div style="height:24px"></div>' + card('Checks per day', table(['Day', 'num:Checks (billable)', 'num:Photos received'], rows),
       'A check of several photos counts as one check; the photos received are recorded too (P-D6). Same numbers as the platform usage report.', pad=False))
none = head('Usage', 'Checks against the monthly allowance.') + card('', empty('No usage yet', 'Usage appears here after the first check. The allowance is ' + f'{ALLOWANCE:,}' + ' checks a month.'))
main = crumbs('Usage') + views(**{'main': lst, 'no-usage-yet': none})
js = VIEWER_JS + r"""$('exp') && ($('exp').onclick=function(){A.toast('success','CSV exported','Figures for the chosen period are downloaded as CSV (P-D9).')});"""
page('HF-TEN-15-tenant-usage.html', 'Tenant Usage', 'tenant-usage', sid('15'), 'wf-15-tenant-usage.html',
     states(('main', 'Tenant Usage'), ('no-usage-yet', 'No usage yet')), main, '', js, desc='Checks per day against the monthly allowance; export as CSV (P-D9); a multi-photo check counts as one (P-D6).')
