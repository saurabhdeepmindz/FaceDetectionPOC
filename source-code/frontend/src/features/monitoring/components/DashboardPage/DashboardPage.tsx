/**
 * @file     src/features/monitoring/components/DashboardPage/DashboardPage.tsx
 * @module   Tenant dashboard
 * @description
 *   The Tenant Dashboard page.
 *   In plain words: filters, four tiles, the allowance meter, the outcome mix, refusals by reason, checks over time and response time over time; every figure is the server's.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN01-008, US-TEN01-009, US-TEN01-010, US-TEN01-011, US-TEN01-012, US-TEN01-014, US-TEN01-015, US-TEN01-016, US-TEN01-017
 * @subtask  ST-TEN01-008-FE-04
 * @contract C-TEN01-03, C-TEN01-04, C-TEN01-05
 */
import { Alert } from '../../../../components/ui/Alert';
import { Button } from '../../../../components/ui/Button';
import { DASHBOARD_TEXT as T } from '../../constants/dashboard.constants';
import type { DashboardState, PanelNote } from '../../hooks/useDashboard';
import type { KpiExtras, KpiFilter, KpiSeries, KpiSummary, PanelMetric } from '../../types/kpis.types';
import { OutcomeDonut } from '../OutcomeDonut/OutcomeDonut';
import { PanelCard } from '../PanelCard';
import { SeriesChart } from '../SeriesChart';

export interface DashboardPageProps {
  state: DashboardState;
  draft: KpiFilter;
  isViewer: boolean;
  note: PanelNote | null;
  onDraft: (next: KpiFilter) => void;
  onApply: () => void;
  onClear: () => void;
  onRefresh: () => void;
  autoEvery?: number;
  onAutoEvery?: (seconds: number) => void;
  onExport: (metric: PanelMetric) => void;
  onOpenKeys: () => void;
}

function Bars({ rows, empty }: { rows: { key: string; label: string; count: number; share: number }[]; empty: string }) {
  if (rows.every((r) => r.count === 0)) return <p className="help">{empty}</p>;
  return (
    <ul style={{ listStyle: 'none', padding: 0 }}>
      {rows.map((r) => (
        <li key={r.key} data-testid="bar-row">
          <span>{r.label}</span>{' '}
          <strong>{T.share(r.share)}</strong> <span className="help">({T.figure(r.count)})</span>
          <progress value={r.share} max={100} aria-label={r.label} />
        </li>
      ))}
    </ul>
  );
}

function Table({ head, rows, empty }: { head: string[]; rows: (string | number)[][]; empty: string }) {
  if (rows.length === 0) return <p className="help">{empty}</p>;
  return (
    <table className="table">
      <thead>
        <tr>{head.map((h) => <th key={h} scope="col">{h}</th>)}</tr>
      </thead>
      <tbody>
        {rows.map((r) => (
          <tr key={String(r[0])} data-testid="table-row">{r.map((c, i) => <td key={`${r[0]}-${head[i]}`}>{c}</td>)}</tr>
        ))}
      </tbody>
    </table>
  );
}

function Tiles({ s }: { s: KpiSummary }) {
  const slow = s.tiles.latency_p95_ms !== null && s.tiles.latency_p95_ms > s.tiles.target_ms;
  return (
    <div data-testid="dashboard-tiles" style={{ display: 'flex', gap: '1rem', flexWrap: 'wrap' }}>
      <div className="card" data-testid="tile-checks"><div className="card-body"><h2>{T.tiles.checks}</h2><strong>{T.figure(s.tiles.checks)}</strong></div></div>
      <div className="card" data-testid="tile-spoofs"><div className="card-body"><h2>{T.tiles.spoofs}</h2><strong>{T.figure(s.tiles.spoofs_blocked)}</strong></div></div>
      <div className="card" data-testid="tile-refused"><div className="card-body"><h2>{T.tiles.refused}</h2><strong>{T.figure(s.tiles.refused)}</strong><p className="help">{T.refusedOf(s.tiles.refused_percent)}</p></div></div>
      <div className="card" data-testid="tile-latency"><div className="card-body"><h2>{T.tiles.latency}</h2><strong>{T.latency(s.tiles.latency_p95_ms)}</strong><p className={slow ? 'alert warning' : 'help'}>{T.target(s.tiles.target_ms)}</p></div></div>
      <div className="card" data-testid="tile-enrolled"><div className="card-body"><h2>{T.tiles.enrolled}</h2><strong>{T.figure(s.tiles.enrolled_profiles ?? 0)}</strong><p className="help">{T.enrolledHelp}</p></div></div>
      <div className="card" data-testid="tile-roaming"><div className="card-body"><h2>{T.tiles.roaming}</h2><strong>{T.figure(s.tiles.roaming_filtered ?? 0)}</strong><p className="help">{T.roamingHelp}</p></div></div>
    </div>
  );
}

