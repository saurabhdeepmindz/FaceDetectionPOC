/* WF-12 API Keys - generated from _build/wf_content.py */
(function () {
function Screen() {
  return <AppShell active="WF-12" title="API keys" subtitle="Keys for terminals and applications (sample data)" actions={<><Btn variant="primary" icon="key-round">Create key</Btn><Mark n={2}/></>}>
    <Note tone="warn">The full secret is shown only once, when the key is created. <Mark n={3}/></Note>
    <Panel pad={false} title={<span>Keys <Mark n={1}/></span>}><DataTable cardTitle="nm" cardSub="pre" columns={[{key: 'pre', label: 'Key', mono: true}, {key: 'nm', label: 'Name'}, {key: 'st', label: 'State'}, {key: 'used', label: 'Last used', hide: 'mobile'}, {key: 'a', label: 'Action'}]}
      rows={[{pre: 'fd_live_8aK2…', nm: 'Gate 1 terminal', st: <Pill tone="ok">Active</Pill>, used: 'Fri 4 Dec, 17:12', a: <span style={{display: 'flex', gap: 6}}><Btn small>Revoke</Btn><Mark n={4}/></span>}, {pre: 'fd_live_Zq91…', nm: 'Gate 2 terminal', st: <Pill tone="ok">Active</Pill>, used: 'Fri 4 Dec, 17:10', a: <Btn small>Revoke</Btn>}, {pre: 'fd_live_Pp07…', nm: 'Old test key', st: <Pill tone="bad">Revoked</Pill>, used: 'Mon 23 Nov', a: '-'}]}/>
    </Panel></AppShell>;
}
WFScreen('WF-12', Screen);
})();
