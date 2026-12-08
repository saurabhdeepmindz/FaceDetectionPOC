/* WF-10 Employee Photo Upload - generated from _build/wf_content.py */
(function () {
function Field({label, value, hint, mark, style, mono}) {
  return <label style={{display: 'flex', flexDirection: 'column', gap: 4, minWidth: 150, ...style}}>
    <span style={{fontSize: 12.5, color: 'var(--wf-muted)'}}>{label}{mark}</span>
    <span style={{display: 'flex', alignItems: 'center', minHeight: 40, padding: '0 10px', border: '1px solid var(--wf-border-strong)', borderRadius: 'var(--wf-radius-field)',
      background: 'var(--wf-surface)', fontSize: 14, color: value ? 'var(--wf-ink)' : 'var(--wf-muted)', fontFamily: mono ? 'var(--wf-font-mono)' : undefined}}>{value || hint}</span></label>;
}

function Screen() {
  const {size} = useWF(); const [tab, setTab] = React.useState('bulk');
  const drop = (t) => <div style={{border: '2px dashed var(--wf-border-strong)', padding: 22, textAlign: 'center', color: 'var(--wf-muted)', fontSize: 14, background: 'var(--wf-sunken)'}}><Ic name="upload" size={20}/><div>{t}</div></div>;
  return <AppShell active="WF-10" title="Upload employee photos" subtitle="Add employees to the face system">
    <Tabs value={tab} onChange={setTab} tabs={[{id: 'one', label: 'One employee', mark: <Mark n={1}/>}, {id: 'bulk', label: 'Bulk upload'}]}/>
    {tab === 'one' ? <Panel title="Employee"><div style={{display: 'grid', gridTemplateColumns: size === 'mobile' ? '1fr' : '1fr 1fr 1fr', gap: 12}}><Field label="Employee ID *" value="E1010" mono mark={<Mark n={2}/>}/><Field label="Name *" value="Rahul Verma"/><Field label="Group *" value="Gate 1"/></div>
      <div style={{marginTop: 12}}><Ask id="CQ-01">{drop('Drop the photo here, or browse')}</Ask><Mark n={3} open/></div></Panel> :
    <Panel title="Bulk upload"><div style={{display: 'grid', gridTemplateColumns: size === 'mobile' ? '1fr' : '1fr 1fr', gap: 12}}><Ask id="CQ-01">{drop('Photos (many files)')}</Ask>{drop('List: employee ID, name, group')}</div><Mark n={4}/></Panel>}
    <Panel pad={false} title={<span>Result report <Mark n={5}/></span>}><DataTable cardTitle="id" columns={[{key: 'id', label: 'Employee ID', mono: true}, {key: 'r', label: 'Result'}, {key: 'why', label: 'Reason', hide: 'mobile'}]}
      rows={[{id: 'E1010', r: <Pill tone="ok">Accepted</Pill>, why: '-'}, {id: 'E1011', r: <Pill tone="bad">Refused</Pill>, why: 'TOO_BLURRY'}, {id: 'E1012', r: <Pill tone="bad">Refused</Pill>, why: 'MULTIPLE_FOREGROUND_FACES'}]}/></Panel>
  </AppShell>;
}
WFScreen('WF-10', Screen);
})();
