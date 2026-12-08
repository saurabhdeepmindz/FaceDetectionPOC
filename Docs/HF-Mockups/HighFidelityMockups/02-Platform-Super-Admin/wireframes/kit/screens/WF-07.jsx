/* WF-07 Platform Usage Report - generated from _build/wf_content.py */
(function () {
function Screen() {
  return <AppShell active="WF-07" title="Usage" subtitle="Checks per tenant" actions={<><Btn icon="download">Export</Btn><Mark n={4}/></>}>
    <FilterBar filters={[{label: 'Period', value: 'Nov 2026'}, {label: 'Tenant', value: 'All'}]}/><Mark n={1}/>
    <Panel pad={false} title={<span>Checks by tenant <Mark n={2}/></span>}>
      <DataTable cardTitle="t" columns={[{key: 't', label: 'Tenant'}, {key: 'c', label: 'Checks', mono: true, align: 'right'}, {key: 'm', label: 'Matched', mono: true, align: 'right', hide: 'mobile'}, {key: 'n', label: 'Not matched', mono: true, align: 'right', hide: 'tablet'}, {key: 'r', label: 'Refused', mono: true, align: 'right', hide: 'tablet'}, {key: 's', label: 'Spoof', mono: true, align: 'right', hide: 'tablet'}, {key: 'p', label: <span>Photos <Mark n={3} open/></span>, mono: true, align: 'right', hide: 'mobile'}]}
        rows={[{t: 'ABC Industries', c: '256,400', m: '231,010', n: '9,850', r: '15,300', s: '240', p: '769,200'}, {t: 'Delta Logistics', c: '47,900', m: '44,120', n: '1,200', r: '2,540', s: '40', p: '143,700'}]}/>
    </Panel><Ask id="CQ-04"><Note>One check of three photos counts as one check; photos received are shown too.</Note></Ask></AppShell>;
}
WFScreen('WF-07', Screen);
})();
