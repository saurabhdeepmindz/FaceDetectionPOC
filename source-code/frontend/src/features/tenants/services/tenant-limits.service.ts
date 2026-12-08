/**
 * @file     src/features/tenants/services/tenant-limits.service.ts
 * @module   Tenant limits
 * @description
 *   Calls for the capability switches and the allowance of one tenant.
 *   In plain words: three calls; a 401 is a session that ended, a 403 a role that may not, a 404 an unknown tenant, a 409 a tenant that was offboarded; anything else is one failed result; an id of another form is never sent.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-02
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT02-009, US-PLT02-010
 * @subtask  ST-PLT02-009-FE-02
 * @contract C-PLT02-03
 */
import type { TenantTransport } from './tenants.service';
import { TENANTS_PATH, fetchTransport } from './tenants.service';
import { readAllowance, readFeatures } from '../types/tenant-limits.types';
import type { Allowance, Features } from '../types/tenant-limits.types';

const ID = /^[A-Za-z0-9-]{8,64}$/;

type Refusal = { kind: 'invalid' } | { kind: 'not_allowed' } | { kind: 'not_found' } | { kind: 'forbidden' } | { kind: 'session_ended' } | { kind: 'failed' };
export type FeaturesResult = { kind: 'ok'; features: Features } | Refusal;
export type AllowanceResult = { kind: 'ok'; allowance: Allowance } | Refusal;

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
    case 409:
      return { kind: 'not_allowed' };
    default:
      return { kind: 'failed' };
  }
}

/**
 * @class TenantLimitsService
 * @story US-PLT02-009, US-PLT02-010
 * @subtask ST-PLT02-009-FE-02
 * @contract C-PLT02-03
 * In plain words: `getFeatures`, `setFeatures` (only the switches given are sent) and `getAllowance`.
 */
export class TenantLimitsService {
  constructor(private readonly transport: TenantTransport = fetchTransport) {}

  async getFeatures(tenantId: string): Promise<FeaturesResult> {
    if (!ID.test(tenantId)) return { kind: 'failed' };
    const answer = await this.transport(`${TENANTS_PATH}/${tenantId}/features`, { method: 'GET' });
    const features = answer.status === 200 ? readFeatures(answer.body) : null;
    return features ? { kind: 'ok', features } : answer.status === 200 ? { kind: 'failed' } : refusal(answer.status);
  }

  async setFeatures(tenantId: string, features: Partial<Features>): Promise<FeaturesResult> {
    if (!ID.test(tenantId)) return { kind: 'failed' };
    const answer = await this.transport(`${TENANTS_PATH}/${tenantId}/features`, { method: 'PUT', body: { features } });
    const set = answer.status === 200 ? readFeatures(answer.body) : null;
    return set ? { kind: 'ok', features: set } : answer.status === 200 ? { kind: 'failed' } : refusal(answer.status);
  }

  async getAllowance(tenantId: string): Promise<AllowanceResult> {
    if (!ID.test(tenantId)) return { kind: 'failed' };
    const answer = await this.transport(`${TENANTS_PATH}/${tenantId}/allowance`, { method: 'GET' });
    const allowance = answer.status === 200 ? readAllowance(answer.body) : null;
    return allowance ? { kind: 'ok', allowance } : answer.status === 200 ? { kind: 'failed' } : refusal(answer.status);
  }
}

export const tenantLimitsService = new TenantLimitsService();
