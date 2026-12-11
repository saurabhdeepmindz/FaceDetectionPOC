/**
 * @file     src/features/policy/services/policy.service.ts
 * @module   Match policy
 * @description
 *   policyService: read the tenant's values and save them.
 *   In plain words: a 401 is a session that ended; a 403 is a person who may not use the page; a 400 is a value the server refused; the tenant is never sent, the session decides it.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-06
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN06-001, US-TEN06-002
 * @subtask  ST-TEN06-001-FE-02
 * @contract C-TEN06-01, C-TEN06-02
 */
import { CONSOLE_HEADER } from '../../../lib/api-client';
import { FIELDS, PARAMETER_KEY, readPolicy } from '../types/policy.types';
import type { PolicyField, PolicyValues, PolicyView } from '../types/policy.types';

export interface PolicyTransport {
  (method: 'GET' | 'POST', path: string, body?: unknown): Promise<{ status: number; body: unknown }>;
}

/** Same site, cookies included; status 0 means the server was not reached. */
export const fetchTransport: PolicyTransport = async (method, path, body) => {
  try {
    const response = await fetch(path, {
      method,
      credentials: 'include',
      headers: { ...(body === undefined ? { Accept: 'application/json' } : { Accept: 'application/json', 'Content-Type': 'application/json' }), ...(method === 'GET' ? {} : { [CONSOLE_HEADER]: '1' }) },
      body: body === undefined ? undefined : JSON.stringify(body),
      cache: 'no-store',
    });
    return { status: response.status, body: await response.json().catch(() => undefined) };
  } catch {
    return { status: 0, body: undefined };
  }
};

export const POLICY_API = '/admin/v1/policy';
export const PARAMETERS_API = '/admin/v1/parameters';
export const REQUESTS_API = '/admin/v1/parameter-requests';

type Refusal = { kind: 'invalid' } | { kind: 'conflict' } | { kind: 'rate_limited' } | { kind: 'forbidden' } | { kind: 'session_ended' } | { kind: 'failed' };
export type PolicyResult = { kind: 'ok'; view: PolicyView } | Refusal;
export type AskResult = { kind: 'ok'; asked: PolicyField[] } | (Refusal & { asked: PolicyField[] });

function refusal(status: number): Refusal {
  switch (status) {
    case 400:
    case 422:
      return { kind: 'invalid' };
    case 401:
      return { kind: 'session_ended' };
    case 409:
      return { kind: 'conflict' };
    case 429:
      return { kind: 'rate_limited' };
    case 403:
      return { kind: 'forbidden' };
    default:
      return { kind: 'failed' };
  }
}

/** The waiting changes of the four strictness fields, read from the parameters answer; anything unexpected gives none. */
export function readWaiting(body: unknown): NonNullable<PolicyView['waiting']> {
  const out: NonNullable<PolicyView['waiting']> = {};
  const items = typeof body === 'object' && body !== null ? (body as { items?: unknown }).items : null;
  if (!Array.isArray(items)) return out;
  for (const it of items) {
    const row = typeof it === 'object' && it !== null ? (it as Record<string, unknown>) : {};
    const w = typeof row.waiting === 'object' && row.waiting !== null ? (row.waiting as Record<string, unknown>) : null;
    const field = FIELDS.find((f) => PARAMETER_KEY[f].key === row.key);
    if (field && w && typeof w.id === 'number' && typeof w.new_value === 'number') out[field] = { id: w.id, value: w.new_value / PARAMETER_KEY[field].scale };
  }
  return out;
}

/**
 * @class PolicyService
 * @story US-TEN06-001, US-PLT05-003, US-PLT05-020
 * @subtask ST-TEN06-001-FE-02
 * @contract C-TEN06-01, C-PLT05-03
 * @owasp A01 A03
 * In plain words: `read()` reads the values and the changes still waiting; `request(changes, reason)` asks for each changed value (nothing is saved directly any more; the platform administrator approves) and refuses anything else before a call.
 */
export class PolicyService {
  constructor(private readonly transport: PolicyTransport = fetchTransport) {}

  async read(): Promise<PolicyResult> {
    const [answer, parameters] = await Promise.all([this.transport('GET', POLICY_API), this.transport('GET', PARAMETERS_API)]);
    const view = answer.status === 200 ? readPolicy(answer.body) : null;
    if (!view) return answer.status === 200 ? { kind: 'failed' } : refusal(answer.status);
    return { kind: 'ok', view: { ...view, waiting: parameters.status === 200 ? readWaiting(parameters.body) : {} } };
  }

  async request(changes: Partial<PolicyValues>, reason: string): Promise<AskResult> {
    const asked: PolicyField[] = [];
    const text = reason.trim();
    const fields = FIELDS.filter((f) => changes[f] !== undefined);
    if (fields.length === 0 || text.length < 3 || text.length > 300) return { kind: 'invalid', asked };
    for (const f of fields) {
      const value = changes[f];
      if (typeof value !== 'number' || !Number.isFinite(value)) return { kind: 'invalid', asked };
    }
    for (const f of fields) {
      const { key, scale } = PARAMETER_KEY[f];
      const answer = await this.transport('POST', REQUESTS_API, { key, value: Math.round((changes[f] as number) * scale), reason: text });
      if (answer.status !== 201) return { ...refusal(answer.status), asked };
      asked.push(f);
    }
    return { kind: 'ok', asked };
  }
}

export const policyService = new PolicyService();
