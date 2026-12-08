/**
 * @file     src/features/api-keys/services/keys.service.ts
 * @module   ApiKeys
 * @description
 *   keysService: list the keys, make one, revoke one.
 *   In plain words: a 401 is a session that ended; a 403 a person who may not do this; a 409 a key already revoked; a bad id is never sent.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-05
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN05-001, US-TEN05-002, US-TEN05-003
 * @subtask  ST-TEN05-001-FE-02
 * @contract C-TEN05-01
 */
import { CONSOLE_HEADER } from '../../../lib/api-client';
import { readCreated, readKeys } from '../types/keys.types';
import type { CreatedKey, KeyRow } from '../types/keys.types';

export interface TransportInit {
  method: 'GET' | 'POST';
  body?: unknown;
}
export type KeysTransport = (path: string, init: TransportInit) => Promise<{ status: number; body: unknown }>;

/** Same site, cookies included, the console header on for a change; status 0 means the server was not reached. */
export const fetchTransport: KeysTransport = async (path, init) => {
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

export const KEYS_PATH = '/admin/v1/keys';
const KEY_ID = /^fdk_[A-Za-z0-9_-]{8,64}$/;

export type KeysListResult = { kind: 'ok'; items: KeyRow[] } | { kind: 'forbidden' } | { kind: 'session_ended' } | { kind: 'failed' };
export type KeyCreateResult = { kind: 'created'; key: CreatedKey } | { kind: 'invalid' } | { kind: 'forbidden' } | { kind: 'session_ended' } | { kind: 'failed' };
export type KeyRevokeResult = { kind: 'revoked' } | { kind: 'forbidden' } | { kind: 'conflict' } | { kind: 'session_ended' } | { kind: 'failed' };

/**
 * @class KeysService
 * @story US-TEN05-001
 * @subtask ST-TEN05-001-FE-02
 * @contract C-TEN05-01
 * @owasp A01 A02 AC-SEC-TEN-05-01
 * In plain words: the whole key comes back once, from the create call; the list never holds it.
 */
export class KeysService {
  constructor(private readonly transport: KeysTransport = fetchTransport) {}

  async list(): Promise<KeysListResult> {
    const answer = await this.transport(KEYS_PATH, { method: 'GET' });
    if (answer.status === 401) return { kind: 'session_ended' };
    if (answer.status === 403) return { kind: 'forbidden' };
    const items = answer.status === 200 ? readKeys(answer.body) : null;
    return items ? { kind: 'ok', items } : { kind: 'failed' };
  }

  async create(label: string, scopes: string[]): Promise<KeyCreateResult> {
    const answer = await this.transport(KEYS_PATH, { method: 'POST', body: { label, scopes } });
    switch (answer.status) {
      case 201: {
        const key = readCreated(answer.body);
        return key ? { kind: 'created', key } : { kind: 'failed' };
      }
      case 400:
      case 422:
        return { kind: 'invalid' };
      case 401:
        return { kind: 'session_ended' };
      case 403:
        return { kind: 'forbidden' };
      default:
        return { kind: 'failed' };
    }
  }

  async revoke(keyId: string): Promise<KeyRevokeResult> {
    if (!KEY_ID.test(keyId)) return { kind: 'failed' };
    const answer = await this.transport(`${KEYS_PATH}/${keyId}/revoke`, { method: 'POST' });
    switch (answer.status) {
      case 200:
        return { kind: 'revoked' };
      case 401:
        return { kind: 'session_ended' };
      case 403:
        return { kind: 'forbidden' };
      case 409:
        return { kind: 'conflict' };
      default:
        return { kind: 'failed' };
    }
  }
}

export const keysService = new KeysService();
