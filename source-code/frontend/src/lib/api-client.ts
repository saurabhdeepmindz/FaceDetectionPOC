/**
 * @file     src/lib/api-client.ts
 * @module   Front-end shared pieces
 * @description
 *   ApiClient: the one way the console calls the admin API. Cookies travel with every call, no token is ever read or stored by script, and the console header is added to calls that change data.
 *   In plain words: one `request()` for every call: same site only, cookie sent, no token in script, failures turned into ApiError.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-SEC-01
 * @lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
 * @pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/src/lib/api-client.ts
 * @lld-synced v0.1
 * @status   built
 * @story    US-SEC01-015
 * @subtask  ST-SEC01-015-FE-01
 */

import { ApiError } from './api-error';

export const CONSOLE_HEADER = 'X-FDAPI-Console';
export const IDEMPOTENCY_HEADER = 'Idempotency-Key';
const SAFE_METHODS = new Set(['GET', 'HEAD']);
const SAME_SITE_PATH = /^\/(?!\/)[^\\\s:]*$/;

export interface RequestOptions {
  method?: 'GET' | 'POST' | 'PUT' | 'PATCH' | 'DELETE';
  /** A value that is sent as JSON. */
  body?: unknown;
  /** Sent as `Idempotency-Key`; a screen makes one per action, not one per click. */
  idempotencyKey?: string;
  signal?: AbortSignal;
}

/**
 * @class ApiClient
 * @story US-SEC01-015
 * @subtask ST-SEC01-015-FE-01
 * In plain words: `request(path, options)` returns the `data` of a successful answer and throws `ApiError` for anything else.
 * The path must start with one `/` (the same site); a full address is refused so a cookie never goes to another place.
 */
export async function request<T = unknown>(path: string, options: RequestOptions = {}): Promise<T> {
  if (typeof path !== 'string' || !SAME_SITE_PATH.test(path)) throw new ApiError(0, 'BAD_PATH', 'The address is not valid.');
  const method = options.method ?? 'GET';
  const headers: Record<string, string> = { Accept: 'application/json' };
  if (!SAFE_METHODS.has(method)) headers[CONSOLE_HEADER] = '1';
  if (options.idempotencyKey !== undefined) headers[IDEMPOTENCY_HEADER] = options.idempotencyKey;
  const init: RequestInit = { method, headers, credentials: 'include', signal: options.signal };
  if (options.body !== undefined) {
    headers['Content-Type'] = 'application/json';
    init.body = JSON.stringify(options.body);
  }
  let response: Response;
  try {
    response = await fetch(path, init);
  } catch {
    throw new ApiError(0, 'NETWORK', 'The server could not be reached.', 'Check the connection and try again.');
  }
  return read<T>(response);
}

async function read<T>(response: Response): Promise<T> {
  const body: unknown = await response.json().catch(() => undefined);
  if (!response.ok) throw ApiError.from(response.status, body);
  if (typeof body === 'object' && body !== null && 'data' in body) return (body as { data: T }).data;
  return undefined as T;
}
