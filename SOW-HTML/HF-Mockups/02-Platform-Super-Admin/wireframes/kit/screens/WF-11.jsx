/* WF-11 Sites and Groups - generated from _build/wf_content.py */
(function () {
function Screen() {
  return <AppShell active="WF-11" title="Sites and groups" subtitle="ABC Industries (sample data)" actions={<><Btn variant="primary" icon="plus">Add group</Btn><Mark n={2}/></>}>
    <Panel pad={false} title={<span>3 groups <Mark n={1}/></span>}><DataTable cardTitle="n" columns={[{key: 'n', label: 'Group'}, {key: 'e', label: 'Employees', mono: true, align: 'right'}, {key: 'st', label: 'State'}, {key: 'a', label: 'Actions'}]}
      rows={[{n: 'Gate 1', e: '640', st: <Pill tone="ok">Active</Pill>, a: <span style={{display: 'flex', gap: 6}}><Btn small>Rename</Btn><Mark n={3}/></span>}, {n: 'Gate 2', e: '410', st: <Pill tone="ok">Active</Pill>, a: <Btn small>Rename</Btn>}, {n: 'Old annexe', e: '198', st: <Pill tone="warn">Inactive</Pill>, a: <span style={{display: 'flex', gap: 6}}><Btn small>Activate</Btn><Mark n={4}/></span>}]}/>
    </Panel></AppShell>;
}
WFScreen('WF-11', Screen);
})();
