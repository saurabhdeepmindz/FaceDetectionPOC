/* WF-09 Employee List - generated from _build/wf_content.py */
(function () {
function Screen() {
  return <AppShell active="WF-09" title="Employees" subtitle="Enrolled employees of ABC Industries (sample data)" actions={<Btn variant="primary" icon="upload">Upload photos</Btn>}>
    <FilterBar search="Search ID, name or group" filters={[{label: 'Group', value: 'All'}, {label: 'State', value: 'All'}]}/><Mark n={1}/>
    <Panel pad={false} title={<span>1,248 employees <Mark n={2}/></span>}>
      <DataTable cardTitle="name" cardSub="id" columns={[{key: 'id', label: 'Employee ID', mono: true}, {key: 'name', label: 'Name'}, {key: 'grp', label: 'Group', hide: 'mobile'}, {key: 'st', label: 'State'}, {key: 'act', label: 'Actions'}]}
        rows={[{id: 'E1001', name: 'Meera Joshi', grp: 'Gate 1', st: <Pill tone="ok">Active</Pill>, act: <span style={{display: 'flex', gap: 6}}><Btn small>Edit</Btn><Mark n={3}/></span>},
               {id: 'E1002', name: 'Imran Khan', grp: 'Gate 1, Plant', st: <Pill tone="warn">Deactivated</Pill>, act: <span style={{display: 'flex', gap: 6}}><Btn small>Reactivate</Btn><Mark n={4}/></span>},
               {id: 'E1003', name: 'Anita D\'Souza', grp: 'Gate 2', st: <Pill tone="ok">Active</Pill>, act: <span style={{display: 'flex', gap: 6}}><Btn small icon="trash-2">Delete face data</Btn><Mark n={5}/></span>}]}/>
    </Panel></AppShell>;
}
WFScreen('WF-09', Screen);
})();
