/**
 * @file     src/features/parameters/services/parameters.service.ts
 * @module   Tenant parameters
 * @description
 *   The calls of the three parameter screens.
 *   In plain words: reads, asks, withdraws, decides and exports; the tenant is never sent (the server takes it from the session); every refusal is a named kind.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-05
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT05-003, US-PLT05-004, US-PLT05-006
 * @subtask  ST-PLT05-003-FE-01
 * @contract C-PLT05-03, C-PLT05-04
 */
import { CONSOLE_HEADER } from '../../../lib/api-client';
import { readParameters, readRequest, readRequests, readTenantParameters } from '../types/parameters.types';
import type { HistoryFilter, ParametersAnswer, RequestView, RequestsAnswer, TenantParametersAnswer } from '../types/parameters.types';

export const PARAMETERS_API = '/admin/v1';

export interface ParametersTransport {
  (method: 'GET' | 'POST' | 'PUT' | 'DELETE', path: string, body?: unknown, csv?: boolean): Promise<{ status: number; body: unknown }>;
}

/** Same site, cookies included; status 0 means the server was not reached. */
export const fetchTransport: ParametersTransport = async (method, path, body, csv = false) => {
  try {
    const response = await fetch(path, {
      method,
      credentials: 'include',
      headers: { ...(body === undefined ? { Accept: csv ? 'text/csv' : 'application/json' } : { Accept: 'application/json', 'Content-Type': 'application/json' }), ...(method === 'GET' ? {} : { [CONSOLE_HEADER]: '1' }) },
      body: body === undefined ? undefined : JSON.stringify(body),
      cache: 'no-store',
    });
    return { status: response.status, body: csv ? await response.text().catch(() => '') : await response.json().catch(() => undefined) };
  } catch {
    return { status: 0, body: undefined };
  }
};

export type Refusal = { kind: 'invalid' } | { kind: 'conflict' } | { kind: 'not_found' } | { kind: 'rate_limited' } | { kind: 'forbidden' } | { kind: 'session_ended' } | { kind: 'failed' };
export type ListResult = { kind: 'ok'; data: ParametersAnswer } | Refusal;
export type RequestsResult = { kind: 'ok'; data: RequestsAnswer } | Refusal;
export type TenantValuesResult = { kind: 'ok'; data: TenantParametersAnswer } | Refusal;
export type OneResult = { kind: 'ok'; request: RequestView } | Refusal;
export type DoneResult = { kind: 'ok' } | Refusal;
export type CsvResult = { kind: 'ok'; text: string; filename: string } | Refusal;

function refusal(status: number): Refusal {
  switch (status) {
    case 400:
    case 422:
      return { kind: 'invalid' };
    case 401:
      return { kind: 'session_ended' };
    case 403:
      return { kind: 'forbidden' };
    case 404:
      return { kind: 'not_found' };
    case 409:
      return { kind: 'conflict' };
    case 429:
      return { kind: 'rate_limited' };
    default:
      return { kind: 'failed' };
  }
}

const DAY = /^\d{4}-\d{2}-\d{2}$/;
const KEY = /^[a-z_]{1,60}$/;
const UUID = /^[0-9a-fA-F-]{36}$/;

/** The filter as a query string; anything that is not the expected form is dropped so a typed value can never add a parameter. */
export function queryOf(filter: HistoryFilter, extra: Record<string, string> = {}): string {
  const q = new URLSearchParams(extra);
  if (filter.from && DAY.test(filter.from)) q.set('from', filter.from);
  if (filter.to && DAY.test(filter.to)) q.set('to', filter.to);
  if (filter.key && KEY.test(filter.key)) q.set('key', filter.key);
  if (filter.tenant && UUID.test(filter.tenant)) q.set('tenant', filter.tenant);
  const s = q.toString();
  return s ? `?${s}` : '';
}

/**
 * @class ParametersService
 * @story US-PLT05-003, US-PLT05-004, US-PLT05-006, US-PLT05-008
 * @subtask ST-PLT05-003-FE-02
 * @contract C-PLT05-03, C-PLT05-04, C-PLT05-05
 * @owasp A01 A03
 * In plain words: one method per server route; a request id that is not a whole number above zero is refused before any call.
 */
export class ParametersService {
  constructor(private readonly transport: ParametersTransport = fetchTransport) {}

