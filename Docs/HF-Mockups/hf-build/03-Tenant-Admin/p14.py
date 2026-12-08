from tcommon import *

# WF-14 Audit Log Viewer. T-D4: logs kept 3 months, the same for on-premise until ABC says otherwise. T-D6: after a deletion only the employee ID remains. Viewer may read.
LOG = [('05-Dec 09:41:07', 'fdk_8f2a', 'E-1001', 'Pune Plant - Gate 1', 'Verified', '-', '0.91', '186 ms'),
       ('05-Dec 09:40:52', 'fdk_8f2a', 'E-1002', 'Pune Plant - Gate 1', 'Verified', '-', '0.88', '173 ms'),
       ('05-Dec 09:39:18', 'fdk_c41d', '-', 'Chennai Plant', 'Refused', 'HEAD_TURNED_AWAY', '-', '94 ms'),
       ('05-Dec 09:38:44', 'fdk_c41d', 'E-1004', 'Chennai Plant', 'Verified', '-', '0.93', '201 ms'),
       ('05-Dec 09:36:03', 'fdk_8f2a', '-', 'Pune Plant - Gate 1', 'Spoof blocked', 'SPOOF_SUSPECTED', '-', '118 ms'),
       ('05-Dec 09:35:29', 'fdk_8f2a', 'E-1099', 'Pune Plant - Gate 2', 'Verified', '-', '0.86', '212 ms')]
tone = {'Verified': 'b-success', 'Refused': 'b-warning', 'Spoof blocked': 'b-danger'}
rows = [[f'<a href="#detail-panel-for-one-check" data-open="detM">{t}</a>', f'<span class="mono">{k}</span>', f'<span class="mono">{e}</span>' + (' <small>deleted employee, ID only (T-D6)</small>' if e == 'E-1099' else ''), g, badge(o, tone[o]), f'<span class="mono">{r}</span>', s, ms]
        for t, k, e, g, o, r, s, ms in LOG]
filters = ('<div class="toolbar"><input class="input" type="datetime-local" value="2026-12-05T00:00" aria-label="From"><input class="input" type="datetime-local" value="2026-12-05T23:59" aria-label="To">'
           '<input class="input" placeholder="Employee ID" aria-label="Employee ID" style="width:150px"><select class="select" aria-label="Group"><option>All groups</option>' + ''.join(f'<option>{g[0]}</option>' for g in GROUPS) + '</select>'
           '<select class="select" aria-label="Outcome"><option>All outcomes</option><option>Verified</option><option>Refused</option><option>Spoof blocked</option></select>'
           '<input class="input mono" placeholder="Reason code" aria-label="Reason code" style="width:170px"><button class="btn btn-outline sm" type="button" data-csv="1">' + ic('download') + ' Export CSV</button></div>')
note = ('<div class="card-foot">Cloud-hosted logs are kept for 3 months. On-premise delivery keeps the same 3 months until ABC says otherwise (T-D4). '
        'After an employee\'s face data is deleted, earlier records stay for this period and show the employee ID only (T-D6).</div>')
lst = (VIEWER_NOTE + head('Audit Log Viewer', 'What happened at each gate: one row per check.') + '<section class="card">' + filters +
       table(['Time', 'Key', 'Employee', 'Group', 'Outcome', 'Reason code', 'num:Score', 'num:Time taken'], rows) + note + '</section>')
none = head('Audit Log Viewer', 'What happened at each gate.') + '<section class="card">' + filters + empty('No results', 'No check matches these filters. Widen the time range or clear a filter.', '<button class="btn btn-outline">Clear filters</button>') + note + '</section>'
main = crumbs('Audit Log Viewer') + views(**{'main': lst, 'no-results': none})
det = drawer('detM', 'Check at 05-Dec-2026 09:41:07', '<dl class="dl"><dt>Outcome</dt><dd>' + badge('Verified', 'b-success') + '</dd><dt>Key</dt><dd class="mono">fdk_8f2a</dd><dt>Employee</dt><dd class="mono">E-1001</dd><dt>Group</dt><dd>Pune Plant - Gate 1</dd>'
             '<dt>Photos in the check</dt><dd>3 (counted as one check, P-D6)</dd><dt>Match score</dt><dd>0.91 (strictness 0.42)</dd><dt>Live-person score</dt><dd>0.97 (pass mark 0.85)</dd></dl>'
             '<h3 style="margin:20px 0 8px">Time taken by step</h3>' + stacked([('Decode', 12, 'var(--primary-300)'), ('Detect', 38, 'var(--primary-400)'), ('Live-person check', 54, 'var(--primary-600)'), ('Embed', 41, 'var(--primary-700)'), ('Search', 28, 'var(--secondary-400)'), ('Record', 13, 'var(--neutral-500)')]) +
             '<p class="muted" style="font-size:var(--fs-1)">No photo and no face data is shown or kept (FR-012.4).</p>')
js = VIEWER_JS + r"""document.addEventListener('click',function(e){var c=e.target.closest('[data-csv]');if(c)A.toast('success','CSV exported','The log for the chosen filters is downloaded as CSV (P-D9).')});"""
page('HF-TEN-14-audit-log-viewer.html', 'Audit Log Viewer', 'audit-log-vi', sid('14'), 'wf-14-audit-log-viewer.html',
     states(('main', 'Audit Log Viewer'), ('no-results', 'No results'), ('detail-panel-for-one-check', 'Detail panel for one check', 'main', 'detM')), main, det, js,
     desc='Audit log: filter every check; read-only for a Viewer; 3-month retention (T-D4).')
