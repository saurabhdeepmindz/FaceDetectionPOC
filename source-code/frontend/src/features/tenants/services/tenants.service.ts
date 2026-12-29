/**
 * @file     src/features/tenants/services/tenants.service.ts
 * @module   Tenant administration
 * @description
 *   tenantsService: listTenants, createTenant, resendInvitation.
 *   In plain words: the calls of the tenant routes; every answer becomes a small named result, never raw server text.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-01
 * @lld-file docs/modules/PLT/lld/EPIC-PLT-01/LLD-EPIC-PLT-01-tenant-onboarding-and-lifecycle-v0.1.md
 * @pseudo-source docs/modules/PLT/lld/EPIC-PLT-01/pseudo-code/src/features/tenants/services/tenants.service.ts
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT01-007
 * @subtask  ST-PLT01-007-FE-13
 * @contract C-PLT01-01, C-PLT01-02, C-PLT01-06
 */
import { CONSOLE_HEADER, IDEMPOTENCY_HEADER } from '../../../lib/api-client';
import type { CreateTenantBody, FieldErrors, TenantField } from '../schemas/tenantSchema';
import { TENANT_TEXT } from '../constants/tenant.constants';
import { readCreatedTenant, readTenantDetail, readTenantLimits, readTenantListPage } from '../types/tenant.types';
import type { CreatedTenant, TenantDetail, TenantLimits, TenantListPage, TenantStatus } from '../types/tenant.types';

export interface TransportInit {
  method: 'GET' | 'POST' | 'PUT';
  body?: unknown;
  idempotencyKey?: string;
}
export type TenantTransport = (path: string, init: TransportInit) => Promise<{ status: number; body: unknown }>;

/** Same site, cookies included, the console header on for changes; status 0 means the server was not reached. */
export const fetchTransport: TenantTransport = async (path, init) => {
  const headers: Record<string, string> = { Accept: 'application/json' };
  if (init.method !== 'GET') headers[CONSOLE_HEADER] = '1';
  if (init.idempotencyKey) headers[IDEMPOTENCY_HEADER] = init.idempotencyKey;
  if (init.body !== undefined) headers['Content-Type'] = 'application/json';
  try {
    const response = await fetch(path, { method: init.method, credentials: 'include', headers, body: init.body === undefined ? undefined : JSON.stringify(init.body) });
    return { status: response.status, body: await response.json().catch(() => undefined) };
  } catch {
    return { status: 0, body: undefined };
  }
};

export const TENANTS_PATH = '/admin/v1/tenants';
const ID = /^[A-Za-z0-9-]{8,64}$/;
const FIELD_OF: Record<string, TenantField> = {
  name: 'name', short_code: 'shortCode', primary_contact: 'primaryContact', delivery_type: 'deliveryType', region: 'region',
  requests_per_minute: 'requestsPerMinute', monthly_allowance: 'monthlyAllowance', admin_name: 'adminName', admin_email: 'adminEmail',
};
const MESSAGE_OF: Record<TenantField, string> = {
  name: TENANT_TEXT.errors.name, shortCode: TENANT_TEXT.errors.shortCodeForm, primaryContact: TENANT_TEXT.errors.primaryContact, deliveryType: TENANT_TEXT.errors.deliveryType,
  region: TENANT_TEXT.errors.region, requestsPerMinute: TENANT_TEXT.errors.rpm, monthlyAllowance: TENANT_TEXT.errors.allowance, adminName: TENANT_TEXT.errors.adminName, adminEmail: TENANT_TEXT.errors.adminEmail,
};

export type ListResult = { kind: 'ok'; page: TenantListPage } | { kind: 'forbidden' } | { kind: 'session_ended' } | { kind: 'failed' };
export type DetailResult = { kind: 'ok'; tenant: TenantDetail } | { kind: 'not_found' } | { kind: 'forbidden' } | { kind: 'session_ended' } | { kind: 'failed' };
export type ChangeResult =
  | { kind: 'ok'; tenant: TenantDetail }
  | { kind: 'not_allowed' }
  | { kind: 'invalid' }
  | { kind: 'not_found' }
  | { kind: 'forbidden' }
  | { kind: 'session_ended' }
  | { kind: 'failed' };