  async list(): Promise<ListResult> {
    const a = await this.transport('GET', `${PARAMETERS_API}/parameters`);
    const data = a.status === 200 ? readParameters(a.body) : null;
    return data ? { kind: 'ok', data } : a.status === 200 ? { kind: 'failed' } : refusal(a.status);
  }

  async ask(key: string, value: number, reason: string): Promise<OneResult> {
    if (!KEY.test(key) || !Number.isInteger(value)) return { kind: 'invalid' };
    return this.one(await this.transport('POST', `${PARAMETERS_API}/parameter-requests`, { key, value, reason: reason.trim() }), 201);
  }

  async withdraw(id: number): Promise<DoneResult> {
    if (!Number.isInteger(id) || id < 1) return { kind: 'not_found' };
    const a = await this.transport('DELETE', `${PARAMETERS_API}/parameter-requests/${id}`);
    return a.status === 204 ? { kind: 'ok' } : refusal(a.status);
  }

  async dismiss(id: number): Promise<DoneResult> {
    if (!Number.isInteger(id) || id < 1) return { kind: 'not_found' };
    const a = await this.transport('POST', `${PARAMETERS_API}/parameter-requests/${id}/seen`, {});
    return a.status === 204 ? { kind: 'ok' } : refusal(a.status);
  }

  async history(filter: HistoryFilter, before?: number): Promise<RequestsResult> {
    const a = await this.transport('GET', `${PARAMETERS_API}/parameter-history${queryOf(filter, before ? { before: String(before) } : {})}`);
    const data = a.status === 200 ? readRequests(a.body) : null;
    return data ? { kind: 'ok', data } : a.status === 200 ? { kind: 'failed' } : refusal(a.status);
  }

  async exportHistory(filter: HistoryFilter): Promise<CsvResult> {
    const a = await this.transport('GET', `${PARAMETERS_API}/parameter-history/export${queryOf(filter)}`, undefined, true);
    if (a.status !== 200) return refusal(a.status);
    const body = typeof a.body === 'string' ? a.body.replace(/^\uFEFF/, '') : '';
    return body === '' ? { kind: 'failed' } : { kind: 'ok', text: `\uFEFF${body}`, filename: 'parameter-history.csv' };
  }

  async queue(state: string, tenant?: string): Promise<RequestsResult> {
    const q = new URLSearchParams({ state });
    if (tenant && UUID.test(tenant)) q.set('tenant', tenant);
    const a = await this.transport('GET', `${PARAMETERS_API}/platform/parameter-requests?${q.toString()}`);
    const data = a.status === 200 ? readRequests(a.body) : null;
    return data ? { kind: 'ok', data } : a.status === 200 ? { kind: 'failed' } : refusal(a.status);
  }

  async approve(id: number, note: string): Promise<OneResult> {
    if (!Number.isInteger(id) || id < 1) return { kind: 'not_found' };
    return this.one(await this.transport('POST', `${PARAMETERS_API}/platform/parameter-requests/${id}/approve`, { note: note.trim() === '' ? null : note.trim() }), 200);
  }

  async reject(id: number, reason: string): Promise<OneResult> {
    if (!Number.isInteger(id) || id < 1) return { kind: 'not_found' };
    return this.one(await this.transport('POST', `${PARAMETERS_API}/platform/parameter-requests/${id}/reject`, { reason: reason.trim() }), 200);
  }

  async tenantValues(tenantId: string): Promise<TenantValuesResult> {
    if (!UUID.test(tenantId)) return { kind: 'not_found' };
    const a = await this.transport('GET', `${PARAMETERS_API}/platform/tenants/${tenantId}/parameters`);
    const data = a.status === 200 ? readTenantParameters(a.body) : null;
    return data ? { kind: 'ok', data } : a.status === 200 ? { kind: 'failed' } : refusal(a.status);
  }

  async setDirect(tenantId: string, key: string, value: number, reason: string): Promise<OneResult> {
    if (!UUID.test(tenantId) || !KEY.test(key) || !Number.isInteger(value)) return { kind: 'invalid' };
    return this.one(await this.transport('PUT', `${PARAMETERS_API}/platform/tenants/${tenantId}/parameters/${key}`, { value, reason: reason.trim() }), 200);
  }

  private one(a: { status: number; body: unknown }, ok: number): OneResult {
    const request = a.status === ok ? readRequest(a.body) : null;
    return request ? { kind: 'ok', request } : a.status === ok ? { kind: 'failed' } : refusal(a.status);
  }
}

export const parametersService = new ParametersService();
