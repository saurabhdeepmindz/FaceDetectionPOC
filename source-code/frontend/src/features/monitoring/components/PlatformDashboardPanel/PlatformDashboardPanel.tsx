/**
 * @file     src/features/monitoring/components/PlatformDashboardPanel/PlatformDashboardPanel.tsx
 * @module   Platform dashboard
 * @description
 *   The platform dashboard panel.
 *   In plain words: filters, six tiles, the outcome donut, the response-time and checks graphs, the refusal reasons and the busiest tenants table; the page decides nothing and draws what the server sent.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-03
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT03-020, US-PLT03-021
 * @subtask  ST-PLT03-020-FE-02
 * @contract C-PLT03-20
 */
import { Button } from '../../../../components/ui/Button';
import { PLATFORM_DASHBOARD_TEXT as T } from '../../constants/platformDashboard.constants';
import type { PlatformDashboardApi } from '../../hooks/usePlatformDashboard';
import { OutcomeDonut } from '../OutcomeDonut';
import { SeriesChart } from '../SeriesChart';

const n = (v: number): string => v.toLocaleString('en-US');

export interface PlatformDashboardPanelProps {
  api: PlatformDashboardApi;
}

/**
 * @class PlatformDashboardPanel
 * @story US-PLT03-020, US-PLT03-021
 * @subtask ST-PLT03-020-FE-04
 * @contract C-PLT03-20
 * @owasp A01 A03
 * In plain words: tenant names are plain text; nothing here can change data.
 */
export function PlatformDashboardPanel({ api }: PlatformDashboardPanelProps) {
  const { state, filter, setFilter, apply, clear } = api;
  const failure = state.kind === 'failed' ? T.loadFailed : state.kind === 'forbidden' ? T.forbidden : state.kind === 'invalid' ? T.invalid : null;
  return (
    <section aria-labelledby="platform-dashboard-title" data-testid="platform-dashboard">
      <h2 id="platform-dashboard-title">{T.title}</h2>
      <p className="help">{T.intro}</p>
      <form onSubmit={(e) => { e.preventDefault(); apply(); }} data-testid="platform-dashboard-filters" style={{ display: 'flex', flexWrap: 'wrap', gap: 12, alignItems: 'flex-end', margin: '12px 0' }}>
        <label style={{ display: 'grid', gap: 4 }}>{T.from}<input type="date" value={filter.from} onChange={(e) => setFilter({ ...filter, from: e.target.value })} /></label>
        <label style={{ display: 'grid', gap: 4 }}>{T.to}<input type="date" value={filter.to} onChange={(e) => setFilter({ ...filter, to: e.target.value })} /></label>
        <label style={{ display: 'grid', gap: 4 }}>{T.tenant}
          <select value={filter.tenant} onChange={(e) => setFilter({ ...filter, tenant: e.target.value })}>
            <option value="">{T.allTenants}</option>
            {(state.kind === 'ready' ? state.summary.tenants : []).map((t) => <option key={t.id} value={t.id}>{`${t.name} (${t.code})`}</option>)}
          </select>
        </label>
        <Button type="submit">{T.apply}</Button>
        <Button type="button" onClick={clear}>{T.clear}</Button>
      </form>
      {state.kind === 'loading' && <p role="status">{T.loading}</p>}
      {failure !== null && (
        <p role="alert" data-testid="platform-dashboard-error">
          {failure} {state.kind === 'failed' && <Button type="button" onClick={apply}>{T.retry}</Button>}
        </p>
      )}
      {state.kind === 'ready' && <Ready api={api} />}
    </section>
  );
}

function Ready({ api }: { api: PlatformDashboardApi }) {
  if (api.state.kind !== 'ready') return null;
  const { summary: s, series } = api.state;
  const t = s.tiles;
  const tile = (id: string, label: string, value: string) => (
    <div key={id} className="card" data-testid={`pd-tile-${id}`}>
      <span className="card-body" style={{ display: 'block', padding: 12 }}><span className="help">{label}</span><strong style={{ display: 'block', fontSize: 22 }}>{value}</strong></span>
    </div>
  );
  if (!s.has_data) return <p data-testid="pd-empty">{T.noData}</p>;
  return (
    <div>
      <div data-testid="pd-tiles" style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(160px, 1fr))', gap: 12 }}>
        {tile('checks', T.tiles.checks, n(t.checks))}
        {tile('verified', T.tiles.verified, n(t.verified))}
        {tile('spoofs', T.tiles.spoofs, n(t.spoofs_blocked))}
        {tile('roaming', T.tiles.roaming, n(t.roaming_filtered))}
        {tile('tenants', T.tiles.tenants, n(t.tenants_with_checks))}
        {tile('latency', T.tiles.latency, T.ms(t.latency_p95_ms))}
      </div>
      <h3>{T.mixTitle}</h3>
      <OutcomeDonut label={T.mixTitle} slices={s.outcome_mix.map((m) => ({ key: m.outcome, label: T.mixNames[m.outcome] ?? m.outcome, count: m.count }))} />
      <h3>{T.latencyTitle}</h3>
      <p className="help">{T.latencyHelp}</p>
      <SeriesChart kind="latency" points={series.points} target={series.target_ms} label={T.latencyTitle} />
      <h3>{T.checksTitle}</h3>
      <SeriesChart kind="checks" points={series.points} target={series.target_ms} label={T.checksTitle} />
      <h3>{T.reasonsTitle}</h3>
      {s.reasons.length === 0 ? <p>{T.noReasons}</p> : (
        <ul data-testid="pd-reasons">{s.reasons.map((r) => <li key={r.reason}>{`${r.reason}: ${n(r.count)} (${r.share_percent}%)`}</li>)}</ul>
      )}
      <h3>{T.busiestTitle}</h3>
      <table data-testid="pd-busiest" style={{ borderCollapse: 'collapse', width: '100%' }}>
        <thead><tr><th>{T.columns.tenant}</th><th>{T.columns.checks}</th><th>{T.columns.refused}</th><th>{T.columns.roaming}</th><th>{T.columns.spoof}</th><th>{T.columns.p95}</th></tr></thead>
        <tbody>
          {s.busiest.map((r) => (
            <tr key={r.tenant_id}><td>{`${r.name} (${r.code})`}</td><td>{n(r.checks)}</td><td>{n(r.refused)}</td><td>{n(r.roaming)}</td><td>{n(r.spoof)}</td><td>{r.latency_p95_ms === null ? '-' : Math.round(r.latency_p95_ms)}</td></tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
