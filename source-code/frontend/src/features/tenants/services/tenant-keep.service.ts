/**
 * @file     src/features/tenants/services/tenant-keep.service.ts
 * @module   Tenant administration
 * @description
 *   The call that sets how many months an offboarded tenant's usage records are kept.
 *   In plain words: an id that is not an identifier is never sent; the server checks the range again and only a Super Administrator may change it.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT01-014
 * @subtask  ST-PLT01-014-FE-01
 * @contract C-PLT01-14
 * @owasp    A01
 */
import { TENANTS_PATH, fetchTransport } from './tenants.service';
import type { TenantTransport } from './tenants.service';

const ID = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i;

export type KeepResult = { kind: 'ok'; months: number } | { kind: 'invalid' } | { kind: 'not_found' } | { kind: 'forbidden' } | { kind: 'session_ended' } | { kind: 'failed' };

export class TenantKeepService {
  constructor(private readonly transport: TenantTransport = fetchTransport) {}

  async setKeepMonths(tenantId: string, months: number): Promise<KeepResult> {
    if (!ID.test(tenantId)) return { kind: 'failed' };
    const answer = await this.transport(`${TENANTS_PATH}/${tenantId}/keep-period`, { method: 'PUT', body: { keep_months: months } });
    switch (answer.status) {
      case 200: {
        const body = answer.body as { keep_months?: unknown } | null;
        return body && Number.isInteger(body.keep_months) ? { kind: 'ok', months: body.keep_months as number } : { kind: 'failed' };
      }
      case 400:
        return { kind: 'invalid' };
      case 401:
        return { kind: 'session_ended' };
      case 403:
        return { kind: 'forbidden' };
      case 404:
        return { kind: 'not_found' };
      default:
        return { kind: 'failed' };
    }
  }
}

export const tenantKeepService = new TenantKeepService();
