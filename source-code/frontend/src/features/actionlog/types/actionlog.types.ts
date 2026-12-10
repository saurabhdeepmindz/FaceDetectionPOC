/**
 * @file     src/features/actionlog/types/actionlog.types.ts
 * @module   Platform action log
 * @description
 *   The shape of the action log answer.
 *   In plain words: the reader returns the typed page or null when anything is missing or of the wrong kind.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-04
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT04-007
 * @subtask  ST-PLT04-007-FE-01
 * @contract C-PLT04-07
 */

export interface LogEntry {
  id: number;
  at: string;
  by: string | null;
  action: string;
  target: string | null;
  result: string;
}

export interface LogPage {
  items: LogEntry[];
  next_before: number | null;
}

export interface LogFilter {
  from?: string;
  to?: string;
}

const bag = (v: unknown): Record<string, unknown> => (typeof v === 'object' && v !== null && !Array.isArray(v) ? (v as Record<string, unknown>) : {});
const orNull = (v: unknown): string | null => (typeof v === 'string' ? v : null);

function readEntry(raw: unknown): LogEntry | null {
  const b = bag(raw);
  if (typeof b.id !== 'number' || typeof b.at !== 'string' || typeof b.action !== 'string' || typeof b.result !== 'string') return null;
  return { id: b.id, at: b.at, by: orNull(b.by), action: b.action, target: orNull(b.target), result: b.result };
}

export function readLogPage(body: unknown): LogPage | null {
  const b = bag(body);
  if (!Array.isArray(b.items)) return null;
  const items = b.items.map(readEntry);
  if (!items.every((i): i is LogEntry => i !== null)) return null;
  return { items, next_before: typeof b.next_before === 'number' ? b.next_before : null };
}
