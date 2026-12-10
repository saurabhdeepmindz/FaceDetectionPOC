/**
 * @file     src/features/employees/services/employees.service.ts
 * @module   Employees
 * @description
 *   employeesService: list a page, read the group choices, edit an employee, change the state.
 *   In plain words: a 401 is a session that ended; a 403 a person who may not do this; a 404 a person who is gone; a 409 carries its reason in the hint; the version the row was read with is sent back on edit.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-02
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN02-005, US-TEN02-006, US-TEN02-007, US-TEN02-009
 * @subtask  ST-TEN02-005-FE-02
 * @contract C-TEN02-01
 */
import { CONSOLE_HEADER } from '../../../lib/api-client';
import { readEmployee, readGroups, readPage } from '../types/employees.types';
import type { EmployeePage, EmployeeRow, GroupChoice } from '../types/employees.types';

export interface TransportInit {
  method: 'GET' | 'PUT' | 'PATCH' | 'DELETE';
  body?: unknown;
}
export type EmployeesTransport = (path: string, init: TransportInit) => Promise<{ status: number; body: unknown }>;

/** Same site, cookies included, the console header on for a change; status 0 means the server was not reached. */
export const fetchTransport: EmployeesTransport = async (path, init) => {
  const headers: Record<string, string> = { Accept: 'application/json' };
  if (init.method !== 'GET') headers[CONSOLE_HEADER] = '1';
  if (init.body !== undefined) headers['Content-Type'] = 'application/json';
  try {
    const response = await fetch(path, { method: init.method, credentials: 'include', headers, body: init.body === undefined ? undefined : JSON.stringify(init.body), cache: 'no-store' });
    return { status: response.status, body: await response.json().catch(() => undefined) };
  } catch {
    return { status: 0, body: undefined };
  }
};

export const EMPLOYEES_API = '/admin/v1/employees';
export const SITES_API = '/admin/v1/sites';
const ID = /^[0-9a-fA-F-]{36}$/;

export interface ListParams {
  q: string;
  state: string;
  group: string;
  sort: string;
  order: string;
}

export type ListResult = { kind: 'ok'; page: EmployeePage } | { kind: 'invalid' } | { kind: 'forbidden' } | { kind: 'session_ended' } | { kind: 'failed' };
export type GroupsResult = { kind: 'ok'; groups: GroupChoice[] } | { kind: 'failed' };
export type ChangeResult =
  | { kind: 'done'; employee: EmployeeRow }
  | { kind: 'erased' }
  | { kind: 'invalid' }
  | { kind: 'changed' }
  | { kind: 'id_in_group' }
  | { kind: 'invalid_transition' }
  | { kind: 'not_found' }
  | { kind: 'forbidden' }
  | { kind: 'session_ended' }
  | { kind: 'failed' };

const hintOf = (body: unknown): string | undefined => {
  const error = typeof body === 'object' && body !== null ? (body as { error?: unknown }).error : undefined;
  const hint = typeof error === 'object' && error !== null ? (error as { hint?: unknown }).hint : undefined;
  return typeof hint === 'string' ? hint : undefined;
};

function readChange(answer: { status: number; body: unknown }): ChangeResult {
  switch (answer.status) {
    case 200: {
      const employee = readEmployee(answer.body);
      return employee ? { kind: 'done', employee } : { kind: 'failed' };
    }
    case 400:
    case 422:
      return { kind: 'invalid' };
    case 401:
      return { kind: 'session_ended' };
    case 403:
      return { kind: 'forbidden' };
    case 404:
      return { kind: 'not_found' };
    case 409: {
      const hint = hintOf(answer.body);
      return hint === 'changed' ? { kind: 'changed' } : hint === 'id_in_group' ? { kind: 'id_in_group' } : hint === 'invalid_transition' ? { kind: 'invalid_transition' } : { kind: 'failed' };
    }
    default:
      return { kind: 'failed' };
  }
}

/**
 * @class EmployeesService
 * @story US-TEN02-005
 * @subtask ST-TEN02-005-FE-02
 * @contract C-TEN02-01
 * @owasp A01 A03 AC-SEC-TEN-09-04
 * In plain words: the server decides every call again; an id that is not an id is never sent; the search text travels in the address, so the answer is never kept by the browser.
 */
export class EmployeesService {
  constructor(private readonly transport: EmployeesTransport = fetchTransport) {}

  async list(params: ListParams, cursor: string | null): Promise<ListResult> {
    const query = new URLSearchParams();
    if (params.q.trim() !== '') query.set('q', params.q.trim());
    if (params.state !== 'all') query.set('state', params.state);
    if (params.group !== '') query.set('group_id', params.group);
    query.set('sort', params.sort);
    query.set('order', params.order);
    if (cursor) query.set('cursor', cursor);
    const answer = await this.transport(`${EMPLOYEES_API}?${query.toString()}`, { method: 'GET' });
    if (answer.status === 401) return { kind: 'session_ended' };
    if (answer.status === 403) return { kind: 'forbidden' };
    if (answer.status === 400) return { kind: 'invalid' };
    const page = answer.status === 200 ? readPage(answer.body) : null;
    return page ? { kind: 'ok', page } : { kind: 'failed' };
  }

  async groups(): Promise<GroupsResult> {
    const answer = await this.transport(SITES_API, { method: 'GET' });
    const groups = answer.status === 200 ? readGroups(answer.body) : null;
    return groups ? { kind: 'ok', groups } : { kind: 'failed' };
  }

  async edit(row: EmployeeRow, name: string, groupId: string, details: string): Promise<ChangeResult> {
    if (!ID.test(row.id)) return { kind: 'failed' };
    return readChange(await this.transport(`${EMPLOYEES_API}/${row.id}`, { method: 'PUT', body: { name, group_id: groupId, custom_details: details, version: row.version } }));
  }

  /** Erases the person and every face version for good; the server answers only a deletion record id. */
  async erase(id: string): Promise<ChangeResult> {
    if (!ID.test(id)) return { kind: 'failed' };
    const answer = await this.transport(`${EMPLOYEES_API}/${id}`, { method: 'DELETE' });
    return answer.status === 200 ? { kind: 'erased' } : readChange(answer);
  }

  async setActive(id: string, state: 'active' | 'deactivated'): Promise<ChangeResult> {
    if (!ID.test(id)) return { kind: 'failed' };
    return readChange(await this.transport(`${EMPLOYEES_API}/${id}`, { method: 'PATCH', body: { state } }));
  }
}

export const employeesService = new EmployeesService();
