/* WF-15 Tenant Usage - generated from _build/wf_content.py */
(function () {
function Screen() {
  return <AppShell active="WF-15" title="Usage" subtitle="ABC Industries, Dec 2026 (sample data)" actions={<><Btn icon="download">Export</Btn><Mark n={3}/></>}>
    <Panel title={<span>Allowance used <Mark n={1}/></span>}><div style={{fontSize: 14, marginBottom: 6}}>256,400 of 300,000 checks (85%)</div><div style={{background: 'var(--wf-sunken)', height: 14}}><i style={{display: 'block', height: 14, width: '85%', background: 'var(--wf-warn)'}}/></div></Panel>
    <Panel pad={false} title={<span>Checks per day <Mark n={2}/></span>}><DataTable cardTitle="d" columns={[{key: 'd', label: 'Date'}, {key: 'c', label: 'Checks', mono: true, align: 'right'}, {key: 's', label: 'Spoofs stopped', mono: true, align: 'right', hide: 'mobile'}]}
      rows={[{d: 'Fri 4 Dec 2026', c: '9,842', s: '17'}, {d: 'Thu 3 Dec 2026', c: '10,211', s: '9'}, {d: 'Wed 2 Dec 2026', c: '9,977', s: '12'}]}/></Panel>
  </AppShell>;
}
WFScreen('WF-15', Screen);
})();
