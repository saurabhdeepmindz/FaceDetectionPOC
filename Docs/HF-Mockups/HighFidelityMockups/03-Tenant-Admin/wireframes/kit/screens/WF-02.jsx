/* WF-02 Platform Overview - generated from _build/wf_content.py */
(function () {
function Screen() {
  const {size} = useWF();
  return <AppShell active="WF-02" title="Platform overview" subtitle="Sample data - Fri, 4 Dec 2026, 17:30 IST">
    <Stats items={[{label: 'Active tenants', value: '12', tone: 'ok', mark: <Mark n={1}/>}, {label: 'Suspended', value: '1', tone: 'warn'}, {label: 'Offboarded', value: '2'},
      {label: 'Checks this month', value: '412,880', mark: <Mark n={2}/>}]}/>
    <Panel title={<span>Tenants near their monthly allowance <Mark n={3}/></span>} pad={false}>
      <DataTable cardTitle="tenant" columns={[{key: 'tenant', label: 'Tenant'}, {key: 'used', label: 'Checks used', mono: true}, {key: 'allow', label: 'Allowance', mono: true}, {key: 'pct', label: 'Used'}]}
        rows={[{tenant: 'ABC Industries', used: '256,400', allow: '300,000', pct: <Pill tone="warn">85%</Pill>}, {tenant: 'Delta Logistics', used: '47,900', allow: '50,000', pct: <Pill tone="bad">96%</Pill>}]}/>
    </Panel></AppShell>;
}
WFScreen('WF-02', Screen);
})();
