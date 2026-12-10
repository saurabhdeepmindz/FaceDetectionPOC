/**
 * @file     src/features/usage/types/usage.types.ts
 * @module   Tenant usage
 * @description
 *   Usage types and the reader of the server's usage answer.
 *   In plain words: the figures are the server's own and are never added up here; an answer that is not of the expected shape is refused.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-08
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN08-001, US-TEN08-002
 * @subtask  ST-TEN08-001-FE-01
 * @contract C-TEN08-01, C-TEN08-02
 */

export interface UsageDay {
  day: string;
  checks: number;
  photos: number;
}

export interface UsageReport {
  month: string;
  allowance: number;
  checks_used: number;
  photos: number;
  share_percent: number;
  limit_reached: boolean;
  warning_80: boolean;
  empty: boolean;
  oldest_month: string;
  days: UsageDay[];
}

const bag = (v: unknown): Record<string, unknown> => (typeof v === 'object' && v !== null && !Array.isArray(v) ? (v as Record<string, unknown>) : {});
const whole = (v: unknown): v is number => typeof v === 'number' && Number.isInteger(v) && v >= 0;
export const MONTH_FORM = /^\d{4}-(0[1-9]|1[0-2])$/;
const DAY_FORM = /^\d{4}-\d{2}-\d{2}$/;

/** The usage answer of the server, or null when any figure is missing or of the wrong kind. */
export function readUsageReport(body: unknown): UsageReport | null {
  const b = bag(body);
  if (typeof b.month !== 'string' || !MONTH_FORM.test(b.month) || typeof b.oldest_month !== 'string' || !MONTH_FORM.test(b.oldest_month)) return null;
  if (!whole(b.allowance) || !whole(b.checks_used) || !whole(b.photos) || !whole(b.share_percent)) return null;
  if (typeof b.limit_reached !== 'boolean' || typeof b.warning_80 !== 'boolean' || typeof b.empty !== 'boolean' || !Array.isArray(b.days)) return null;
  const days: UsageDay[] = [];
  for (const raw of b.days) {
    const d = bag(raw);
    if (typeof d.day !== 'string' || !DAY_FORM.test(d.day) || !whole(d.checks) || !whole(d.photos)) return null;
    days.push({ day: d.day, checks: d.checks, photos: d.photos });
  }
  return { month: b.month, allowance: b.allowance, checks_used: b.checks_used, photos: b.photos, share_percent: b.share_percent, limit_reached: b.limit_reached, warning_80: b.warning_80, empty: b.empty, oldest_month: b.oldest_month, days };
}

/** The months to choose from, newest first: this month back to the oldest kept month. */
export function monthChoices(current: string, oldest: string): string[] {
  const out: string[] = [];
  let [y, m] = current.split('-').map(Number);
  const stop = oldest;
  for (let guard = 0; guard < 24; guard += 1) {
    const text = `${y}-${String(m).padStart(2, '0')}`;
    if (text < stop) break;
    out.push(text);
    m -= 1;
    if (m === 0) {
      m = 12;
      y -= 1;
    }
  }
  return out;
}

export interface PlatformUsageRow {
  tenant_id: string;
  name: string;
  code: string;
  status: string;
  checks: number;
  matched: number;
  not_matched: number;
  refused: number;
  spoof: number;
  photos: number;
}
export type PlatformUsageTotal = Omit<PlatformUsageRow, 'tenant_id' | 'name' | 'code' | 'status'>;

export interface PlatformUsageReport {
  from: string;
  to: string;
  current_month: string;
  oldest_month: string;
  rows: PlatformUsageRow[];
  total: PlatformUsageTotal;
  tenant_options: { id: string; name: string; code: string }[];
  empty: boolean;
  sums_agree: boolean;
}

const FIGURES = ['checks', 'matched', 'not_matched', 'refused', 'spoof', 'photos'] as const;
const readFigures = (b: Record<string, unknown>): PlatformUsageTotal | null => {
  const out: Record<string, number> = {};
  for (const k of FIGURES) {
    if (!whole(b[k])) return null;
    out[k] = b[k] as number;
  }
  return out as unknown as PlatformUsageTotal;
};
const text = (v: unknown, max: number): v is string => typeof v === 'string' && v.length > 0 && v.length <= max;

/** The platform usage answer of the server, or null when any figure is missing or of the wrong kind. */
export function readPlatformUsageReport(body: unknown): PlatformUsageReport | null {
  const b = bag(body);
  for (const k of ['from', 'to', 'current_month', 'oldest_month']) if (typeof b[k] !== 'string' || !MONTH_FORM.test(b[k] as string)) return null;
  const total = readFigures(bag(b.total));
  if (!total || !Array.isArray(b.rows) || !Array.isArray(b.tenant_options) || typeof b.empty !== 'boolean' || typeof b.sums_agree !== 'boolean') return null;
  const rows: PlatformUsageRow[] = [];
  for (const raw of b.rows) {
    const r = bag(raw);
    const figures = readFigures(r);
    if (!figures || !text(r.tenant_id, 64) || !text(r.name, 200) || !text(r.code, 64) || !text(r.status, 32)) return null;
    rows.push({ tenant_id: r.tenant_id, name: r.name, code: r.code, status: r.status, ...figures });
  }
  const options: { id: string; name: string; code: string }[] = [];
  for (const raw of b.tenant_options) {
    const o = bag(raw);
    if (!text(o.id, 64) || !text(o.name, 200) || !text(o.code, 64)) return null;
    options.push({ id: o.id, name: o.name, code: o.code });
  }
  return { from: b.from as string, to: b.to as string, current_month: b.current_month as string, oldest_month: b.oldest_month as string, rows, total, tenant_options: options, empty: b.empty, sums_agree: b.sums_agree };
}
