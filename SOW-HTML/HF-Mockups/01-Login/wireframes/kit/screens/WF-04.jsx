/* WF-04 Tenant List and Status - generated from _build/wf_content.py */
(function () {
function Screen() {
  return <AppShell active="WF-04" title="Tenants" subtitle="All customers on the platform (sample data)" actions={<Btn variant="primary" icon="plus">Create tenant</Btn>}>
    <FilterBar search="Search tenant name or code" filters={[{label: 'Status', value: 'All'}, {label: 'Deployment', value: 'All'}]} count={0}/><Mark n={1}/>
    <Panel pad={false} title={<span>12 tenants <Mark n={2}/></span>}>
      <DataTable cardTitle="name" cardSub="code" columns={[{key: 'name', label: 'Tenant'}, {key: 'code', label: 'Code', mono: true}, {key: 'dep', label: 'Deployment', hide: 'mobile'}, {key: 'st', label: 'Status'}, {key: 'last', label: 'Last activity', hide: 'tablet'}, {key: 'act', label: 'Actions'}]}
        rows={[{name: 'ABC Industries', code: 'ABC01', dep: 'Cloud-hosted', st: <Pill tone="ok">Active</Pill>, last: 'Fri 4 Dec, 17:12', act: <span style={{display: 'flex', gap: 6}}><Btn small>Suspend</Btn><Mark n={3}/></span>},
          {name: 'Delta Logistics', code: 'DLT02', dep: 'Cloud-hosted', st: <Pill tone="warn">Suspended</Pill>, last: 'Tue 1 Dec, 09:40', act: <Btn small>Reactivate</Btn>},
          {name: 'Orion Works', code: 'ORN03', dep: 'On-premise', st: <Pill>Offboarded</Pill>, last: 'Mon 2 Nov, 11:02', act: '-'}]}/>
    </Panel>
    <Ask id="CQ-03"><Note tone="warn" icon="trash-2">Offboarding deletes face templates and keys. The usage record is kept. <Mark n={4} open/> Reason is required. <Mark n={5}/></Note></Ask>
  </AppShell>;
}
WFScreen('WF-04', Screen);
})();
