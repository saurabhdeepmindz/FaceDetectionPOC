/**
 * @file     src/features/tenants/types/tenant-limits.types.ts
 * @module   Tenant limits
 * @description
 *   Readers of the capability switches and of the allowance of one tenant.
 *   In plain words: a reply that is not exactly what the page expects is treated as no reply; nothing else is read.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-02
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT02-009, US-PLT02-010
 * @subtask  ST-PLT02-009-FE-01
 * @contract C-PLT02-03
 */

export const FEATURE_NAMES = ['infrared', 'standalone_liveness'] as const;
/**
 * @class FeatureName
 * @story US-PLT02-009
 * @subtask ST-PLT02-009-FE-01
 * In plain words: the two capabilities that can be switched on or off for a tenant.
 */
export type FeatureName = (typeof FEATURE_NAMES)[number];
export type Features = Record<FeatureName, boolean>;

/** The allowance of one tenant this month: the server's own figures, never added up on the page. */
export interface Allowance {
  month: string;
  monthly_allowance: number;
  used: number;
  percent: number;
  warned: boolean;
}

const bag = (v: unknown): Record<string, unknown> => (typeof v === 'object' && v !== null && !Array.isArray(v) ? (v as Record<string, unknown>) : {});
const whole = (v: unknown): v is number => typeof v === 'number' && Number.isInteger(v) && v >= 0;

/** `{features: {infrared, standalone_liveness}}` with both switches true or false, or null. */
export function readFeatures(body: unknown): Features | null {
  const f = bag(bag(body).features);
  const out: Partial<Features> = {};
  for (const name of FEATURE_NAMES) {
    if (typeof f[name] !== 'boolean') return null;
    out[name] = f[name] as boolean;
  }
  return out as Features;
}

/** The allowance figures, or null when any of them is missing or of the wrong kind. */
export function readAllowance(body: unknown): Allowance | null {
  const b = bag(body);
  if (typeof b.month !== 'string' || !/^\d{4}-\d{2}-\d{2}$/.test(b.month) || !whole(b.monthly_allowance) || !whole(b.used) || !whole(b.percent) || typeof b.warned !== 'boolean') return null;
  return { month: b.month, monthly_allowance: b.monthly_allowance, used: b.used, percent: b.percent, warned: b.warned };
}
