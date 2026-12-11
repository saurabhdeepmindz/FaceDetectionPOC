/**
 * @file     src/features/devices/services/devices.service.ts
 * @module   Device registry
 * @description
 *   The calls of the Devices page.
 *   In plain words: list, add, rename, revoke and a new code; the tenant is never sent; every refusal is a named kind.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-API-10
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-API10-003, US-API10-005
 * @subtask  ST-API10-003-FE-03
 * @contract C-API10-03
 */
import { CONSOLE_HEADER } from '../../../lib/api-client';
import { readDevice, readDevices, readIssued } from '../types/devices.types';
import type { DeviceView, DevicesAnswer, IssuedCode } from '../types/devices.types';

export const DEVICES_API = '/admin/v1/devices';

export interface DevicesTransport {
  (method: 'GET' | 'POST', path: string, body?: unknown): Promise<{ status: number; body: unknown }>;
}

/** Same site, cookies included; status 0 means the server was not reached. */
export const fetchTransport: DevicesTransport = async (method, path, body) => {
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

export type Refusal = { kind: 'invalid' } | { kind: 'conflict' } | { kind: 'not_found' } | { kind: 'rate_limited' } | { kind: 'forbidden' } | { kind: 'session_ended' } | { kind: 'failed' };
export type ListResult = { kind: 'ok'; data: DevicesAnswer } | Refusal;
export type OneResult = { kind: 'ok'; device: DeviceView } | Refusal;
export type IssuedResult = { kind: 'ok'; issued: IssuedCode } | Refusal;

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

const SAFE_ID = /^[0-9a-f-]{36}$/i;

/**
 * @class DevicesService
 * @story US-API10-003
 * @subtask ST-API10-003-FE-03
 * @contract C-API10-03
 * @owasp A01 A03
 * In plain words: a device id is only put into a path when it has the form of an id; the pairing code comes back once and is never stored here.
 */
export class DevicesService {
  constructor(private readonly transport: DevicesTransport = fetchTransport) {}

  async list(): Promise<ListResult> {
    const a = await this.transport('GET', DEVICES_API);
    if (a.status !== 200) return refusal(a.status);
    const data = readDevices(a.body);
    return data ? { kind: 'ok', data } : { kind: 'failed' };
  }

  async register(name: string, type: string): Promise<IssuedResult> {
    return this.issued(await this.transport('POST', DEVICES_API, { name: name.trim(), type }), 201);
  }

  async newCode(id: string): Promise<IssuedResult> {
    if (!SAFE_ID.test(id)) return { kind: 'not_found' };
    return this.issued(await this.transport('POST', `${DEVICES_API}/${id}/pairing-code`, {}), 200);
  }

  async rename(id: string, name: string): Promise<OneResult> {
    if (!SAFE_ID.test(id)) return { kind: 'not_found' };
    return this.one(await this.transport('POST', `${DEVICES_API}/${id}/rename`, { name: name.trim() }));
  }

  async setLimit(id: string, limit: number | null): Promise<OneResult> {
    if (!SAFE_ID.test(id)) return { kind: 'not_found' };
    if (limit !== null && (!Number.isInteger(limit) || limit < 1 || limit > 100000)) return { kind: 'invalid' };
    return this.one(await this.transport('POST', `${DEVICES_API}/${id}/limit`, { limit }));
  }

  async revoke(id: string): Promise<OneResult> {
    if (!SAFE_ID.test(id)) return { kind: 'not_found' };
    return this.one(await this.transport('POST', `${DEVICES_API}/${id}/revoke`, {}));
  }

  private one(a: { status: number; body: unknown }): OneResult {
    if (a.status !== 200) return refusal(a.status);
    const device = readDevice(a.body);
    return device ? { kind: 'ok', device } : { kind: 'failed' };
  }

  private issued(a: { status: number; body: unknown }, ok: number): IssuedResult {
    if (a.status !== ok) return refusal(a.status);
    const issued = readIssued(a.body);
    return issued ? { kind: 'ok', issued } : { kind: 'failed' };
  }
}

export const devicesService = new DevicesService();
