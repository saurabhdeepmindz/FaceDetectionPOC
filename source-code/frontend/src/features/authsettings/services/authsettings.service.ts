/**
 * @file     src/features/authsettings/services/authsettings.service.ts
 * @module   Sign-in settings
 * @description
 *   The two calls of the Sign-in Settings page.
 *   In plain words: read the settings and change some of them; every refusal is a named kind.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-005
 * @subtask  ST-LGN01-005-FE-01
 * @contract C-LGN01-05
 */
import { CONSOLE_HEADER } from '../../../lib/api-client';
import { AUTH_SETTINGS_API } from '../constants/authsettings.constants';
import { readSettings } from '../types/authsettings.types';
import type { AuthSettingsAnswer } from '../types/authsettings.types';

export interface AuthSettingsTransport {
  (method: 'GET' | 'PUT', path: string, body?: unknown): Promise<{ status: number; body: unknown }>;
}

/** Same site, cookies included; status 0 means the server was not reached. */
export const fetchTransport: AuthSettingsTransport = async (method, path, body) => {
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

export type Refusal = { kind: 'invalid' } | { kind: 'rate_limited' } | { kind: 'forbidden' } | { kind: 'session_ended' } | { kind: 'failed' };
export type SettingsResult = { kind: 'ok'; data: AuthSettingsAnswer } | Refusal;

function refusal(status: number): Refusal {
  switch (status) {
    case 400:
    case 422:
      return { kind: 'invalid' };
    case 401:
      return { kind: 'session_ended' };
    case 403:
      return { kind: 'forbidden' };
    case 429:
      return { kind: 'rate_limited' };
    default:
      return { kind: 'failed' };
  }
}

const NAME = /^[a-z_]{1,30}$/;

/**
 * @class AuthSettingsService
 * @story US-LGN01-005
 * @subtask ST-LGN01-005-FE-02
 * @contract C-LGN01-05
 * @owasp A01 A03
 * In plain words: a change is sent only with names of the expected form and whole numbers; the server checks the ranges and the role again.
 */
export class AuthSettingsService {
  constructor(private readonly transport: AuthSettingsTransport = fetchTransport) {}

  async read(): Promise<SettingsResult> {
    return this.answer(await this.transport('GET', AUTH_SETTINGS_API));
  }

  async change(values: Record<string, number>): Promise<SettingsResult> {
    const entries = Object.entries(values);
    if (entries.length === 0 || entries.some(([k, v]) => !NAME.test(k) || !Number.isInteger(v))) return { kind: 'invalid' };
    return this.answer(await this.transport('PUT', AUTH_SETTINGS_API, Object.fromEntries(entries)));
  }

  private answer(a: { status: number; body: unknown }): SettingsResult {
    if (a.status !== 200) return refusal(a.status);
    const data = readSettings(a.body);
    return data ? { kind: 'ok', data } : { kind: 'failed' };
  }
}

export const authSettingsService = new AuthSettingsService();
