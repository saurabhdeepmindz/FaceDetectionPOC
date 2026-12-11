/**
 * @file     src/features/monitoring/types/platformDashboard.types.ts
 * @module   Platform dashboard
 * @description
 *   The shapes of the platform dashboard answers and the readers that check them.
 *   In plain words: the server answer is read strictly; anything missing or of the wrong kind gives null; no field holds a person.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-03
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT03-020, US-PLT03-021
 * @subtask  ST-PLT03-020-FE-01
 * @contract C-PLT03-20
 */

export interface PlatformTiles {
  checks: number;
  verified: number;
  spoofs_blocked: number;
  roaming_filtered: number;
  refused: number;
  refused_percent: number;
  tenants_with_checks: number;
  latency_p95_ms: number | null;
  latency_avg_ms: number | null;
  target_ms: number;
}
export interface PlatformMixRow {
  outcome: string;
  count: number;
  share_percent: number;
}
export interface PlatformReason {
  reason: string;
  count: number;
  share_percent: number;
}
export interface PlatformTenantRow {
  tenant_id: string;
  name: string;
  code: string;
  checks: number;
  refused: number;
  roaming: number;
  spoof: number;
  latency_p95_ms: number | null;
}
export interface PlatformSummary {
  from: string;
  to: string;
  tenant: string | null;
  tiles: PlatformTiles;
  outcome_mix: PlatformMixRow[];
  reasons: PlatformReason[];
  busiest: PlatformTenantRow[];
  tenants: { id: string; name: string; code: string }[];
  has_data: boolean;
  data_to: string;
}
export interface PlatformPoint {
  at: string;
  checks: number;
  avg_ms: number | null;
  p95_ms: number | null;
}
export interface PlatformSeries {
  step: 'hour' | 'day';
  from: string;
  to: string;
  tenant: string | null;
  target_ms: number;
  points: PlatformPoint[];
  data_to: string;
}
export interface PlatformFilter {
  from: string;
  to: string;
  tenant: string;
}
export const EMPTY_PLATFORM_FILTER: PlatformFilter = { from: '', to: '', tenant: '' };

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

/** The summary answer of the server, or null when anything is missing or of the wrong kind. */
export function readPlatformSummary(body: unknown): PlatformSummary | null {
  const b = bag(body);
  const t = bag(b.tiles);
  const mix = rows<PlatformMixRow>(b.outcome_mix, (r) => (text(r.outcome) && whole(r.count) && whole(r.share_percent) ? { outcome: r.outcome, count: r.count, share_percent: r.share_percent } : null));
  const reasons = rows<PlatformReason>(b.reasons, (r) => (text(r.reason) && whole(r.count) && whole(r.share_percent) ? { reason: r.reason, count: r.count, share_percent: r.share_percent } : null));
  const busiest = rows<PlatformTenantRow>(b.busiest, (r) =>
    text(r.tenant_id) && text(r.name) && text(r.code) && whole(r.checks) && whole(r.refused) && whole(r.roaming) && whole(r.spoof) && orNull(r.latency_p95_ms)
      ? { tenant_id: r.tenant_id, name: r.name, code: r.code, checks: r.checks, refused: r.refused, roaming: r.roaming, spoof: r.spoof, latency_p95_ms: r.latency_p95_ms }
      : null);
  const tenants = rows<{ id: string; name: string; code: string }>(b.tenants, (r) => (text(r.id) && text(r.name) && text(r.code) ? { id: r.id, name: r.name, code: r.code } : null));
  if (!mix || !reasons || !busiest || !tenants) return null;
  if (!text(b.from) || !DAY.test(b.from) || !text(b.to) || !DAY.test(b.to) || !(b.tenant === null || text(b.tenant)) || !text(b.data_to) || typeof b.has_data !== 'boolean') return null;
  const ok = whole(t.checks) && whole(t.verified) && whole(t.spoofs_blocked) && whole(t.roaming_filtered) && whole(t.refused) && whole(t.refused_percent) && whole(t.tenants_with_checks) && whole(t.target_ms) && orNull(t.latency_p95_ms) && orNull(t.latency_avg_ms);
  if (!ok) return null;
  return {
    from: b.from, to: b.to, tenant: b.tenant, outcome_mix: mix, reasons, busiest, tenants, has_data: b.has_data, data_to: b.data_to,
    tiles: { checks: t.checks as number, verified: t.verified as number, spoofs_blocked: t.spoofs_blocked as number, roaming_filtered: t.roaming_filtered as number, refused: t.refused as number, refused_percent: t.refused_percent as number, tenants_with_checks: t.tenants_with_checks as number, latency_p95_ms: t.latency_p95_ms as number | null, latency_avg_ms: t.latency_avg_ms as number | null, target_ms: t.target_ms as number },
  };
}

/** The series answer of the server, or null. */
export function readPlatformSeries(body: unknown): PlatformSeries | null {
  const b = bag(body);
  const points = rows<PlatformPoint>(b.points, (r) => (text(r.at) && whole(r.checks) && orNull(r.avg_ms) && orNull(r.p95_ms) ? { at: r.at, checks: r.checks, avg_ms: r.avg_ms, p95_ms: r.p95_ms } : null));
  if (!points || (b.step !== 'hour' && b.step !== 'day') || !text(b.from) || !DAY.test(b.from) || !text(b.to) || !DAY.test(b.to) || !(b.tenant === null || text(b.tenant)) || !whole(b.target_ms) || !text(b.data_to)) return null;
  return { step: b.step, from: b.from, to: b.to, tenant: b.tenant, target_ms: b.target_ms, points, data_to: b.data_to };
}
