from tcommon import *

# WF-17 Accuracy and Speed Dashboard. T-D7: ABC supplies about 200 employees' pictures before go-live; accuracy is measured every quarter and after any model change.
# Accuracy figures come from the latest evaluation run; speed figures are live. Targets and figures are illustrative.
PARAMS = [('FAR (false accept rate)', '0.04%', 'below 0.1%', 'Met', 'b-success'), ('FRR (false reject rate)', '1.8%', 'below 3%', 'Met', 'b-success'),
          ('APCER (spoof accepted)', '0.9%', 'below 1%', 'Close to the limit', 'b-warning'), ('BPCER (real person refused)', '2.1%', 'below 3%', 'Met', 'b-success'),
          ('Response time (average)', '151 ms', 'below 250 ms', 'Met', 'b-success'), ('Response time p95', '212 ms', 'below 250 ms', 'Met', 'b-success'),
          ('Throughput', '19 checks/s per server', '15 to 25 checks/s', 'Met', 'b-success'), ('Server errors', '0.03%', 'below 0.1%', 'Met', 'b-success')]
src = '<p class="muted" style="margin:0 0 16px">Accuracy figures: evaluation run of <b>10-Nov-2026</b>, 200 labelled pictures supplied by ABC (T-D7). Speed figures are live. Measured every quarter and after any model change.</p>'
ptab = table(['Parameter', 'num:Value', 'Target', 'Status'], [[a, f'<b>{b}</b>', c, badge(d, t)] for a, b, c, d, t in PARAMS])
th = [round(x / 100, 2) for x in range(20, 70, 5)]
far = [8.0, 4.2, 2.1, 1.0, 0.4, 0.15, 0.04, 0.02, 0.01, 0.005]
frr = [0.4, 0.6, 0.9, 1.1, 1.3, 1.5, 1.8, 3.4, 6.2, 11.0]
sc = [round(x / 100, 2) for x in range(50, 100, 5)]
apcer = [6.1, 4.0, 2.6, 1.7, 1.2, 0.9, 0.6, 0.4, 0.2, 0.1]
bpcer = [0.2, 0.3, 0.5, 0.8, 1.2, 2.1, 3.3, 5.0, 8.0, 12.5]
stack = [('Decode', 12, 'var(--primary-300)'), ('Detect', 38, 'var(--primary-400)'), ('Live-person check', 54, 'var(--primary-600)'), ('Embed', 41, 'var(--primary-700)'), ('Search', 28, 'var(--secondary-400)'), ('Record', 13, 'var(--neutral-500)')]
graphs = ('<div class="g2" style="margin-bottom:24px">' + card('Threshold curve', line([('FAR %', far), ('FRR %', frr)], [str(x) for x in th], 12, None, ' · chosen threshold 0.42 sits between 0.40 and 0.45'), 'FAR and FRR against the match threshold') +
          card('Spoof-check errors', line([('APCER %', apcer), ('BPCER %', bpcer)], [str(x) for x in sc], 13, None, ' · against the live-person score'), 'APCER and BPCER against the live-person score') + '</div>' +
          card('Speed by step', stacked(stack), 'Average time of each step of a check'))
main_v = (VIEWER_NOTE + head('Accuracy and Speed Dashboard', 'Are we within the targets?', switch('graph')) + src + card('Parameters against targets', ptab, pad=False) + '<div style="height:24px"></div>' + graphs)
tab_v = (VIEWER_NOTE + head('Accuracy and Speed Dashboard', 'The same numbers as tables.', switch('table')) + src + card('Parameters against targets', ptab, pad=False) + '<div style="height:24px"></div>' +
         card('Threshold curve', table(['Threshold', 'num:FAR %', 'num:FRR %'], [[str(a), str(b), str(c)] for a, b, c in zip(th, far, frr)])) + '<div style="height:24px"></div>' +
         card('Speed by step', table(['Step', 'num:Average (ms)'], [[a, str(b)] for a, b, c in stack])))
none_v = head('Accuracy and Speed Dashboard', 'Are we within the targets?') + alert('info', 'No evaluation run yet', 'Accuracy needs a first measurement on ABC\'s labelled pictures. ABC supplies about 200 employees\' pictures before go-live (T-D7). Speed figures below are live.', 'info') + '<div style="height:16px"></div>' + card('Speed by step', stacked(stack))
old_v = (VIEWER_NOTE + head('Accuracy and Speed Dashboard', 'Are we within the targets?', switch('graph')) + alert('warning', 'The last evaluation is older than 90 days', 'The accuracy figures come from the run of 05-Aug-2026. Run a new measurement: every quarter and after any model change (T-D7).', 'alertC') +
         '<div style="height:16px"></div>' + card('Parameters against targets', ptab, pad=False) + '<div style="height:24px"></div>' + graphs)
main = crumbs('Accuracy and Speed Dashboard') + views(**{'main': main_v, 'table-view': tab_v, 'no-evaluation-run-yet': none_v, 'evaluation-older-than-90-days': old_v})
page('HF-TEN-17-accuracy-and-speed-dashboard.html', 'Accuracy and Speed Dashboard', 'accuracy-and', sid('17'), 'wf-17-accuracy-and-speed-dashboard.html',
     states(('main', 'Accuracy and Speed Dashboard'), ('table-view', 'Graph switched to table'), ('no-evaluation-run-yet', 'No evaluation run yet'), ('evaluation-older-than-90-days', 'Evaluation older than 90 days')), main, '', VIEWER_JS + GO_JS,
     desc='FAR, FRR, APCER, BPCER and speed against targets; graph or table; measured every quarter and after a model change (T-D7).')
