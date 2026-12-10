/**
 * @file     src/features/usage/services/usage.service.ts
 * @module   Tenant usage
 * @description
 *   usageService: the month report and the CSV of a period.
 *   In plain words: a 401 is a session that ended; a 403 is a person who may not read it; a 429 says too many exports; the tenant is never sent, the session decides it.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-08
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN08-001, US-TEN08-002
 * @subtask  ST-TEN08-001-FE-02
 * @contract C-TEN08-01, C-TEN08-02
 */
import { MONTH_FORM, readPlatformUsageReport, readUsageReport } from '../types/usage.types';
import type { PlatformUsageReport, UsageReport } from '../types/usage.types';

export interface UsageTransport {
  (path: string, kind: 'json' | 'csv'): Promise<{ status: number; body: unknown }>;
}

/** Same site, cookies included; status 0 means the server was not reached; a CSV comes back as text. */
export const fetchTransport: UsageTransport = async (path, kind) => {
  try {
    const response = await fetch(path, { method: 'GET', credentials: 'include', headers: { Accept: kind === 'csv' ? 'text/csv' : 'application/json' }, cache: 'no-store' });
    return { status: response.status, body: kind === 'csv' ? await response.text().catch(() => undefined) : await response.json().catch(() => undefined) };
  } catch {
    return { status: 0, body: undefined };
  }
};

export const USAGE_API = '/admin/v1/usage';
const DAY = /^\d{4}-\d{2}-\d{2}$/;

type Refusal = { kind: 'invalid' } | { kind: 'forbidden' } | { kind: 'session_ended' } | { kind: 'rate_limited' } | { kind: 'failed' };
export type ReportResult = { kind: 'ok'; report: UsageReport } | Refusal;
export type PlatformReportResult = { kind: 'ok'; report: PlatformUsageReport } | Refusal;
export interface PlatformFilter {
  from?: string;
  to?: string;
  tenant?: string;
}
const TENANT_ID = /^[A-Za-z0-9-]{8,64}$/;
export type ExportResult = { kind: 'ok'; text: string; filename: string } | Refusal;

function refusal(status: number): Refusal {
  switch (status) {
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

/**
 * @class UsageService
 * @story US-TEN08-001, US-TEN08-002
 * @subtask ST-TEN08-001-FE-02
 * @contract C-TEN08-01, C-TEN08-02
 * @owasp A01
 * In plain words: `report(month?)` reads one month; `exportCsv(from, to)` reads the CSV of a period.
 */
export class UsageService {
  constructor(private readonly transport: UsageTransport = fetchTransport) {}

  async report(month?: string): Promise<ReportResult> {
    if (month !== undefined && !MONTH_FORM.test(month)) return { kind: 'invalid' };
    const answer = await this.transport(month === undefined ? USAGE_API : `${USAGE_API}?month=${month}`, 'json');
    const report = answer.status === 200 ? readUsageReport(answer.body) : null;
    return report ? { kind: 'ok', report } : answer.status === 200 ? { kind: 'failed' } : refusal(answer.status);
  }

  private platformQuery(filter: PlatformFilter, csv: boolean): string | null {
    const params = new URLSearchParams();
    if (filter.from !== undefined) params.set('from', filter.from);
    if (filter.to !== undefined) params.set('to', filter.to);
    if (filter.tenant) params.set('tenant', filter.tenant);
    if ((filter.from !== undefined && !MONTH_FORM.test(filter.from)) || (filter.to !== undefined && !MONTH_FORM.test(filter.to)) || (filter.tenant && !TENANT_ID.test(filter.tenant))) return null;
    if (csv) params.set('format', 'csv');
    const q = params.toString();
    return q ? `${USAGE_API}?${q}` : USAGE_API;
  }

  async platformReport(filter: PlatformFilter = {}): Promise<PlatformReportResult> {
    const path = this.platformQuery(filter, false);
    if (path === null) return { kind: 'invalid' };
    const answer = await this.transport(path, 'json');
    const report = answer.status === 200 ? readPlatformUsageReport(answer.body) : null;
    return report ? { kind: 'ok', report } : answer.status === 200 ? { kind: 'failed' } : refusal(answer.status);
  }

  async exportPlatformCsv(filter: PlatformFilter = {}): Promise<ExportResult> {
    const path = this.platformQuery(filter, true);
    if (path === null) return { kind: 'invalid' };
    const answer = await this.transport(path, 'csv');
    if (answer.status !== 200) return refusal(answer.status);
    const body = typeof answer.body === 'string' ? answer.body.replace(/^\uFEFF/, '') : '';
    const from = filter.from ?? 'this-month';
    const to = filter.to && filter.to !== filter.from ? `-${filter.to}` : '';
    return body.startsWith('Tenant,Code,Status,Checks') ? { kind: 'ok', text: `\uFEFF${body}`, filename: `platform-usage-${from}${to}.csv` } : { kind: 'failed' };
  }

  async exportCsv(from: string, to: string): Promise<ExportResult> {
    if (!DAY.test(from) || !DAY.test(to)) return { kind: 'invalid' };
    const answer = await this.transport(`${USAGE_API}/export?from=${from}&to=${to}&format=csv`, 'csv');
    if (answer.status === 200) return typeof answer.body === 'string' && answer.body.startsWith('day,checks,photos') ? { kind: 'ok', text: answer.body, filename: `usage-${from}-${to}.csv` } : { kind: 'failed' };
    return refusal(answer.status);
  }
}

export const usageService = new UsageService();
