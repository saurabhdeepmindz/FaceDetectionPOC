/**
 * @file     src/features/monitoring/types/policyChanges.types.ts
 * @module   Audit log
 * @description
 *   The policy-change answer of the server.
 *   In plain words: one list of who changed which policy value, from what to what, and when; anything of the wrong kind gives null.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-06
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN06-004
 * @subtask  ST-TEN06-004-FE-01
 * @contract C-TEN06-03
 */
export interface PolicyChange {
  at: string;
  by: string | null;
  field: string;
  old: string | null;
  new: string | null;
}
export interface PolicyChangeList {
  months: number;
  items: PolicyChange[];
}

const isText = (v: unknown): v is string => typeof v === 'string';
const orNull = (v: unknown): v is string | null => v === null || typeof v === 'string';

/** The list answer of the server, or null when anything is missing or of the wrong kind. */
export function readPolicyChanges(body: unknown): PolicyChangeList | null {
  if (typeof body !== 'object' || body === null) return null;
  const b = body as Record<string, unknown>;
  if (typeof b.months !== 'number' || !Number.isInteger(b.months) || !Array.isArray(b.items)) return null;
  const items: PolicyChange[] = [];
  for (const raw of b.items) {
    if (typeof raw !== 'object' || raw === null) return null;
    const r = raw as Record<string, unknown>;
    if (!isText(r.at) || !orNull(r.by) || !isText(r.field) || !orNull(r.old) || !orNull(r.new)) return null;
    items.push({ at: r.at, by: r.by, field: r.field, old: r.old, new: r.new });
  }
  return { months: b.months, items };
}
