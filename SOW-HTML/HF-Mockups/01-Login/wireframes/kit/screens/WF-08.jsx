/* WF-08 Platform Administrator Users - generated from _build/wf_content.py */
(function () {
function Screen() {
  return <AppShell active="WF-08" title="Platform administrators" subtitle="Sample data" actions={<><Btn variant="primary" icon="user-plus">Add user</Btn><Mark n={4}/></>}>
    <Panel pad={false} title={<span>3 users <Mark n={1}/></span>}>
      <DataTable cardTitle="n" columns={[{key: 'n', label: 'Name'}, {key: 'role', label: <span>Role <Mark n={2}/></span>}, {key: 'mfa', label: 'Second factor', hide: 'mobile'}, {key: 'st', label: <span>State <Mark n={3}/></span>}]}
        rows={[{n: 'A. Sharma', role: 'Super Administrator', mfa: <Pill tone="ok">Registered</Pill>, st: <Pill tone="ok">Active</Pill>}, {n: 'P. Nair', role: 'View-only Support', mfa: <Pill tone="ok">Registered</Pill>, st: <Pill tone="bad">Locked</Pill>}, {n: 'K. Rao', role: 'View-only Support', mfa: <Pill tone="warn">Pending</Pill>, st: <Pill>Invited</Pill>}]}/>
    </Panel><Note>Every action of a platform administrator is recorded. <Mark n={5}/></Note></AppShell>;
}
WFScreen('WF-08', Screen);
})();
