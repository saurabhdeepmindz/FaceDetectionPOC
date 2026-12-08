/* WF-03 Tenant Dashboard - generated from _build/wf_content.py */
(function () {
function Screen() {
  const {size} = useWF();
  const bars = [['HEAD_TURNED_AWAY', 38], ['TOO_BLURRY', 24], ['ROAMING_TOO_FAR', 21], ['FACE_OFF_CENTER', 12], ['TOO_DARK', 5]];
  const avg = [60, 64, 70, 92, 88, 76, 70, 66], p95 = [120, 130, 150, 212, 190, 160, 140, 130];
  const pts = a => a.map((v, i) => (20 + i * 38) + ',' + (110 - v * 0.42)).join(' ');
  return <AppShell active="WF-03" title="Dashboard" subtitle="Gate performance, sample data"
    actions={<><Select label="" value="Today, Fri 4 Dec 2026" mark={<Mark n={1}/>}/><Select label="" value="All gates"/></>}>
    <Stats items={[{label: 'Checks today', value: '9,842', mark: <Mark n={2}/>}, {label: 'Spoofs blocked', value: '17', tone: 'warn'}, {label: 'Response time (p95)', value: '212', unit: 'ms', tone: 'ok', note: 'target under 250', mark: <Mark n={3}/>}, {label: 'Allowance used', value: '85', unit: '%', mark: <Mark n={5}/>}]}/>
    <Panel title={<span>Response time over time <Mark n={7}/></span>} right={<><Pill tone="neutral" dot={false}>Graph</Pill><Btn icon="table">Table</Btn><Btn icon="download">CSV<Mark n={8}/></Btn></>}>
      <svg viewBox="0 0 320 120" style={{width: '100%', maxHeight: 190}} role="img" aria-label="Average and p95 response time">
        <line x1="20" x2="310" y1="110" y2="110" stroke="var(--wf-border)"/><line x1="20" x2="310" y1={110 - 250 * 0.42} y2={110 - 250 * 0.42} stroke="var(--wf-bad)" strokeDasharray="4 3"/>
        <text x="312" y={110 - 250 * 0.42 + 3} fontSize="8" fill="var(--wf-bad)">250</text>
        <polyline points={pts(p95)} fill="none" stroke="var(--wf-warn)" strokeWidth="2"/><polyline points={pts(avg)} fill="none" stroke="var(--wf-accent)" strokeWidth="2"/></svg>
      <div style={{fontSize: 13, color: 'var(--wf-muted)'}}><b style={{color: 'var(--wf-accent)'}}>Average</b> and <b style={{color: 'var(--wf-warn-fg)'}}>p95</b>, ms, 08:00 to 16:00</div>
    </Panel>
    <div style={{display: 'grid', gridTemplateColumns: size === 'mobile' ? '1fr' : '1fr 1fr', gap: 16}}>
    <Panel title={<span>Refusals by reason <Mark n={4}/></span>}>
      {bars.map(([k, v]) => <div key={k} style={{display: 'grid', gridTemplateColumns: size === 'mobile' ? '120px 1fr 36px' : '170px 1fr 40px', gap: 10, alignItems: 'center', margin: '6px 0', fontSize: 13.5}}>
        <span style={{fontFamily: 'var(--wf-font-mono)'}}>{k}</span><span style={{background: 'var(--wf-sunken)', height: 12}}><i style={{display: 'block', height: 12, width: v + '%', background: 'var(--wf-accent)'}}/></span><span>{v}%</span></div>)}
    </Panel>
    <Panel title={<span>Outcome mix <Mark n={6}/></span>}>
      <div style={{display: 'flex', alignItems: 'center', gap: 18}}><svg viewBox="0 0 42 42" width="120" height="120"><circle cx="21" cy="21" r="15.9" fill="none" stroke="var(--wf-sunken)" strokeWidth="7"/>
        <circle cx="21" cy="21" r="15.9" fill="none" stroke="var(--wf-ok)" strokeWidth="7" strokeDasharray="82 18" transform="rotate(-90 21 21)"/>
        <circle cx="21" cy="21" r="15.9" fill="none" stroke="var(--wf-warn)" strokeWidth="7" strokeDasharray="12 88" strokeDashoffset="-82" transform="rotate(-90 21 21)"/>
        <circle cx="21" cy="21" r="15.9" fill="none" stroke="var(--wf-bad)" strokeWidth="7" strokeDasharray="2 98" strokeDashoffset="-94" transform="rotate(-90 21 21)"/></svg>
        <div style={{fontSize: 13.5, lineHeight: 1.7}}>Verified 82%<br/>Passers-by filtered 12%<br/>No match 4%<br/>Spoof blocked 2%</div></div>
    </Panel></div></AppShell>;
}
WFScreen('WF-03', Screen);
})();
