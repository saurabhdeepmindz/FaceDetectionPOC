/**
 * @file     src/features/monitoring/types/kpis.types.ts
 * @module   Tenant dashboard
 * @description
 *   Dashboard types and the readers of the server's answers.
 *   In plain words: the figures are the server's own and are never added up here; an answer that is not of the expected shape is refused.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN01-003, US-TEN01-004
 * @subtask  ST-TEN01-003-FE-01
 * @contract C-TEN01-03, C-TEN01-04
 */

export interface MixRow {
  outcome: string;
  count: number;
  share_percent: number;
}
export interface ReasonRow {
  reason: string;
  count: number;
  share_percent: number;
}
export interface KpiExtras {
  spoof_reasons: { reason: string; count: number }[];
  busiest: { at: string; checks: number } | null;
  server_errors: number;
}
export interface KpiSummary {
  from: string;
  to: string;
  gate: string | null;
  tiles: { checks: number; spoofs_blocked: number; refused: number; refused_percent: number; latency_p95_ms: number | null; latency_avg_ms: number | null; target_ms: number; roaming_filtered: number; enrolled_profiles: number };
  outcome_mix: MixRow[];
  /** Security decision mix: matched, not matched, refused, roaming filtered, spoof. Older servers send none; then the outcome mix stands in. */
  decision_mix: MixRow[];
  reasons: ReasonRow[];
  allowance: { limit: number; used: number; percent: number };
  extras: KpiExtras | null;
  has_data: boolean;
  tenant_status: string;
  gates: { id: string; name: string }[];
  data_to: string;
}
export interface SeriesPoint {
  at: string;
  checks: number;
  avg_ms: number | null;
  p95_ms: number | null;
}
export interface KpiSeries {
  step: 'hour' | 'day';
  from: string;
  to: string;
  gate: string | null;
  target_ms: number;
  points: SeriesPoint[];
  data_to: string;
}
export interface KpiFilter {
  from: string;
  to: string;
  gate: string;
}
export const EMPTY_KPI_FILTER: KpiFilter = { from: '', to: '', gate: '' };
export type PanelMetric = 'outcome' | 'reason' | 'checks' | 'latency';

const bag = (v: unknown): Record<string, unknown> => (typeof v === 'object' && v !== null && !Array.isArray(v) ? (v as Record<string, unknown>) : {});
const whole = (v: unknown): v is number => typeof v === 'number' && Number.isInteger(v) && v >= 0;
const orNull = (v: unknown): v is number | null => v === null || (typeof v === 'number' && Number.isFinite(v));
const text = (v: unknown): v is string => typeof v === 'string';
const DAY = /^\d{4}-\d{2}-\d{2}$/;

function rows<T>(raw: unknown, one: (r: Record<string, unknown>) => T | null): T[] | null {
  if (!Array.isArray(raw)) return null;
  const out: T[] = [];
  for (const r of raw) {
    const got = one(bag(r));
    if (got === null) return null;
    out.push(got);
  }
  return out;
}

/** The extra panels of the summary; null when the server does not send them (older server) or sends them wrongly. */
function readExtras(value: unknown): KpiExtras | null {
  const x = bag(value);
  const spoofs = rows<{ reason: string; count: number }>(x.spoof_reasons, (r) => (text(r.reason) && whole(r.count) ? { reason: r.reason, count: r.count } : null));
  const busy = x.busiest === null ? null : bag(x.busiest);
  if (!spoofs || !whole(x.server_errors)) return null;
  if (busy !== null && !(text(busy.at) && whole(busy.checks))) return null;
  return { spoof_reasons: spoofs, busiest: busy === null ? null : { at: busy.at as string, checks: busy.checks as number }, server_errors: x.server_errors };
}

/** The summary answer of the server, or null when anything is missing or of the wrong kind. */
export function readKpiSummary(body: unknown): KpiSummary | null {
  const b = bag(body);
  const t = bag(b.tiles);
  const a = bag(b.allowance);
  const mix = rows<MixRow>(b.outcome_mix, (r) => (text(r.outcome) && whole(r.count) && whole(r.share_percent) ? { outcome: r.outcome, count: r.count, share_percent: r.share_percent } : null));
  const reasons = rows<ReasonRow>(b.reasons, (r) => (text(r.reason) && whole(r.count) && whole(r.share_percent) ? { reason: r.reason, count: r.count, share_percent: r.share_percent } : null));
  const gates = rows<{ id: string; name: string }>(b.gates, (r) => (text(r.id) && text(r.name) ? { id: r.id, name: r.name } : null));
  const decision = b.decision_mix === undefined ? mix : rows<MixRow>(b.decision_mix, (r) => (text(r.outcome) && whole(r.count) && whole(r.share_percent) ? { outcome: r.outcome, count: r.count, share_percent: r.share_percent } : null));
  if (!mix || !decision || !reasons || !gates) return null;
  if (!text(b.from) || !DAY.test(b.from) || !text(b.to) || !DAY.test(b.to) || !(b.gate === null || text(b.gate)) || !text(b.tenant_status) || !text(b.data_to) || typeof b.has_data !== 'boolean') return null;
  if (!whole(t.checks) || !whole(t.spoofs_blocked) || !whole(t.refused) || !whole(t.refused_percent) || !whole(t.target_ms) || !orNull(t.latency_p95_ms) || !orNull(t.latency_avg_ms)) return null;
  if (!whole(a.limit) || !whole(a.used) || !whole(a.percent)) return null;
  return {
    from: b.from, to: b.to, gate: b.gate, tiles: { checks: t.checks, spoofs_blocked: t.spoofs_blocked, refused: t.refused, refused_percent: t.refused_percent, latency_p95_ms: t.latency_p95_ms, latency_avg_ms: t.latency_avg_ms, target_ms: t.target_ms, roaming_filtered: whole(t.roaming_filtered) ? t.roaming_filtered : 0, enrolled_profiles: whole(t.enrolled_profiles) ? t.enrolled_profiles : 0 },
    outcome_mix: mix, decision_mix: decision, reasons, extras: readExtras(b.extras), allowance: { limit: a.limit, used: a.used, percent: a.percent }, has_data: b.has_data, tenant_status: b.tenant_status, gates, data_to: b.data_to,
  };
}

/** The series answer of the server, or null. */
export function readKpiSeries(body: unknown): KpiSeries | null {
  const b = bag(body);
  const points = rows<SeriesPoint>(b.points, (r) => (text(r.at) && whole(r.checks) && orNull(r.avg_ms) && orNull(r.p95_ms) ? { at: r.at, checks: r.checks, avg_ms: r.avg_ms, p95_ms: r.p95_ms } : null));
  if (!points || (b.step !== 'hour' && b.step !== 'day') || !text(b.from) || !DAY.test(b.from) || !text(b.to) || !DAY.test(b.to) || !(b.gate === null || text(b.gate)) || !whole(b.target_ms) || !text(b.data_to)) return null;
  return { step: b.step, from: b.from, to: b.to, gate: b.gate, target_ms: b.target_ms, points, data_to: b.data_to };
}
