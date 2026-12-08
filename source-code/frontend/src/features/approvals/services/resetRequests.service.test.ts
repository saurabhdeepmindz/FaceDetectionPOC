/**
 * @file     src/features/approvals/services/resetRequests.service.test.ts
 * @module   Approvals
 * @description
 *   Tests of the reset request service.
 *   In plain words: every status becomes its result; a bad id is not sent; the key travels as a header.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-011
 * @subtask  ST-LGN01-011-FE-04
 */
import { describe, expect, it, vi } from 'vitest';

import { ResetRequestsService } from './resetRequests.service';

const ID = '11111111-1111-4111-8111-111111111111';
const ROW = { id: ID, username: 'v@a.example', role: 'tenant_viewer', kind: 'password', requested_at: '2026-12-08T09:00:00+00:00', expires_at: '2026-12-15T09:00:00+00:00', locked: false };
const answer = (status: number, body?: unknown) => vi.fn(async () => ({ status, body }));

describe('ResetRequestsService', () => {
  it('lists the rows and asks with GET (TC-LGN01-011-J02)', async () => {
    const transport = answer(200, { items: [ROW] });
    const result = await new ResetRequestsService(transport).list();
    expect(result.kind).toBe('ok');
    expect(transport).toHaveBeenCalledWith('/admin/v1/auth/reset-requests', { method: 'GET' });
  });

  it.each([
    [401, { kind: 'session_ended' }],
    [500, { kind: 'failed' }],
    [0, { kind: 'failed' }],
  ])('maps list status %i (TC-LGN01-011-E01)', async (status, expected) => {
    expect(await new ResetRequestsService(answer(status, {})).list()).toEqual(expected);
  });

  it('is failed when the answer is not the list shape (TC-LGN01-011-E01)', async () => {
    expect(await new ResetRequestsService(answer(200, { items: [{ id: 'x' }] })).list()).toEqual({ kind: 'failed' });
  });

  it('posts the approval with the key and no body (TC-LGN01-011-J01)', async () => {
    const transport = answer(200, { approved: true });
    expect(await new ResetRequestsService(transport).approve(ID, 'key-12345678')).toEqual({ kind: 'approved' });
    expect(transport).toHaveBeenCalledWith(`/admin/v1/auth/reset-requests/${ID}/approve`, { method: 'POST', idempotencyKey: 'key-12345678' });
  });

  it.each([
    [401, 'session_ended'],
    [403, 'forbidden'],
    [404, 'not_found'],
    [409, 'already_decided'],
    [503, 'mail_down'],
    [500, 'failed'],
    [0, 'failed'],
  ])('maps approval status %i to %s (TC-LGN01-011-E02)', async (status, kind) => {
    expect(await new ResetRequestsService(answer(status)).approve(ID, 'key-12345678')).toEqual({ kind });
  });

  it('does not send an id that is not an identifier (TC-LGN01-011-S01)', async () => {
    const transport = answer(200);
    expect(await new ResetRequestsService(transport).approve('../x', 'key-12345678')).toEqual({ kind: 'failed' });
    expect(transport).not.toHaveBeenCalled();
  });
});

describe('ResetRequestsService unlock', () => {
  it('posts to the unlock address of the request without a key (TC-LGN01-003-J05)', async () => {
    const transport = answer(200, { unlocked: true });
    expect(await new ResetRequestsService(transport).unlock(ID)).toEqual({ kind: 'unlocked' });
    expect(transport).toHaveBeenCalledWith(`/admin/v1/auth/reset-requests/${ID}/unlock`, { method: 'POST' });
  });

  it.each([
    [401, 'session_ended'],
    [403, 'forbidden'],
    [404, 'not_found'],
    [500, 'failed'],
    [0, 'failed'],
  ])('maps unlock status %i to %s (TC-LGN01-003-E04)', async (status, kind) => {
    expect(await new ResetRequestsService(answer(status)).unlock(ID)).toEqual({ kind });
  });

  it('does not send an id that is not an identifier (TC-LGN01-003-S02)', async () => {
    const transport = answer(200);
    expect(await new ResetRequestsService(transport).unlock('../x')).toEqual({ kind: 'failed' });
    expect(transport).not.toHaveBeenCalled();
  });
});
