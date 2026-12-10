/**
 * @file     src/features/tenants/services/overview.service.ts
 * @module   Platform overview
 * @description
 *   overviewService: reads the platform overview.
 *   In plain words: a 401 is a session that ended, a 403 a person who may not read it; nothing is sent but the call.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-03
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT03-006, US-PLT03-007, US-PLT03-008
 * @subtask  ST-PLT03-006-FE-12
 * @contract C-PLT03-03
 */
import { readPlatformOverview } from '../types/overview.types';
import type { PlatformOverview } from '../types/overview.types';
import { fetchTransport } from './tenants.service';
import type { TenantTransport } from './tenants.service';

export const OVERVIEW_API = '/admin/v1/overview';
export type OverviewResult = { kind: 'ok'; overview: PlatformOverview } | { kind: 'forbidden' } | { kind: 'session_ended' } | { kind: 'failed' };

/**
 * @class OverviewService
 * @story US-PLT03-006
 * @subtask ST-PLT03-006-FE-11
 * @contract C-PLT03-03
 * @owasp A01
 * In plain words: `read()` gives the overview or the reason it could not be read.
 */
export class OverviewService {
  constructor(private readonly transport: TenantTransport = fetchTransport) {}

  async read(): Promise<OverviewResult> {
    const answer = await this.transport(OVERVIEW_API, { method: 'GET' });
    if (answer.status === 401) return { kind: 'session_ended' };
    if (answer.status === 403) return { kind: 'forbidden' };
    const overview = answer.status === 200 ? readPlatformOverview(answer.body) : null;
    return overview ? { kind: 'ok', overview } : { kind: 'failed' };
  }
}

export const overviewService = new OverviewService();
