/**
 * @file     src/features/sites/services/sites.service.test.ts
 * @module   Sites
 * @description
 *   Tests of SitesService.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-04
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN04-006, US-TEN04-007, US-TEN04-008, US-TEN04-009, US-TEN04-010
 * @subtask  ST-TEN04-006-FE-02
 * @contract C-TEN04-01
 */
import { describe, expect, it, vi } from 'vitest';

import { SitesService } from './sites.service';

const ID = 'grp_0123456789abcdef0123';
const ROW = { site_id: ID, name: 'Main gate', state: 'active', employee_count: 0 };
const answer = (status: number, body?: unknown) => vi.fn(async () => ({ status, body }));
const refusal = (hint: string) => ({ error: { code: 'CONFLICT', hint } });

describe('SitesService', () => {
  it('lists with GET (TC-TEN04-006-J21)', async () => {
    const transport = answer(200, { items: [ROW] });
    expect(await new SitesService(transport).list()).toEqual({ kind: 'ok', items: [ROW] });
    expect(transport).toHaveBeenCalledWith('/admin/v1/sites', { method: 'GET' });
  });

  it.each([[401, { kind: 'session_ended' }], [403, { kind: 'forbidden' }], [500, { kind: 'failed' }], [0, { kind: 'failed' }], [200, { kind: 'failed' }]])('maps list status %i (TC-TEN04-006-E21)', async (status, expected) => {
    expect(await new SitesService(answer(status, {})).list()).toEqual(expected);
  });

  it('posts an add with a fresh Idempotency-Key each time (TC-TEN04-007-J21)', async () => {
    const transport = answer(201, ROW);
    let n = 0;
    const service = new SitesService(transport, () => `key-${++n}`);
    expect(await service.add('Main gate')).toEqual({ kind: 'done', site: ROW });
    await service.add('Main gate');
    expect(transport).toHaveBeenNthCalledWith(1, '/admin/v1/sites', { method: 'POST', body: { name: 'Main gate' }, idempotencyKey: 'key-1' });
    expect(transport).toHaveBeenNthCalledWith(2, '/admin/v1/sites', { method: 'POST', body: { name: 'Main gate' }, idempotencyKey: 'key-2' });
  });

  it.each([
    [400, undefined, { kind: 'invalid' }],
    [401, undefined, { kind: 'session_ended' }],
    [403, undefined, { kind: 'forbidden' }],
    [409, refusal('duplicate_name'), { kind: 'duplicate' }],
    [409, refusal('too_many'), { kind: 'too_many' }],
    [409, refusal('invalid_transition'), { kind: 'invalid_transition' }],
    [409, {}, { kind: 'failed' }],
    [500, undefined, { kind: 'failed' }],
    [201, {}, { kind: 'failed' }],
  ])('maps change status %i %j (TC-TEN04-007-E21)', async (status, body, expected) => {
    expect(await new SitesService(answer(status, body)).add('Main gate')).toEqual(expected);
  });

  it('patches a rename and a state change (TC-TEN04-008-J21)', async () => {
    const transport = answer(200, ROW);
    const service = new SitesService(transport);
    expect(await service.rename(ID, 'North gate')).toEqual({ kind: 'done', site: ROW });
    expect(await service.setState(ID, 'deactivated')).toEqual({ kind: 'done', site: ROW });
    expect(transport).toHaveBeenNthCalledWith(1, `/admin/v1/sites/${ID}`, { method: 'PATCH', body: { name: 'North gate' } });
    expect(transport).toHaveBeenNthCalledWith(2, `/admin/v1/sites/${ID}`, { method: 'PATCH', body: { state: 'deactivated' } });
  });

  it('never sends an id that is not a group id (TC-TEN04-008-S21)', async () => {
    const transport = answer(200);
    const service = new SitesService(transport);
    expect(await service.rename('../users', 'North gate')).toEqual({ kind: 'failed' });
    expect(await service.setState('x', 'active')).toEqual({ kind: 'failed' });
    expect(transport).not.toHaveBeenCalled();
  });
});