function Allowance({ s }: { s: KpiSummary }) {
  const a = s.allowance;
  return (
    <div className="card" data-testid="dashboard-allowance">
      <div className="card-body">
        <h2>{T.allowanceTitle}</h2>
        {a.limit === 0 ? (
          <p className="help" data-testid="allowance-none">{T.noAllowance}</p>
        ) : (
          <>
            <p data-testid="allowance-used">{T.allowanceUsed(a.used, a.limit, a.percent)}</p>
            <progress value={Math.min(a.used, a.limit)} max={Math.max(1, a.limit)} aria-label={T.allowanceTitle} />
            {a.percent >= 80 ? <Alert kind="warning" testId="allowance-warning">{T.allowanceWarning}</Alert> : null}
          </>
        )}
      </div>
    </div>
  );
}

function Extras({ x }: { x: KpiExtras }) {
  const E = T.extras;
  return (
    <div className="card" data-testid="dashboard-extras">
      <div className="card-body">
        <h2>{E.title}</h2>
        <h3>{E.spoofs}</h3>
        {x.spoof_reasons.length === 0 ? <p className="help" data-testid="extras-no-spoofs">{E.noSpoofs}</p> : (
          <ul data-testid="extras-spoofs">{x.spoof_reasons.map((r) => <li key={r.reason} data-testid="extras-spoof-row">{r.reason}: {T.figure(r.count)}</li>)}</ul>
        )}
        <h3>{E.busiest}</h3>
        <p data-testid="extras-busiest">{x.busiest === null ? E.noBusiest : E.busiestAt(x.busiest.at, x.busiest.checks)}</p>
        <h3>{E.errors}</h3>
        <p data-testid="extras-errors" className={x.server_errors > 0 ? 'alert warning' : 'help'}>{E.errorsOf(x.server_errors)}</p>
      </div>
    </div>
  );
}

function Panels({ s, series, note, onExport }: { s: KpiSummary; series: KpiSeries; note: PanelNote | null; onExport: (m: PanelMetric) => void }) {
  const mix = s.outcome_mix.map((m) => ({ key: m.outcome, label: T.outcomeNames[m.outcome] ?? m.outcome, count: m.count, share: m.share_percent }));
  const reasons = s.reasons.map((r) => ({ key: r.reason, label: r.reason, count: r.count, share: r.share_percent }));
  const pts = series.points;
  return (
    <>
      <div className="card" data-testid="dashboard-decisions">
        <div className="card-body">
          <h2>{T.decisionTitle}</h2>
          <OutcomeDonut label={T.decisionTitle} slices={(s.decision_mix ?? s.outcome_mix).map((m) => ({ key: m.outcome, label: T.decisionNames[m.outcome] ?? T.outcomeNames[m.outcome] ?? m.outcome, count: m.count }))} />
        </div>
      </div>
      <PanelCard metric="outcome" note={note} onExport={onExport} graph={<Bars rows={mix} empty={T.noPoints} />} table={<Table head={T.columns.outcome} rows={mix.map((m) => [m.label, m.count, T.share(m.share)])} empty={T.noPoints} />} />
      <PanelCard metric="reason" note={note} onExport={onExport} graph={<Bars rows={reasons} empty={T.noReasons} />} table={<Table head={T.columns.reason} rows={reasons.map((r) => [r.label, r.count, T.share(r.share)])} empty={T.noReasons} />} />
      <PanelCard metric="checks" note={note} onExport={onExport} graph={pts.length === 0 ? <p className="help">{T.noPoints}</p> : <SeriesChart kind="checks" points={pts} target={series.target_ms} label={T.panels.checks} />} table={<Table head={T.columns.checks} rows={pts.map((p) => [T.slot(p.at), p.checks])} empty={T.noPoints} />} />
      <PanelCard metric="latency" note={note} onExport={onExport} graph={pts.length === 0 ? <p className="help">{T.noPoints}</p> : <SeriesChart kind="latency" points={pts} target={series.target_ms} label={T.panels.latency} />} table={<Table head={T.columns.latency} rows={pts.map((p) => [T.slot(p.at), T.latency(p.avg_ms), T.latency(p.p95_ms)])} empty={T.noPoints} />} />
      {s.extras ? <Extras x={s.extras} /> : null}
    </>
  );
}

