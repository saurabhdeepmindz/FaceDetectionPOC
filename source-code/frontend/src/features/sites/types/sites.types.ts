/**
 * @file     src/features/sites/types/sites.types.ts
 * @module   Sites
 * @description
 *   The shape of an entry of the sites table.
 *   In plain words: readSites accepts only a complete, well-typed list; readSite only one entry; a damaged answer is a failure.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-04
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN04-006, US-TEN04-007, US-TEN04-008, US-TEN04-009, US-TEN04-010
 * @subtask  ST-TEN04-006-FE-01
 * @contract C-TEN04-01
 */

export interface SiteRow {
  site_id: string;
  name: string;
  state: string;
  employee_count: number;
}

const SITE_ID = /^grp_[a-f0-9]{20}$/;
const isBag = (v: unknown): v is Record<string, unknown> => typeof v === 'object' && v !== null && !Array.isArray(v);

/** One entry, or null when the answer is not the entry shape. */
export function readSite(v: unknown): SiteRow | null {
  if (!isBag(v)) return null;
  const { site_id, name, state, employee_count } = v;
  if (typeof site_id !== 'string' || !SITE_ID.test(site_id) || typeof name !== 'string' || typeof state !== 'string') return null;
  if (typeof employee_count !== 'number' || !Number.isInteger(employee_count) || employee_count < 0) return null;
  return { site_id, name, state, employee_count };
}

/** The rows of the list answer, or null when the answer is not the list shape. */
export function readSites(body: unknown): SiteRow[] | null {
  if (!isBag(body) || !Array.isArray(body.items)) return null;
  const rows = body.items.map(readSite);
  return rows.every((r) => r !== null) ? (rows as SiteRow[]) : null;
}
