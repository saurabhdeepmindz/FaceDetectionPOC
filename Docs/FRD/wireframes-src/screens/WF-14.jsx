/* WF-14 Audit Log Viewer - generated from _build/wf_content.py */
(function () {
function Screen() {
  return <AppShell active="WF-14" title="Audit logs" subtitle="Every check, Fri 4 Dec 2026 (sample data)">
    <FilterBar search="Employee ID" filters={[{label: 'Period', value: 'Today'}, {label: 'Group', value: 'All'}, {label: 'Outcome', value: 'All'}, {label: 'Reason code', value: 'Any'}]}/><Mark n={1}/>
    <Panel pad={false} title={<span>Checks <Mark n={2}/></span>}><DataTable cardTitle="t" cardSub="emp" columns={[{key: 't', label: 'Time (IST)', mono: true}, {key: 'emp', label: 'Employee', mono: true}, {key: 'g', label: 'Group', hide: 'mobile'}, {key: 'o', label: 'Outcome'}, {key: 'rc', label: 'Reason', hide: 'tablet', mono: true}, {key: 'ms', label: 'ms', align: 'right', mono: true, hide: 'tablet'}]}
      rows={[{t: '08:55:02', emp: 'E1001', g: 'Gate 1', o: <Pill tone="ok">Matched</Pill>, rc: '-', ms: '104'}, {t: '08:55:09', emp: '-', g: 'Gate 1', o: <Pill tone="warn">Refused</Pill>, rc: 'HEAD_TURNED_AWAY', ms: '31'}, {t: '08:55:31', emp: '-', g: 'Gate 2', o: <Pill tone="bad">Spoof</Pill>, rc: 'SPOOF_SCREEN', ms: '58'}]}/>
    </Panel><Ask id="CQ-06"><Note>Logs are kept for 3 months in the cloud-hosted service. <Mark n={3} open/></Note></Ask></AppShell>;
}
WFScreen('WF-14', Screen);
})();
