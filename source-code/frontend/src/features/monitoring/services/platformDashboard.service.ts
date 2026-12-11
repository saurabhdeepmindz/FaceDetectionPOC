/**
 * @file     src/features/monitoring/services/platformDashboard.service.ts
 * @module   Platform dashboard
 * @description
 *   The two calls of the platform dashboard.
 *   In plain words: read the summary and the series for a period and an optional tenant; a badly written filter is refused before any call; every refusal is a named kind.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-03
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT03-020, US-PLT03-021
 * @subtask  ST-PLT03-020-FE-01
 * @contract C-PLT03-20
 */
import { readPlatformSeries, readPlatformSummary } from '../types/platformDashboard.types';
import type { PlatformFilter, PlatformSeries, PlatformSummary } from '../types/platformDashboard.types';

export interface PlatformDashboardTransport {
  (path: string): Promise<{ status: number; body: unknown }>;
}

/** Same site, cookies included, read only; status 0 means the server was not reached. */
export const fetchTransport: PlatformDashboardTransport = async (path) => {
  try {
    const response = await fetch(path, { method: 'GET', credentials: 'include', headers: { Accept: 'application/json' }, cache: 'no-store' });
    return { status: response.status, body: await response.json().catch(() => undefined) };
  } catch {
    return { status: 0, body: undefined };
  }
};

export const PLATFORM_DASHBOARD_API = '/admin/v1/platform/dashboard';
const DAY = /^\d{4}-\d{2}-\d{2}$/;
const ID = /^[0-9a-fA-F-]{36}$/;

type Refusal = { kind: 'invalid' } | { kind: 'forbidden' } | { kind: 'session_ended' } | { kind: 'failed' };
export type PlatformSummaryResult = { kind: 'ok'; summary: PlatformSummary } | Refusal;
export type PlatformSeriesResult = { kind: 'ok'; series: PlatformSeries } | Refusal;

function refusal(status: number): Refusal {
  return status === 400 ? { kind: 'invalid' } : status === 401 ? { kind: 'session_ended' } : status === 403 ? { kind: 'forbidden' } : { kind: 'failed' };
}

/**
 * @class PlatformDashboardService
 * @story US-PLT03-020, US-PLT03-021
 * @subtask ST-PLT03-020-FE-01
 * @contract C-PLT03-20
 * @owasp A01 A03
 * In plain words: `summary(filter)` and `series(filter)`; nothing is sent that is not a day or a tenant id.
 */
export class PlatformDashboardService {
  constructor(private readonly transport: PlatformDashboardTransport = fetchTransport) {}

  private query(filter: PlatformFilter): string | null {
    const params = new URLSearchParams();
    for (const name of ['from', 'to'] as const) {
      if (filter[name] === '') continue;
      if (!DAY.test(filter[name])) return null;
      params.set(name, filter[name]);
    }
    if (filter.tenant !== '') {
      if (!ID.test(filter.tenant)) return null;
      params.set('tenant', filter.tenant);
    }
    return params.toString();
  }

  async summary(filter: PlatformFilter): Promise<PlatformSummaryResult> {
    const q = this.query(filter);
    if (q === null) return { kind: 'invalid' };
    const answer = await this.transport(q ? `${PLATFORM_DASHBOARD_API}?${q}` : PLATFORM_DASHBOARD_API);
    const summary = answer.status === 200 ? readPlatformSummary(answer.body) : null;
    return summary ? { kind: 'ok', summary } : answer.status === 200 ? { kind: 'failed' } : refusal(answer.status);
  }

  async series(filter: PlatformFilter): Promise<PlatformSeriesResult> {
    const q = this.query(filter);
    if (q === null) return { kind: 'invalid' };
    const answer = await this.transport(q ? `${PLATFORM_DASHBOARD_API}/series?${q}` : `${PLATFORM_DASHBOARD_API}/series`);
    const series = answer.status === 200 ? readPlatformSeries(answer.body) : null;
    return series ? { kind: 'ok', series } : answer.status === 200 ? { kind: 'failed' } : refusal(answer.status);
  }
}
