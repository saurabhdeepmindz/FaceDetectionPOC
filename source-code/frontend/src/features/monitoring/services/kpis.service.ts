/**
 * @file     src/features/monitoring/services/kpis.service.ts
 * @module   Tenant dashboard
 * @description
 *   kpisService: the dashboard figures, the series and the CSV of a panel.
 *   In plain words: a 401 is a session that ended; a 403 a person who may not read it; a 429 too many exports; the tenant is never sent, the session decides it.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN01-003, US-TEN01-004, US-TEN01-005
 * @subtask  ST-TEN01-003-FE-02
 * @contract C-TEN01-03, C-TEN01-04, C-TEN01-05
 */
import { readKpiSeries, readKpiSummary } from '../types/kpis.types';
import type { KpiFilter, KpiSeries, KpiSummary, PanelMetric } from '../types/kpis.types';

export interface KpisTransport {
  (path: string, kind: 'json' | 'csv'): Promise<{ status: number; body: unknown }>;
}

/** Same site, cookies included; status 0 means the server was not reached; a CSV comes back as text. */
export const fetchTransport: KpisTransport = async (path, kind) => {
  try {
    const response = await fetch(path, { method: 'GET', credentials: 'include', headers: { Accept: kind === 'csv' ? 'text/csv' : 'application/json' }, cache: 'no-store' });
    return { status: response.status, body: kind === 'csv' ? await response.text().catch(() => undefined) : await response.json().catch(() => undefined) };
  } catch {
    return { status: 0, body: undefined };
  }
};

export const KPIS_API = '/admin/v1/kpis';
const DAY = /^\d{4}-\d{2}-\d{2}$/;
const GATE = /^[A-Za-z0-9_.-]{1,100}$/;
const METRICS: readonly PanelMetric[] = ['outcome', 'reason', 'checks', 'latency'];

type Refusal = { kind: 'invalid' } | { kind: 'forbidden' } | { kind: 'session_ended' } | { kind: 'rate_limited' } | { kind: 'failed' };
export type SummaryResult = { kind: 'ok'; summary: KpiSummary } | Refusal;
export type SeriesResult = { kind: 'ok'; series: KpiSeries } | Refusal;
export type PanelExportResult = { kind: 'ok'; text: string; filename: string } | Refusal;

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
 * @class KpisService
 * @story US-TEN01-003, US-TEN01-004, US-TEN01-005
 * @subtask ST-TEN01-003-FE-02
 * @contract C-TEN01-03, C-TEN01-04, C-TEN01-05
 * @owasp A01 A03
 * In plain words: `summary(filter)`, `series(filter)` and `exportCsv(metric, filter)`; a badly written filter is refused before any call.
 */
export class KpisService {
  constructor(private readonly transport: KpisTransport = fetchTransport) {}

  private query(filter: KpiFilter, extra: Record<string, string> = {}): string | null {
    const params = new URLSearchParams();
    for (const name of ['from', 'to'] as const) {
      if (filter[name] === '') continue;
      if (!DAY.test(filter[name])) return null;
      params.set(name, filter[name]);
    }
    if (filter.gate !== '') {
      if (!GATE.test(filter.gate)) return null;
      params.set('gate', filter.gate);
    }
    for (const [k, v] of Object.entries(extra)) params.set(k, v);
    return params.toString();
  }

  async summary(filter: KpiFilter): Promise<SummaryResult> {
    const q = this.query(filter);
    if (q === null) return { kind: 'invalid' };
    const answer = await this.transport(q ? `${KPIS_API}?${q}` : KPIS_API, 'json');
    const summary = answer.status === 200 ? readKpiSummary(answer.body) : null;
    return summary ? { kind: 'ok', summary } : answer.status === 200 ? { kind: 'failed' } : refusal(answer.status);
  }

  async series(filter: KpiFilter): Promise<SeriesResult> {
    const q = this.query(filter);
    if (q === null) return { kind: 'invalid' };
    const answer = await this.transport(q ? `${KPIS_API}/series?${q}` : `${KPIS_API}/series`, 'json');
    const series = answer.status === 200 ? readKpiSeries(answer.body) : null;
    return series ? { kind: 'ok', series } : answer.status === 200 ? { kind: 'failed' } : refusal(answer.status);
  }

  async exportCsv(metric: PanelMetric, filter: KpiFilter): Promise<PanelExportResult> {
    const q = METRICS.includes(metric) ? this.query(filter, { metric, format: 'csv' }) : null;
    if (q === null) return { kind: 'invalid' };
    const answer = await this.transport(`${KPIS_API}/series?${q}`, 'csv');
    if (answer.status !== 200) return refusal(answer.status);
    const body = typeof answer.body === 'string' ? answer.body.replace(/^\uFEFF/, '') : '';
    if (body === '') return { kind: 'failed' };
    const from = filter.from || 'last-7-days';
    return { kind: 'ok', text: `\uFEFF${body}`, filename: `dashboard-${metric}-${from}${filter.to && filter.to !== filter.from ? `-${filter.to}` : ''}.csv` };
  }
}

export const kpisService = new KpisService();
