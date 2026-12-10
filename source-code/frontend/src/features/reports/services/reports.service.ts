/**
 * @file     src/features/reports/services/reports.service.ts
 * @module   Reports
 * @description
 *   reportsService: asks for one CSV report.
 *   In plain words: a 401 is a session that ended; a 403 is a person who may not read it; a 429 says too many reports; the tenant is never sent, the session decides it.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-API-06
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-API06-001
 * @subtask  ST-API06-001-FE-02
 * @contract C-API06-01
 */
import { REPORT_TYPES } from '../constants/reports.constants';
import type { ReportType } from '../constants/reports.constants';

export interface ReportsTransport {
  (path: string): Promise<{ status: number; body: string | undefined }>;
}

export interface Gate {
  id: string;
  name: string;
}

/** Same site, cookies included; status 0 means the server was not reached. */
export const fetchTransport: ReportsTransport = async (path) => {
  try {
    const response = await fetch(path, { method: 'GET', credentials: 'include', headers: { Accept: 'text/csv' }, cache: 'no-store' });
    return { status: response.status, body: await response.text().catch(() => undefined) };
  } catch {
    return { status: 0, body: undefined };
  }
};

export const REPORTS_API = '/admin/v1/reports';
const DAY = /^\d{4}-\d{2}-\d{2}$/;
const GATE = /^[A-Za-z0-9_.-]{1,100}$/;

export type ReportResult =
  | { kind: 'ok'; text: string; filename: string }
  | { kind: 'invalid' }
  | { kind: 'forbidden' }
  | { kind: 'session_ended' }
  | { kind: 'rate_limited' }
  | { kind: 'failed' };

/**
 * @class ReportsService
 * @story US-API06-001
 * @subtask ST-API06-001-FE-02
 * @contract C-API06-01
 * @owasp A01
 * In plain words: `download(type, from, to, gate)` returns the CSV text and a file name; a badly written type or day is refused here without a call.
 */
export class ReportsService {
  constructor(private readonly transport: ReportsTransport = fetchTransport) {}

  /** The tenant's gates for the choice on the page; an empty list when they cannot be read (the page then offers All gates only). */
  async gates(): Promise<Gate[]> {
    const answer = await this.transport(`${REPORTS_API}/gates`);
    if (answer.status !== 200) return [];
    try {
      const list = (JSON.parse(answer.body ?? '') as { gates?: unknown }).gates;
      return Array.isArray(list) ? list.filter((g): g is Gate => typeof g?.id === 'string' && typeof g?.name === 'string' && GATE.test(g.id)) : [];
    } catch {
      return [];
    }
  }

  async download(type: string, from = '', to = '', gate = ''): Promise<ReportResult> {
    if (!(REPORT_TYPES as readonly string[]).includes(type) || (from !== '' && !DAY.test(from)) || (to !== '' && !DAY.test(to)) || (gate !== '' && !GATE.test(gate))) return { kind: 'invalid' };
    const params = new URLSearchParams({ type });
    if (from) params.set('from', from);
    if (to) params.set('to', to);
    if (gate) params.set('gate', gate);
    const answer = await this.transport(`${REPORTS_API}?${params.toString()}`);
    switch (answer.status) {
      case 200: {
        const text = answer.body ?? '';
        const name = `report-${type as ReportType}-${from || 'last-31-days'}${to ? `-${to}` : ''}${gate ? `-${gate}` : ''}.csv`;
        return text.replace(/^\uFEFF/, '').startsWith('Period,') ? { kind: 'ok', text, filename: name } : { kind: 'failed' };
      }
      case 400:
        return { kind: 'invalid' };
      case 401:
        return { kind: 'session_ended' };
      case 403:
        return { kind: 'forbidden' };
      case 429:
        return { kind: 'rate_limited' };
      default:
        return { kind: 'failed' };
    }
  }
}

export const reportsService = new ReportsService();