/**
 * @class DashboardPage
 * @story US-TEN01-008 to US-TEN01-017
 * @subtask ST-TEN01-008-FE-04
 * @contract C-TEN01-03, C-TEN01-04, C-TEN01-05
 * @owasp A01 A03
 * In plain words: a Viewer reads and exports; nothing on this page changes anything; text from the server is shown as text.
 */
export function DashboardPage(p: DashboardPageProps) {
  const set = (name: keyof KpiFilter) => (value: string) => p.onDraft({ ...p.draft, [name]: value });
  const ready = p.state.kind === 'ready' ? p.state : null;
  return (
    <section data-testid="dashboard-page">
      <h1>{T.title}</h1>
      <p className="help">{T.intro}</p>
      {p.isViewer ? <Alert kind="info" testId="dashboard-viewer">{T.viewer}</Alert> : null}
      {ready?.summary.tenant_status === 'suspended' ? <Alert kind="warning" testId="dashboard-suspended">{T.suspended}</Alert> : null}
      <form
        data-testid="dashboard-filters"
        onSubmit={(e) => {
          e.preventDefault();
          p.onApply();
        }}
      >
        <label htmlFor="dash-from">{T.from}</label> <input id="dash-from" type="date" value={p.draft.from} onChange={(e) => set('from')(e.target.value)} />{' '}
        <label htmlFor="dash-to">{T.to}</label> <input id="dash-to" type="date" value={p.draft.to} onChange={(e) => set('to')(e.target.value)} />{' '}
        <label htmlFor="dash-gate">{T.gate}</label>{' '}
        <select id="dash-gate" value={p.draft.gate} onChange={(e) => set('gate')(e.target.value)}>
          <option value="">{T.allGates}</option>
          {(ready?.summary.gates ?? []).map((g) => (
            <option key={g.id} value={g.id}>{g.name}</option>
          ))}
        </select>{' '}
        <Button type="submit" variant="primary" small>{T.apply}</Button>{' '}
        <Button variant="outline" small onClick={p.onClear}>{T.clear}</Button>{' '}
        <Button variant="outline" small onClick={p.onRefresh}>{T.refresh}</Button>
        {p.onAutoEvery ? (
          <>
            {' '}
            <label htmlFor="dash-auto">{T.autoLabel}</label>{' '}
            <select id="dash-auto" data-testid="dashboard-auto" value={p.autoEvery ?? 0} onChange={(e) => p.onAutoEvery?.(Number(e.target.value))}>
              {[0, 30, 60, 300].map((n) => (
                <option key={n} value={n}>{T.autoChoice(n)}</option>
              ))}
            </select>
          </>
        ) : null}
      </form>
      {p.state.kind === 'loading' ? <p data-testid="dashboard-loading">{T.loading}</p> : null}
      {p.state.kind === 'forbidden' ? <Alert kind="danger" testId="dashboard-forbidden">{T.forbidden}</Alert> : null}
      {p.state.kind === 'invalid' ? <Alert kind="warning" testId="dashboard-invalid">{T.invalid}</Alert> : null}
      {p.state.kind === 'failed' ? (
        <Alert kind="danger" testId="dashboard-failed">
          {T.loadFailed}{' '}
          <Button variant="text" small onClick={p.onRefresh}>{T.retry}</Button>
        </Alert>
      ) : null}
      {ready ? (
        <>
          <p className="help" data-testid="dashboard-window">{T.window(ready.summary.from, ready.summary.to, T.clock(ready.summary.data_to))}</p>
          {!ready.summary.has_data ? (
            <div className="card" data-testid="dashboard-nodata">
              <div className="card-body">
                <h2>{T.noDataTitle}</h2>
                <p className="help">{T.noDataHelp}</p>
                {p.isViewer ? <p className="help">{T.noDataViewer}</p> : <Button variant="primary" onClick={p.onOpenKeys}>{T.noDataAdmin}</Button>}
              </div>
            </div>
          ) : null}
          <Tiles s={ready.summary} />
          <Allowance s={ready.summary} />
          {ready.summary.has_data ? <Panels s={ready.summary} series={ready.series} note={p.note} onExport={p.onExport} /> : null}
        </>
      ) : null}
    </section>
  );
}
