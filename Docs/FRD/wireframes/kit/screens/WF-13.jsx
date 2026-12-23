/* WF-13 Match Strictness and Policy - generated from _build/wf_content.py */
(function () {
function Field({label, value, hint, mark, style, mono}) {
  return <label style={{display: 'flex', flexDirection: 'column', gap: 4, minWidth: 150, ...style}}>
    <span style={{fontSize: 12.5, color: 'var(--wf-muted)'}}>{label}{mark}</span>
    <span style={{display: 'flex', alignItems: 'center', minHeight: 40, padding: '0 10px', border: '1px solid var(--wf-border-strong)', borderRadius: 'var(--wf-radius-field)',
      background: 'var(--wf-surface)', fontSize: 14, color: value ? 'var(--wf-ink)' : 'var(--wf-muted)', fontFamily: mono ? 'var(--wf-font-mono)' : undefined}}>{value || hint}</span></label>;
}

function Slide({label, v, lo, hi, mark}) { return <div style={{margin: '10px 0'}}><div style={{fontSize: 13, color: 'var(--wf-muted)'}}>{label}{mark} <b style={{color: 'var(--wf-ink)', fontFamily: 'var(--wf-font-mono)'}}>{v}</b></div><div style={{position: 'relative', height: 6, background: 'var(--wf-sunken)', margin: '12px 0'}}><i style={{position: 'absolute', left: 0, width: '62%', height: 6, background: 'var(--wf-accent)'}}/><i style={{position: 'absolute', left: '62%', top: -6, width: 16, height: 16, borderRadius: '50%', background: 'var(--wf-primary)'}}/></div><div style={{display: 'flex', justifyContent: 'space-between', fontSize: 12, color: 'var(--wf-muted)'}}><span>{lo}</span><span>{hi}</span></div></div>; }
function Screen() {
  const {size} = useWF();
  return <AppShell active="WF-13" title="Match strictness and policy" subtitle="ABC Industries" actions={<Btn variant="primary" icon="save">Save</Btn>}>
    <Ask id="CQ-05"><Select label="Applies to" value="Whole tenant" mark={<Mark n={1} open/>} style={{maxWidth: 320}}/></Ask>
    <div style={{height: 12}}/>
    <Panel title="Matching"><Slide label="Match strictness" v="0.62" lo="Looser (platform min 0.50)" hi="Stricter (platform max 0.80)" mark={<Mark n={2}/>}/></Panel>
    <Panel title={<span>Photo limits <Mark n={3}/></span>}><div style={{display: 'grid', gridTemplateColumns: size === 'mobile' ? '1fr' : '1fr 1fr 1fr', gap: 12}}><Field label="Smallest face (pixels)" value="80" mono/><Field label="Largest head angle (degrees)" value="22" mono/><Field label="Smallest face height (% of the picture)" value="20" mono/><Field label="Largest distance from the centre (%)" value="25" mono/><Field label="Largest head turn left or right (degrees)" value="25" mono/><Field label="Largest head nod up or down (degrees)" value="20" mono/><Field label="Largest head roll (degrees)" value="20" mono/></div><div style={{marginTop: 12}}><Btn icon="smartphone">Fill in the values for photos from phones <Mark n={6}/></Btn></div></Panel>
    <Panel title="Live-person check"><Slide label="Pass mark" v="0.58" lo="Looser" hi="Stricter" mark={<Mark n={4}/>}/></Panel>
    <Note>Every change is recorded with who, when, old and new value. <Mark n={5}/></Note>
  </AppShell>;
}
WFScreen('WF-13', Screen);
})();