export type LimitsResult =
  | { kind: 'ok'; limits: TenantLimits }
  | { kind: 'invalid' }
  | { kind: 'not_allowed' }
  | { kind: 'not_found' }
  | { kind: 'forbidden' }
  | { kind: 'session_ended' }
  | { kind: 'failed' };
export type CreateResult =
  | { kind: 'created'; tenant: CreatedTenant }
  | { kind: 'invalid'; fields: FieldErrors }
  | { kind: 'duplicate'; otherName: string | null }
  | { kind: 'forbidden' }
  | { kind: 'session_ended' }
  | { kind: 'failed' };
export type ResendResult = { kind: 'sent' } | { kind: 'not_sent' } | { kind: 'already_accepted' } | { kind: 'forbidden' } | { kind: 'session_ended' } | { kind: 'failed' };
export type LinkResult = { kind: 'made'; link: string } | { kind: 'already_accepted' } | { kind: 'forbidden' } | { kind: 'session_ended' } | { kind: 'failed' };
export type DeleteResult =
  | { kind: 'ok' }
  | { kind: 'invalid' }
  | { kind: 'not_found' }
  | { kind: 'forbidden' }
  | { kind: 'session_ended' }
  | { kind: 'failed' };
export interface ListQuery {
  q?: string;
  status?: TenantStatus;
  offset?: number;
  limit?: number;
}

const bag = (v: unknown): Record<string, unknown> => (typeof v === 'object' && v !== null ? (v as Record<string, unknown>) : {});
const errorOf = (body: unknown): Record<string, unknown> => bag(bag(body).error);

/** The messages of the wrong fields the server named, in the words of the form; names it does not know are left out. */
function fieldErrors(body: unknown): FieldErrors {
  const out: FieldErrors = {};
  const list = errorOf(body).fields;
  if (!Array.isArray(list)) return out;
  for (const item of list) {
    const field = FIELD_OF[String(bag(item).field)];
    if (field && out[field] === undefined) out[field] = MESSAGE_OF[field];
  }
  return out;
}

/** The name the server gives for a short code in use ("Used by <name>."), or null. */
function otherNameOf(body: unknown): string | null {
  const hint = errorOf(body).hint;
  const m = typeof hint === 'string' ? /^Used by (.{1,200})\.$/.exec(hint) : null;
  return m ? m[1] : null;
}

/**
 * @class tenantsService
 * @story US-PLT01-007, US-PLT01-010, US-PLT01-011
 * @subtask ST-PLT01-007-FE-13, ST-PLT01-010-FE-07, ST-PLT01-011-FE-03
 * @contract C-PLT01-01, C-PLT01-02, C-PLT01-06
 * In plain words: `listTenants`, `createTenant` (one call, the key is made by the caller once per submit) and `resendInvitation`. A 401 is a session that ended;
 * a 403 is a role that may not; a 400 gives the wrong fields in the words of the form; a 409 is a short code in use. Anything else is one failed result.
 */
export class TenantsService {
  constructor(private readonly transport: TenantTransport = fetchTransport) {}

  async listTenants(query: ListQuery = {}): Promise<ListResult> {
    const params = new URLSearchParams();
    if (query.q) params.set('q', query.q);
    if (query.status) params.set('status', query.status);
    if (query.offset !== undefined) params.set('offset', String(query.offset));
    if (query.limit !== undefined) params.set('limit', String(query.limit));
    const qs = params.toString();
    const answer = await this.transport(qs ? `${TENANTS_PATH}?${qs}` : TENANTS_PATH, { method: 'GET' });
    if (answer.status === 401) return { kind: 'session_ended' };
    if (answer.status === 403) return { kind: 'forbidden' };
    const page = answer.status === 200 ? readTenantListPage(answer.body) : null;
    return page ? { kind: 'ok', page } : { kind: 'failed' };
  }

  async getTenant(tenantId: string): Promise<DetailResult> {
    if (!ID.test(tenantId)) return { kind: 'failed' };
    const answer = await this.transport(`${TENANTS_PATH}/${tenantId}`, { method: 'GET' });
    if (answer.status === 401) return { kind: 'session_ended' };
    if (answer.status === 403) return { kind: 'forbidden' };
    if (answer.status === 404) return { kind: 'not_found' };
    const tenant = answer.status === 200 ? readTenantDetail(answer.body) : null;
    return tenant ? { kind: 'ok', tenant } : { kind: 'failed' };
  }

