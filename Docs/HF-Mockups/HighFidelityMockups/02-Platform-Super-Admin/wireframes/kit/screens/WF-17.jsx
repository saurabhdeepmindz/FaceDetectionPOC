/* WF-17 Accuracy and Speed Dashboard - generated from _build/wf_content.py */
(function () {
function Screen() {
  const {size} = useWF();
  const far = [60, 38, 22, 12, 5, 2, 0.8], frr = [0.2, 0.4, 0.7, 1.1, 2.2, 5, 12];
  const pts = (a, f) => a.map((v, i) => (20 + i * 46) + ',' + (110 - f(v))).join(' ');
  const steps = [['Decode', 8], ['Detect', 14], ['Live person', 31], ['Embed', 38], ['Search', 4], ['Record', 9]];
  return <AppShell active="WF-17" title="Accuracy and speed" subtitle="Targets of FR-043 (sample data)" actions={<><Btn icon="download">Export CSV<Mark n={6}/></Btn></>}>
    <Note>Accuracy figures: evaluation run of 1 Dec 2026, 1,200 labelled pictures. Speed figures: live, last 7 days. <Mark n={1}/></Note>
    <Panel pad={false} title={<span>Parameters against targets <Mark n={2}/></span>}><DataTable cardTitle="p" cardSub="v" columns={[{key: 'p', label: 'Parameter'}, {key: 'v', label: 'Value', mono: true, align: 'right'}, {key: 't', label: 'Target', hide: 'mobile'}, {key: 's', label: 'Status'}]}
      rows={[{p: 'FAR - wrong person accepted', v: '0.006%', t: 'below 0.01%', s: <Pill tone="ok">Met</Pill>}, {p: 'FRR - genuine employee refused', v: '1.1%', t: 'below 1.5%', s: <Pill tone="ok">Met</Pill>},
             {p: 'APCER - spoof accepted', v: '4.6%', t: 'below 2 to 5%', s: <Pill tone="warn">Close to limit</Pill>}, {p: 'BPCER - live person refused', v: '1.4%', t: 'below 2%', s: <Pill tone="ok">Met</Pill>},
             {p: 'Response time, 1:N, 3 photos', v: '104 ms', t: 'about 104 ms', s: <Pill tone="ok">Met</Pill>}, {p: 'p95 response time', v: '212 ms', t: 'under 250 ms', s: <Pill tone="ok">Met</Pill>},
             {p: 'Throughput (8-core server)', v: '19 /s', t: '15 to 25 /s', s: <Pill tone="ok">Met</Pill>}, {p: 'Server errors under load', v: '0', t: 'none', s: <Pill tone="ok">Met</Pill>}]}/></Panel>
    <div style={{display: 'grid', gridTemplateColumns: size === 'mobile' ? '1fr' : '1fr 1fr', gap: 16}}>
    <Panel title={<span>FAR and FRR against the threshold <Mark n={3}/></span>}>
      <svg viewBox="0 0 320 120" style={{width: '100%', maxHeight: 180}} role="img" aria-label="FAR and FRR against match threshold"><line x1="20" x2="310" y1="110" y2="110" stroke="var(--wf-border)"/>
        <line x1={20 + 3 * 46} x2={20 + 3 * 46} y1="8" y2="110" stroke="var(--wf-ink)" strokeDasharray="3 3"/><text x={24 + 3 * 46} y="14" fontSize="8">0.42</text>
        <polyline points={pts(far, v => v * 1.5)} fill="none" stroke="var(--wf-bad)" strokeWidth="2"/><polyline points={pts(frr, v => v * 7)} fill="none" stroke="var(--wf-accent)" strokeWidth="2"/></svg>
      <div style={{fontSize: 13, color: 'var(--wf-muted)'}}><b style={{color: 'var(--wf-bad)'}}>FAR</b> falls and <b style={{color: 'var(--wf-accent)'}}>FRR</b> rises as the threshold goes up.</div></Panel>
    <Panel title={<span>Speed by step, average ms <Mark n={5}/></span>}>
      {steps.map(([k, v]) => <div key={k} style={{display: 'grid', gridTemplateColumns: '110px 1fr 40px', gap: 10, alignItems: 'center', margin: '6px 0', fontSize: 13.5}}><span>{k}</span><span style={{background: 'var(--wf-sunken)', height: 12}}><i style={{display: 'block', height: 12, width: (v * 2) + '%', background: 'var(--wf-accent)'}}/></span><span style={{fontFamily: 'var(--wf-font-mono)'}}>{v}</span></div>)}</Panel></div>
    <Ask id="CQ-07"><Note>Spoof-check errors against the live-person score are shown in a second chart. <Mark n={4}/> <Mark n={6} open/></Note></Ask></AppShell>;
}
WFScreen('WF-17', Screen);
})();
