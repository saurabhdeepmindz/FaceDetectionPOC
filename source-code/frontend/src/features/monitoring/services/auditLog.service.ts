/**
 * @file     src/features/monitoring/services/auditLog.service.ts
 * @module   Audit log
 * @description
 *   auditLogService: a page of checks, one check and the CSV of a period.
 *   In plain words: a 401 is a session that ended; a 403 a person who may not read it; a 404 a check that is gone; a 429 too many exports; the tenant is never sent, the session decides it.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-07
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN07-002, US-TEN07-003, US-TEN07-004
 * @subtask  ST-TEN07-002-FE-02
 * @contract C-TEN07-01, C-TEN07-02, C-TEN07-03
 */
import { readLogDetail, readLogPage } from '../types/auditLog.types';
import type { LogDetail, LogFilter, LogPage } from '../types/auditLog.types';

export interface AuditLogTransport {
  (path: string, kind: 'json' | 'csv'): Promise<{ status: number; body: unknown }>;
}

/** Same site, cookies included; status 0 means the server was not reached; a CSV comes back as text. */
export const fetchTransport: AuditLogTransport = async (path, kind) => {
  try {
    const response = await fetch(path, { method: 'GET', credentials: 'include', headers: { Accept: kind === 'csv' ? 'text/csv' : 'application/json' }, cache: 'no-store' });
    return { status: response.status, body: kind === 'csv' ? await response.text().catch(() => undefined) : await response.json().catch(() => undefined) };
  } catch {
    return { status: 0, body: undefined };
  }
};

export const LOGS_API = '/admin/v1/logs';
const DAY = /^\d{4}-\d{2}-\d{2}$/;
const WORD = /^[A-Za-z0-9_.-]{1,100}$/;
const KIND = /^(passed|spoof|roaming)$/;
const SEARCH = /^[A-Za-z0-9 _.@-]{1,60}$/;
const CURSOR = /^[A-Za-z0-9_-]{1,120}$/;

type Refusal = { kind: 'invalid' } | { kind: 'forbidden' } | { kind: 'session_ended' } | { kind: 'rate_limited' } | { kind: 'not_found' } | { kind: 'failed' };
export type PageResult = { kind: 'ok'; page: LogPage } | Refusal;
export type DetailResult = { kind: 'ok'; detail: LogDetail } | Refusal;
export type LogExportResult = { kind: 'ok'; text: string; filename: string } | Refusal;

function refusal(status: number): Refusal {
  switch (status) {
    case 400:
      return { kind: 'invalid' };
    case 401:
      return { kind: 'session_ended' };
    case 403:
      return { kind: 'forbidden' };
    case 404:
      return { kind: 'not_found' };
    case 429:
      return { kind: 'rate_limited' };
    default:
      return { kind: 'failed' };
  }
}

/**
 * @class AuditLogService
 * @story US-TEN07-002, US-TEN07-003, US-TEN07-004
 * @subtask ST-TEN07-002-FE-02
 * @contract C-TEN07-01, C-TEN07-02, C-TEN07-03
 * @owasp A01 A03
 * In plain words: `page(filter, cursor?)` reads rows, `detail(id)` one check, `exportCsv(filter)` the file; a filter that is badly written is refused before any call.
 */
export class AuditLogService {
  constructor(private readonly transport: AuditLogTransport = fetchTransport) {}

  private query(filter: LogFilter, extra: Record<string, string>): string | null {
    const params = new URLSearchParams();
    for (const name of ['from', 'to'] as const) {
      if (filter[name] === '') continue;
      if (!DAY.test(filter[name])) return null;
      params.set(name, filter[name]);
    }
    for (const name of ['outcome', 'call', 'group', 'key', 'check'] as const) {
      const value = filter[name].trim();
      if (value === '') continue;
      if (!WORD.test(value)) return null;
      params.set(name, value);
    }
    const kind = (filter.kind ?? '').trim();
    if (kind !== '') {
      if (!KIND.test(kind)) return null;
      params.set('kind', kind);
    }
    const search = (filter.search ?? '').trim();
    if (search !== '') {
      if (!SEARCH.test(search)) return null;
      params.set('search', search);
    }
    for (const [k, v] of Object.entries(extra)) params.set(k, v);
    const q = params.toString();
    return q ? `${LOGS_API}?${q}` : LOGS_API;
  }

  async page(filter: LogFilter, cursor?: string | null, limit?: number): Promise<PageResult> {
    if (cursor && !CURSOR.test(cursor)) return { kind: 'invalid' };
    const extra: Record<string, string> = {};
    if (cursor) extra.cursor = cursor;
    if (limit !== undefined) extra.limit = String(limit);
    const path = this.query(filter, extra);
    if (path === null) return { kind: 'invalid' };
    const answer = await this.transport(path, 'json');
    const page = answer.status === 200 ? readLogPage(answer.body) : null;
    return page ? { kind: 'ok', page } : answer.status === 200 ? { kind: 'failed' } : refusal(answer.status);
  }

  async detail(id: string): Promise<DetailResult> {
    if (!WORD.test(id)) return { kind: 'not_found' };
    const answer = await this.transport(`${LOGS_API}/${encodeURIComponent(id)}`, 'json');
    const detail = answer.status === 200 ? readLogDetail(answer.body) : null;
    return detail ? { kind: 'ok', detail } : answer.status === 200 ? { kind: 'failed' } : refusal(answer.status);
  }

  async exportCsv(filter: LogFilter): Promise<LogExportResult> {
    const path = this.query(filter, { format: 'csv' });
    if (path === null) return { kind: 'invalid' };
    const answer = await this.transport(path, 'csv');
    if (answer.status !== 200) return refusal(answer.status);
    const body = typeof answer.body === 'string' ? answer.body.replace(/^\uFEFF/, '') : '';
    if (!body.startsWith('Time (IST),Check id')) return { kind: 'failed' };
    const from = filter.from || 'last-7-days';
    return { kind: 'ok', text: `\uFEFF${body}`, filename: `check-log-${from}${filter.to && filter.to !== filter.from ? `-${filter.to}` : ''}.csv` };
  }
}

export const auditLogService = new AuditLogService();
