/* WF-16 Tenant Users and Roles - generated from _build/wf_content.py */
(function () {
function Screen() {
  return <AppShell active="WF-16" title="Users and roles" subtitle="ABC Industries (sample data)" actions={<><Btn variant="primary" icon="user-plus">Invite user</Btn><Mark n={2}/></>}>
    <Panel pad={false} title={<span>3 users <Mark n={1}/></span>}><DataTable cardTitle="n" columns={[{key: 'n', label: 'Name'}, {key: 'r', label: 'Role'}, {key: 'm', label: 'Second factor', hide: 'mobile'}, {key: 'a', label: 'Action'}]}
      rows={[{n: 'S. Iyer', r: 'Administrator', m: <Pill tone="ok">Registered</Pill>, a: <span style={{display: 'flex', gap: 6}}><Btn small>Reset factor</Btn><Mark n={3}/></span>}, {n: 'M. Das', r: 'Viewer', m: <Pill tone="ok">Registered</Pill>, a: <Btn small>Reset factor</Btn>}, {n: 'L. Pillai', r: 'Viewer', m: <Pill tone="warn">Pending</Pill>, a: '-'}]}/>
    </Panel></AppShell>;
}
WFScreen('WF-16', Screen);
})();
