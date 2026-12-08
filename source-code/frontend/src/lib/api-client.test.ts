/**
 * @file     src/lib/api-client.test.ts
 * @module   Front-end shared pieces
 * @description
 *   Unit tests of ApiClient and ApiError.
 *   In plain words: same-site only, cookie always sent, console header on changes, no token, failures as ApiError.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-SEC-01
 * @lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
 * @pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/src/lib/api-client.test.ts
 * @lld-synced v0.1
 * @status   built
 * @story    US-SEC01-015
 * @subtask  ST-SEC01-015-FE-01
 */
import { afterEach, describe, expect, it, vi } from 'vitest';

import { ApiError } from './api-error';
import { request } from './api-client';

function answer(status: number, body: unknown) {
  return vi.fn().mockResolvedValue(new Response(body === undefined ? null : JSON.stringify(body), { status }));
}
const lastInit = (fetchMock: ReturnType<typeof vi.fn>) => fetchMock.mock.calls[0][1] as RequestInit & { headers: Record<string, string> };

afterEach(() => vi.unstubAllGlobals());

describe('request', () => {
  it('sends the cookie, no token and no console header on a read, and returns the data', async () => {
    const fetchMock = answer(200, { request_id: 'r', outcome: 'success', data: { n: 1 }, error: null });
    vi.stubGlobal('fetch', fetchMock);
    expect(await request('/admin/v1/users')).toEqual({ n: 1 });
    const init = lastInit(fetchMock);
    expect(init.credentials).toBe('include');
    expect(init.headers['X-FDAPI-Console']).toBeUndefined();
    expect(Object.keys(init.headers).map((h) => h.toLowerCase())).not.toContain('authorization');
  });

  it.each(['POST', 'PUT', 'PATCH', 'DELETE'] as const)('adds the console header and a JSON body on %s', async (method) => {
    const fetchMock = answer(200, { data: null });
    vi.stubGlobal('fetch', fetchMock);
    await request('/admin/v1/users', { method, body: { a: 1 }, idempotencyKey: 'key-1' });
    const init = lastInit(fetchMock);
    expect(init.headers['X-FDAPI-Console']).toBe('1');
    expect(init.headers['Idempotency-Key']).toBe('key-1');
    expect(init.headers['Content-Type']).toBe('application/json');
    expect(init.body).toBe('{"a":1}');
  });

  it.each(['https://evil.example/x', '//evil.example/x', 'admin/v1/x', '/\\evil.example', '/a b', 'javascript:alert(1)', '', '/x:y'])(
    'refuses the address %j and does not call out',
    async (path) => {
      const fetchMock = answer(200, {});
      vi.stubGlobal('fetch', fetchMock);
      await expect(request(path)).rejects.toMatchObject({ code: 'BAD_PATH' });
      expect(fetchMock).not.toHaveBeenCalled();
    },
  );

  it('turns the standard failure body into ApiError and shows only message and hint', async () => {
    vi.stubGlobal(
      'fetch',
      answer(400, { request_id: 'req-9', outcome: 'error', data: null, error: { code: 'INVALID_REQUEST', message: 'The request is not valid.', hint: 'Check the fields.', fields: [{ field: 'password', rule: 'common_password' }] } }),
    );
    const caught = (await request('/admin/v1/x', { method: 'POST', body: {} }).catch((e: unknown) => e)) as ApiError;
    expect(caught).toBeInstanceOf(ApiError);
    expect(caught).toMatchObject({ status: 400, code: 'INVALID_REQUEST', message: 'The request is not valid.', hint: 'Check the fields.', requestId: 'req-9' });
    expect(caught.fields).toEqual([{ field: 'password', rule: 'common_password' }]);
  });

  it('gives a plain message when the failure body is not the standard one', async () => {
    vi.stubGlobal('fetch', vi.fn().mockResolvedValue(new Response('<html>boom</html>', { status: 502 })));
    const caught = (await request('/admin/v1/x').catch((e: unknown) => e)) as ApiError;
    expect(caught).toMatchObject({ status: 502, code: 'ERROR', message: 'Something went wrong on our side.' });
    expect(caught.message).not.toContain('boom');
  });

  it('says so when the server cannot be reached', async () => {
    vi.stubGlobal('fetch', vi.fn().mockRejectedValue(new TypeError('failed')));
    await expect(request('/admin/v1/x')).rejects.toMatchObject({ status: 0, code: 'NETWORK' });
  });

  it('returns nothing for an answer with no data', async () => {
    vi.stubGlobal('fetch', vi.fn().mockResolvedValue(new Response(null, { status: 204 })));
    expect(await request('/admin/v1/x', { method: 'DELETE' })).toBeUndefined();
  });

  it('never reads or writes browser storage', async () => {
    const reads = vi.spyOn(Storage.prototype, 'getItem');
    const writes = vi.spyOn(Storage.prototype, 'setItem');
    vi.stubGlobal('fetch', answer(200, { data: 1 }));
    await request('/admin/v1/x');
    expect(reads).not.toHaveBeenCalled();
    expect(writes).not.toHaveBeenCalled();
  });
});

describe('ApiError.from', () => {
  it('cuts long text, drops a bad code and ignores non-text parts', () => {
    const caught = ApiError.from(400, { request_id: 'x'.repeat(500), error: { code: 'bad code!', message: 'm'.repeat(1000), hint: 5, fields: [{ field: 'a', rule: 'r' }, 'x', { rule: 'no field' }] } });
    expect(caught.code).toBe('ERROR');
    expect(caught.message).toHaveLength(300);
    expect(caught.hint).toBe('');
    expect(caught.requestId).toHaveLength(64);
    expect(caught.fields).toEqual([{ field: 'a', rule: 'r' }]);
  });

  it.each([null, undefined, 'text', 5, [], { error: 'x' }])('accepts the body %j without throwing', (body) => {
    expect(ApiError.from(400, body).message).toBe('The request was not accepted.');
  });
});
