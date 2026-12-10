/**
 * @file     src/features/tenants/types/overview.types.ts
 * @module   Platform overview
 * @description
 *   Types of the platform overview and the reader of the server's answer.
 *   In plain words: the figures are the server's own and never added up here; an answer of another shape is refused.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-03
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT03-006, US-PLT03-007, US-PLT03-008
 * @subtask  ST-PLT03-006-FE-12
 * @contract C-PLT03-03
 */

export interface OverviewCounts {
  active: number;
  suspended: number;
  offboarded: number;
}
export interface BusiestTenant {
  tenant_id: string;
  name: string;
  code: string;
  checks: number;
  share_percent: number;
}
export interface NearAllowanceTenant {
  tenant_id: string;
  name: string;
  code: string;
  used: number;
  allowance: number;
  percent: number;
}
export interface PlatformOverview {
  month: string;
  counts: OverviewCounts;
  total_tenants: number;
  checks_this_month: number;
  empty: boolean;
  busiest: BusiestTenant[];
  near_allowance: NearAllowanceTenant[];
}

const bag = (v: unknown): Record<string, unknown> => (typeof v === 'object' && v !== null && !Array.isArray(v) ? (v as Record<string, unknown>) : {});
const whole = (v: unknown): v is number => typeof v === 'number' && Number.isInteger(v) && v >= 0;
const text = (v: unknown, max: number): v is string => typeof v === 'string' && v.length > 0 && v.length <= max;

/** The overview answer of the server, or null when any figure is missing or of the wrong kind. */
export function readPlatformOverview(body: unknown): PlatformOverview | null {
  const b = bag(body);
  const c = bag(b.counts);
  if (typeof b.month !== 'string' || !/^\d{4}-(0[1-9]|1[0-2])$/.test(b.month)) return null;
  if (!whole(c.active) || !whole(c.suspended) || !whole(c.offboarded) || !whole(b.total_tenants) || !whole(b.checks_this_month) || typeof b.empty !== 'boolean') return null;
  if (!Array.isArray(b.busiest) || !Array.isArray(b.near_allowance)) return null;
  const busiest: BusiestTenant[] = [];
  for (const raw of b.busiest) {
    const r = bag(raw);
    if (!text(r.tenant_id, 64) || !text(r.name, 200) || !text(r.code, 64) || !whole(r.checks) || !whole(r.share_percent)) return null;
    busiest.push({ tenant_id: r.tenant_id, name: r.name, code: r.code, checks: r.checks, share_percent: r.share_percent });
  }
  const near: NearAllowanceTenant[] = [];
  for (const raw of b.near_allowance) {
    const r = bag(raw);
    if (!text(r.tenant_id, 64) || !text(r.name, 200) || !text(r.code, 64) || !whole(r.used) || !whole(r.allowance) || !whole(r.percent)) return null;
    near.push({ tenant_id: r.tenant_id, name: r.name, code: r.code, used: r.used, allowance: r.allowance, percent: r.percent });
  }
  return { month: b.month, counts: { active: c.active, suspended: c.suspended, offboarded: c.offboarded }, total_tenants: b.total_tenants, checks_this_month: b.checks_this_month, empty: b.empty, busiest, near_allowance: near };
}
