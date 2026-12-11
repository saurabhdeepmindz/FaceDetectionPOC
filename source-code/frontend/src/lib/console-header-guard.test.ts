/**
 * @file     src/lib/console-header-guard.test.ts
 * @module   Console security
 * @description
 *   Guard test: every console page that changes something sends the console header.
 *   In plain words: the server refuses a change (POST, PUT, DELETE) without the `X-FDAPI-Console` header, so the pages that changed settings, devices, parameters or policy got "not allowed" even for a Super Administrator. This test sends one change through each of those pages' own send function and checks the header is there, and that a plain read does not carry it.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-SEC-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-SEC01-015
 * @subtask  ST-SEC01-015-FE-02
 */
import { afterEach, describe, expect, it, vi } from 'vitest';

import { fetchTransport as authSettings } from '../features/authsettings/services/authsettings.service';
import { fetchTransport as devices } from '../features/devices/services/devices.service';
import { fetchTransport as parameters } from '../features/parameters/services/parameters.service';
import { fetchTransport as policy } from '../features/policy/services/policy.service';
import { CONSOLE_HEADER } from './api-client';

type Send = (method: never, path: string, body?: unknown) => Promise<unknown>;
const PAGES: [string, Send, string[]][] = [
  ['sign-in settings', authSettings as unknown as Send, ['PUT']],
  ['devices', devices as unknown as Send, ['POST']],
  ['parameters', parameters as unknown as Send, ['POST', 'PUT', 'DELETE']],
  ['policy', policy as unknown as Send, ['POST']],
];

const seen = () => {
  const spy = vi.fn().mockResolvedValue(new Response('{}', { status: 200 }));
  vi.stubGlobal('fetch', spy);
  return () => (spy.mock.calls.at(-1)?.[1] as RequestInit).headers as Record<string, string>;
};

describe('every change from the console carries the console header (TC-SEC01-015-F02)', () => {
  afterEach(() => vi.unstubAllGlobals());

  for (const [name, send, methods] of PAGES) {
    for (const method of methods) {
      it(`${name}: ${method} sends ${CONSOLE_HEADER}`, async () => {
        const headers = seen();
        await send(method as never, '/admin/v1/x', method === 'DELETE' ? undefined : { a: 1 });
        expect(headers()[CONSOLE_HEADER]).toBe('1');
      });
    }
    it(`${name}: a read does not send it`, async () => {
      const headers = seen();
      await send('GET' as never, '/admin/v1/x');
      expect(headers()[CONSOLE_HEADER]).toBeUndefined();
    });
  }
});