  /** Suspend, reactivate or offboard with a written reason; an offboard carries the short code typed again. A 409 is a step that is not allowed now. */
  async changeStatus(tenantId: string, status: TenantStatus, reason: string, confirm?: string): Promise<ChangeResult> {
    if (!ID.test(tenantId)) return { kind: 'failed' };
    const body = confirm === undefined ? { status, reason } : { status, reason, confirm };
    const answer = await this.transport(`${TENANTS_PATH}/${tenantId}/status`, { method: 'POST', body });
    switch (answer.status) {
      case 200: {
        const tenant = readTenantDetail(answer.body);
        return tenant ? { kind: 'ok', tenant } : { kind: 'failed' };
      }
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

  async setLimits(tenantId: string, limits: TenantLimits): Promise<LimitsResult> {
    if (!ID.test(tenantId)) return { kind: 'failed' };
    const answer = await this.transport(`${TENANTS_PATH}/${tenantId}/limits`, { method: 'PUT', body: limits });
    switch (answer.status) {
      case 200: {
        const set = readTenantLimits(answer.body);
        return set ? { kind: 'ok', limits: set } : { kind: 'failed' };
      }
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

  async createTenant(body: CreateTenantBody, idempotencyKey: string): Promise<CreateResult> {
    const answer = await this.transport(TENANTS_PATH, { method: 'POST', body, idempotencyKey });
    switch (answer.status) {
      case 201: {
        const tenant = readCreatedTenant(answer.body);
        return tenant ? { kind: 'created', tenant } : { kind: 'failed' };
      }
      case 400:
        return { kind: 'invalid', fields: fieldErrors(answer.body) };
      case 401:
        return { kind: 'session_ended' };
      case 403:
        return { kind: 'forbidden' };
      case 409:
        return errorOf(answer.body).code === 'SHORT_CODE_IN_USE' ? { kind: 'duplicate', otherName: otherNameOf(answer.body) } : { kind: 'failed' };
      default:
        return { kind: 'failed' };
    }
  }

  async resendInvitation(tenantId: string): Promise<ResendResult> {
    if (!ID.test(tenantId)) return { kind: 'failed' };
    const answer = await this.transport(`${TENANTS_PATH}/${tenantId}/invitation/resend`, { method: 'POST' });
    if (answer.status === 200) {
      const sent = bag(answer.body).invitation_sent;
      return sent === true ? { kind: 'sent' } : sent === false ? { kind: 'not_sent' } : { kind: 'failed' };
    }
    if (answer.status === 401) return { kind: 'session_ended' };
    if (answer.status === 403) return { kind: 'forbidden' };
    if (answer.status === 409 && errorOf(answer.body).code === 'ALREADY_ACCEPTED') return { kind: 'already_accepted' };
    return { kind: 'failed' };
  }

  /** Asks for a fresh one-time invitation link to hand over by another route; the link is shown once and never kept. */
  async newInvitationLink(tenantId: string): Promise<LinkResult> {
    if (!ID.test(tenantId)) return { kind: 'failed' };
    const answer = await this.transport(`${TENANTS_PATH}/${tenantId}/invitation/link`, { method: 'POST' });
    if (answer.status === 200) {
      const link = bag(answer.body).link;
      return typeof link === 'string' && /^https?:\/\/[^\s]+$/.test(link) ? { kind: 'made', link } : { kind: 'failed' };
    }
    if (answer.status === 401) return { kind: 'session_ended' };
    if (answer.status === 403) return { kind: 'forbidden' };
    if (answer.status === 409 && errorOf(answer.body).code === 'ALREADY_ACCEPTED') return { kind: 'already_accepted' };
    return { kind: 'failed' };
  }

  /** Permanently deletes a tenant and all of its child data after short-code confirmation (Super Administrator only). */
  async deleteTenant(tenantId: string, confirm: string, reason?: string): Promise<DeleteResult> {
    if (!ID.test(tenantId)) return { kind: 'failed' };
    const clean = reason?.trim();
    const body = clean ? { confirm, reason: clean } : { confirm };
    const answer = await this.transport(`${TENANTS_PATH}/${tenantId}/delete`, { method: 'POST', body });
    switch (answer.status) {
      case 200:
        return bag(answer.body).deleted === true ? { kind: 'ok' } : { kind: 'failed' };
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

export const tenantsService = new TenantsService();
