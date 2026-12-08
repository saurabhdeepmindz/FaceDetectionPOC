/**
 * @file     src/features/api-keys/services/keys.service.test.ts
 * @module   ApiKeys
 * @description
 *   Tests of KeysService.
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
import { describe, expect, it, vi } from 'vitest';

import { KeysService } from './keys.service';

const ID = 'fdk_abcdefgh1234';
const ROW = { key_id: ID, label: 'Gate', scopes: ['enroll'], status: 'active', created_at: '2026-12-08T10:00:00Z', last_used_at: null, revoked_at: null };
const MADE = { key_id: ID, key: `${ID}.secret`, label: 'Gate', scopes: ['enroll'] };
const answer = (status: number, body?: unknown) => vi.fn(async () => ({ status, body }));

describe('KeysService', () => {
  it('lists with GET (TC-TEN05-001-J21)', async () => {
    const transport = answer(200, { items: [ROW] });
    expect(await new KeysService(transport).list()).toEqual({ kind: 'ok', items: [ROW] });
    expect(transport).toHaveBeenCalledWith('/admin/v1/keys', { method: 'GET' });
  });

  it.each([[401, { kind: 'session_ended' }], [403, { kind: 'forbidden' }], [500, { kind: 'failed' }], [0, { kind: 'failed' }], [200, { kind: 'failed' }]])('maps list status %i (TC-TEN05-001-E21)', async (status, expected) => {
    expect(await new KeysService(answer(status, {})).list()).toEqual(expected);
  });

  it('posts a make with the label and scopes (TC-TEN05-002-J21)', async () => {
    const transport = answer(201, MADE);
    expect(await new KeysService(transport).create('Gate', ['enroll'])).toEqual({ kind: 'created', key: MADE });
    expect(transport).toHaveBeenCalledWith('/admin/v1/keys', { method: 'POST', body: { label: 'Gate', scopes: ['enroll'] } });
  });

  it.each([[400, { kind: 'invalid' }], [422, { kind: 'invalid' }], [401, { kind: 'session_ended' }], [403, { kind: 'forbidden' }], [500, { kind: 'failed' }], [201, { kind: 'failed' }]])('maps make status %i (TC-TEN05-002-E21)', async (status, expected) => {
    expect(await new KeysService(answer(status, {})).create('Gate', ['enroll'])).toEqual(expected);
  });

  it('posts a revoke to the key without a body (TC-TEN05-003-J21)', async () => {
    const transport = answer(200, { revoked: true });
    expect(await new KeysService(transport).revoke(ID)).toEqual({ kind: 'revoked' });
    expect(transport).toHaveBeenCalledWith(`/admin/v1/keys/${ID}/revoke`, { method: 'POST' });
  });

  it.each([[401, { kind: 'session_ended' }], [403, { kind: 'forbidden' }], [409, { kind: 'conflict' }], [500, { kind: 'failed' }]])('maps revoke status %i (TC-TEN05-003-E21)', async (status, expected) => {
    expect(await new KeysService(answer(status)).revoke(ID)).toEqual(expected);
  });

  it('never sends an id that is not a key id (TC-TEN05-003-S21)', async () => {
    const transport = answer(200);
    expect(await new KeysService(transport).revoke('../users')).toEqual({ kind: 'failed' });
    expect(transport).not.toHaveBeenCalled();
  });
});
