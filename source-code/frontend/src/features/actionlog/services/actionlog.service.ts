/**
 * @file     src/features/actionlog/services/actionlog.service.ts
 * @module   Platform action log
 * @description
 *   The call of the Action Log screen.
 *   In plain words: one read of one page; a typed date that is not in the expected form never reaches the server.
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
import { readLogPage } from '../types/actionlog.types';
import type { LogFilter, LogPage } from '../types/actionlog.types';

export const ACTION_LOG_API = '/admin/v1/platform-audit';

export interface LogTransport {
  (path: string): Promise<{ status: number; body: unknown }>;
}

/** Same site, cookies included; status 0 means the server was not reached. */
export const fetchTransport: LogTransport = async (path) => {
  try {
    const response = await fetch(path, { method: 'GET', credentials: 'include', headers: { Accept: 'application/json' }, cache: 'no-store' });
    return { status: response.status, body: await response.json().catch(() => undefined) };
  } catch {
    return { status: 0, body: undefined };
  }
};

export type LogResult = { kind: 'ok'; page: LogPage } | { kind: 'invalid' } | { kind: 'forbidden' } | { kind: 'session_ended' } | { kind: 'failed' };

const DAY = /^\d{4}-\d{2}-\d{2}$/;

/**
 * @class ActionLogService
 * @story US-PLT04-007
 * @subtask ST-PLT04-007-FE-02
 * @contract C-PLT04-07
 * @owasp A01 A03
 * In plain words: `read(filter, before)` builds the query from checked values only.
 */
export class ActionLogService {
  constructor(private readonly transport: LogTransport = fetchTransport) {}

  async read(filter: LogFilter, before?: number): Promise<LogResult> {
    const q = new URLSearchParams();
    if (filter.from && DAY.test(filter.from)) q.set('from', filter.from);
    if (filter.to && DAY.test(filter.to)) q.set('to', filter.to);
    if (before !== undefined && Number.isInteger(before) && before > 0) q.set('before', String(before));
    const s = q.toString();
    const a = await this.transport(`${ACTION_LOG_API}${s ? `?${s}` : ''}`);
    if (a.status === 200) {
      const page = readLogPage(a.body);
      return page ? { kind: 'ok', page } : { kind: 'failed' };
    }
    if (a.status === 400 || a.status === 422) return { kind: 'invalid' };
    if (a.status === 401) return { kind: 'session_ended' };
    if (a.status === 403) return { kind: 'forbidden' };
    return { kind: 'failed' };
  }
}

export const actionLogService = new ActionLogService();
