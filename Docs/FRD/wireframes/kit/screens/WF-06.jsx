/* WF-06 Tenant Limits and Features - generated from _build/wf_content.py */
(function () {
function Field({label, value, hint, mark, style, mono}) {
  return <label style={{display: 'flex', flexDirection: 'column', gap: 4, minWidth: 150, ...style}}>
    <span style={{fontSize: 12.5, color: 'var(--wf-muted)'}}>{label}{mark}</span>
    <span style={{display: 'flex', alignItems: 'center', minHeight: 40, padding: '0 10px', border: '1px solid var(--wf-border-strong)', borderRadius: 'var(--wf-radius-field)',
      background: 'var(--wf-surface)', fontSize: 14, color: value ? 'var(--wf-ink)' : 'var(--wf-muted)', fontFamily: mono ? 'var(--wf-font-mono)' : undefined}}>{value || hint}</span></label>;
}

function Switch({on, label}) { return <div style={{display: 'flex', alignItems: 'center', gap: 10, minHeight: 44}}><span style={{width: 40, height: 22, borderRadius: 12, background: on ? 'var(--wf-accent)' : 'var(--wf-border-strong)', position: 'relative', display: 'inline-block'}}><i style={{position: 'absolute', top: 3, left: on ? 21 : 3, width: 16, height: 16, borderRadius: '50%', background: '#fff'}}/></span><span style={{fontSize: 14}}>{label}</span></div>; }
function Screen() {
  const {size} = useWF(); const g = {display: 'grid', gridTemplateColumns: size === 'mobile' ? '1fr' : '1fr 1fr', gap: 12};
  return <AppShell active="WF-06" title="Limits and features" subtitle="ABC Industries (ABC01)" actions={<Btn variant="primary" icon="save">Save</Btn>}>
    <Panel title="Limits"><div style={g}><Field label="Requests per minute per key" value="120" mono mark={<Mark n={1}/>}/><Field label="Monthly check allowance" value="300,000" mono mark={<Mark n={2}/>}/></div>
      <div style={{marginTop: 10}}><Note>The tenant administrator is warned at 80% of the allowance. <Mark n={4}/></Note></div></Panel>
    <Panel title={<span>Optional capabilities <Mark n={3}/></span>}><Switch on label="Infrared check"/><Switch label="Standalone live-person check"/><Switch on label="Identification (1:N)"/></Panel>
  </AppShell>;
}
WFScreen('WF-06', Screen);
})();
