/* WF-05 Create Tenant - generated from _build/wf_content.py */
(function () {
function Field({label, value, hint, mark, style, mono}) {
  return <label style={{display: 'flex', flexDirection: 'column', gap: 4, minWidth: 150, ...style}}>
    <span style={{fontSize: 12.5, color: 'var(--wf-muted)'}}>{label}{mark}</span>
    <span style={{display: 'flex', alignItems: 'center', minHeight: 40, padding: '0 10px', border: '1px solid var(--wf-border-strong)', borderRadius: 'var(--wf-radius-field)',
      background: 'var(--wf-surface)', fontSize: 14, color: value ? 'var(--wf-ink)' : 'var(--wf-muted)', fontFamily: mono ? 'var(--wf-font-mono)' : undefined}}>{value || hint}</span></label>;
}

function Screen() {
  const {size} = useWF(); const g = {display: 'grid', gridTemplateColumns: size === 'mobile' ? '1fr' : '1fr 1fr', gap: 12};
  return <AppShell active="WF-05" title="Create tenant" subtitle="Onboard a new customer" actions={<><Btn icon="x">Cancel</Btn><Btn variant="primary" icon="check">Create tenant</Btn><Mark n={5}/></>}>
    <Panel title={<span>Company <Mark n={1}/></span>}><div style={g}><Field label="Company name *" value="Delta Logistics Pvt Ltd"/><Field label="Short code *" value="DLT02" mono/><Field label="Primary contact *" value="R. Menon"/><Field label="Contact e-mail *" value="r.menon@delta.example"/></div></Panel>
    <Panel title={<span>Delivery <Mark n={2}/></span>}><div style={g}><Select label="Deployment type" value="Cloud-hosted (SaaS)"/><Select label="Region" value="Mumbai"/></div></Panel>
    <Panel title={<span>Starting limits <Mark n={3}/></span>}><div style={g}><Field label="Requests per minute per key" value="120" mono/><Field label="Monthly check allowance" value="50,000" mono/></div></Panel>
    <Panel title={<span>First administrator <Mark n={4}/></span>}><div style={g}><Field label="Name *" value="S. Iyer"/><Field label="E-mail *" value="s.iyer@delta.example"/></div>
      <div style={{marginTop: 10}}><Note>A one-time invitation is sent so the administrator sets a password and registers a second factor.</Note></div></Panel>
  </AppShell>;
}
WFScreen('WF-05', Screen);
})();
