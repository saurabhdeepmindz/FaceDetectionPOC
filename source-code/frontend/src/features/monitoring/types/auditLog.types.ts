/**
 * @file     src/features/monitoring/types/auditLog.types.ts
 * @module   Audit log
 * @description
 *   Audit log types and the readers of the server's answers.
 *   In plain words: the rows are the server's own; an answer that is not of the expected shape is refused.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-07
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN07-002, US-TEN07-003
 * @subtask  ST-TEN07-002-FE-01
 * @contract C-TEN07-01, C-TEN07-02
 */

export interface LogRow {
  check_id: string;
  time: string;
  key_prefix: string;
  group: string;
  call: string;
  outcome: string;
  reason_code: string | null;
  total_ms: number | null;
  photos: number;
  /** The name of the device whose key made the call, when it was a device. */
  device: string | null;
  /** The person the check was about (outside ID and name), when the check kept one. */
  person?: { id: string; name: string | null } | null;
  /** How close the match was, 0 to 100, when the check scored one. */
  match_percent?: number | null;
}

export interface LogPage {
  rows: LogRow[];
  next_cursor: string | null;
  from: string;
  to: string;
  retention_days: number;
  empty: boolean;
}

export interface LogDetail extends LogRow {
  steps: Record<string, number>;
  strictness: string | null;
  liveness_pass_mark: number | null;
}

export interface LogFilter {
  from: string;
  to: string;
  outcome: string;
  call: string;
  group: string;
  key: string;
  check: string;
  /** Quick view: passed, spoof or roaming. Optional so older callers stay valid. */
  kind?: string;
  /** Free text: request id, reason code, outside ID or name. */
  search?: string;
}

export const EMPTY_FILTER: LogFilter = { from: '', to: '', outcome: '', call: '', group: '', key: '', check: '' };

const bag = (v: unknown): Record<string, unknown> => (typeof v === 'object' && v !== null && !Array.isArray(v) ? (v as Record<string, unknown>) : {});
const text = (v: unknown): v is string => typeof v === 'string';
const DAY = /^\d{4}-\d{2}-\d{2}$/;

function readPerson(v: unknown): { id: string; name: string | null } | null {
  const p = bag(v);
  return text(p.id) ? { id: p.id, name: text(p.name) ? p.name : null } : null;
}

function readRow(raw: unknown): LogRow | null {
  const r = bag(raw);
  if (!text(r.check_id) || !text(r.time) || !text(r.key_prefix) || !text(r.group) || !text(r.call) || !text(r.outcome)) return null;
  if (!(r.reason_code === null || text(r.reason_code)) || !(r.total_ms === null || typeof r.total_ms === 'number') || typeof r.photos !== 'number') return null;
  return { check_id: r.check_id, time: r.time, key_prefix: r.key_prefix, group: r.group, call: r.call, outcome: r.outcome, reason_code: r.reason_code, total_ms: r.total_ms, photos: r.photos, device: text(r.device) ? r.device : null, person: readPerson(r.person), match_percent: typeof r.match_percent === 'number' ? r.match_percent : null };
}

/** A page of the audit log, or null when anything is missing or of the wrong kind. */
export function readLogPage(body: unknown): LogPage | null {
  const b = bag(body);
  if (!Array.isArray(b.rows) || !(b.next_cursor === null || text(b.next_cursor)) || !text(b.from) || !DAY.test(b.from) || !text(b.to) || !DAY.test(b.to)) return null;
  if (typeof b.retention_days !== 'number' || typeof b.empty !== 'boolean') return null;
  const rows: LogRow[] = [];
  for (const raw of b.rows) {
    const row = readRow(raw);
    if (!row) return null;
    rows.push(row);
  }
  return { rows, next_cursor: b.next_cursor, from: b.from, to: b.to, retention_days: b.retention_days, empty: b.empty };
}

/** One check with its steps, or null. */
export function readLogDetail(body: unknown): LogDetail | null {
  const row = readRow(body);
  const b = bag(body);
  const steps = bag(b.steps);
  if (!row || Object.values(steps).some((v) => typeof v !== 'number')) return null;
  if (!(b.strictness === null || text(b.strictness)) || !(b.liveness_pass_mark === null || typeof b.liveness_pass_mark === 'number')) return null;
  return { ...row, steps: steps as Record<string, number>, strictness: b.strictness as string | null, liveness_pass_mark: b.liveness_pass_mark as number | null };
}
