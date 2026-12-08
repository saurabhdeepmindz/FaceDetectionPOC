/* WF-01 Admin Login - generated from _build/wf_content.py */
(function () {
function Field({label, value, hint, mark, style, mono}) {
  return <label style={{display: 'flex', flexDirection: 'column', gap: 4, minWidth: 150, ...style}}>
    <span style={{fontSize: 12.5, color: 'var(--wf-muted)'}}>{label}{mark}</span>
    <span style={{display: 'flex', alignItems: 'center', minHeight: 40, padding: '0 10px', border: '1px solid var(--wf-border-strong)', borderRadius: 'var(--wf-radius-field)',
      background: 'var(--wf-surface)', fontSize: 14, color: value ? 'var(--wf-ink)' : 'var(--wf-muted)', fontFamily: mono ? 'var(--wf-font-mono)' : undefined}}>{value || hint}</span></label>;
}

function Screen() {
  const {size} = useWF();
  return <div style={{minHeight: size === 'mobile' ? 620 : 560, display: 'flex', alignItems: 'center', justifyContent: 'center', padding: 20, background: 'var(--wf-page)'}}>
    <div style={{width: '100%', maxWidth: 420, background: 'var(--wf-surface)', border: '1px solid var(--wf-border)', borderTop: '4px solid var(--wf-accent)', padding: 24}}>
      <div style={{font: '700 22px var(--wf-font-display)', color: 'var(--wf-heading)'}}>FaceDetectAPI</div>
      <div style={{color: 'var(--wf-muted)', fontSize: 14, margin: '2px 0 18px'}}>Administrator console</div>
      <div style={{display: 'grid', gap: 12}}>
        <Field label="Username" value="a.sharma" mark={<Mark n={1}/>}/>
        <Field label="Password" value="••••••••••"/>
        <Ask id="CQ-02"><Field label="Second factor code" value="482 913" mark={<Mark n={2} open/>} mono/></Ask>
        <Note tone="warn">Locked after repeated failed attempts. <Mark n={3}/></Note>
        <Btn variant="primary" block icon="log-in">Sign in</Btn>
        <div style={{fontSize: 13, textAlign: 'center', color: 'var(--wf-muted)'}}>Forgot password? Contact your administrator.</div>
      </div></div></div>;
}
WFScreen('WF-01', Screen);
})();
