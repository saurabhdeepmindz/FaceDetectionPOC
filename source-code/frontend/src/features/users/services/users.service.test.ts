/**
 * @file     src/features/users/services/users.service.test.ts
 * @module   Users
 * @description
 *   Tests of UsersService.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-003
 * @subtask  ST-LGN01-003-FE-02
 * @contract C-LGN01-03
 */
import { describe, expect, it, vi } from 'vitest';

import { UsersService } from './users.service';

const ID = '11111111-1111-4111-8111-111111111111';
const ROW = {
  id: ID,
  username: 'v@a.example',
  role: 'tenant_viewer',
  status: 'active',
  locked: true,
};
const answer = (status: number, body?: unknown) => vi.fn(async () => ({ status, body }));

describe('UsersService', () => {
  it('lists with GET (TC-LGN01-003-J21)', async () => {
    const transport = answer(200, { items: [ROW] });
    expect((await new UsersService(transport).list()).kind).toBe('ok');
    expect(transport).toHaveBeenCalledWith('/admin/v1/users', {
      method: 'GET',
    });
  });

  it.each([
    [401, { kind: 'session_ended' }],
    [500, { kind: 'failed' }],
    [0, { kind: 'failed' }],
    [200, { kind: 'failed' }],
  ])('maps list status %i (TC-LGN01-003-E21)', async (status, expected) => {
    expect(await new UsersService(answer(status, {})).list()).toEqual(expected);
  });

  it('posts an unlock to the account without a key (TC-LGN01-003-J22)', async () => {
    const transport = answer(200, { unlocked: true });
    expect(await new UsersService(transport).unlock(ID)).toEqual({
      kind: 'unlocked',
    });
    expect(transport).toHaveBeenCalledWith(`/admin/v1/users/${ID}/unlock`, {
      method: 'POST',
    });
  });

  it.each([
    [401, 'session_ended'],
    [403, 'forbidden'],
    [404, 'not_found'],
    [500, 'failed'],
    [0, 'failed'],
  ])('maps unlock status %i to %s (TC-LGN01-003-E22)', async (status, kind) => {
    expect(await new UsersService(answer(status)).unlock(ID)).toEqual({ kind });
  });

  it('never sends an id that is not an identifier (TC-LGN01-003-S20)', async () => {
    const transport = answer(200);
    expect(await new UsersService(transport).unlock('../x')).toEqual({
      kind: 'failed',
    });
    expect(transport).not.toHaveBeenCalled();
  });

  it('posts a disable and an enable to the account and reads the state it answers (TC-LGN01-004-J24)', async () => {
    const transport = answer(200, { status: 'disabled' });
    expect(await new UsersService(transport).change(ID, 'disable')).toEqual({
      kind: 'changed',
      status: 'disabled',
    });
    expect(transport).toHaveBeenCalledWith(`/admin/v1/users/${ID}/disable`, {
      method: 'POST',
    });
    const again = answer(200, { status: 'active' });
    expect(await new UsersService(again).change(ID, 'enable')).toEqual({
      kind: 'changed',
      status: 'active',
    });
    expect(again).toHaveBeenCalledWith(`/admin/v1/users/${ID}/enable`, {
      method: 'POST',
    });
  });

  it.each([
    [401, 'session_ended'],
    [403, 'forbidden'],
    [404, 'not_found'],
    [500, 'failed'],
    [0, 'failed'],
  ])('maps change status %i to %s (TC-LGN01-004-E23)', async (status, kind) => {
    expect(await new UsersService(answer(status)).change(ID, 'disable')).toEqual({ kind });
  });

  it('an answer without a state is a failure and an id that is not an identifier is never sent (TC-LGN01-004-S20)', async () => {
    expect(await new UsersService(answer(200, {})).change(ID, 'enable')).toEqual({ kind: 'failed' });
    const transport = answer(200, { status: 'active' });
    expect(await new UsersService(transport).change('../x', 'disable')).toEqual({ kind: 'failed' });
    expect(transport).not.toHaveBeenCalled();
  });

  it('posts an invite with the address and role as the body and reads the new person (TC-TEN09-002-J20)', async () => {
    const transport = answer(201, {
      id: ID,
      username: 'n@a.example',
      role: 'tenant_viewer',
      status: 'invited',
    });
    const r = await new UsersService(transport).invite('n@a.example', 'tenant_viewer');
    expect(r).toEqual({
      kind: 'invited',
      person: {
        id: ID,
        username: 'n@a.example',
        role: 'tenant_viewer',
        status: 'invited',
        locked: false,
      },
    });
    expect(transport).toHaveBeenCalledWith('/admin/v1/users', {
      method: 'POST',
      body: { username: 'n@a.example', role: 'tenant_viewer' },
    });
  });

  it.each([
    [400, 'invalid'],
    [422, 'invalid'],
    [401, 'session_ended'],
    [403, 'forbidden'],
    [409, 'conflict'],
    [503, 'mail_failed'],
    [500, 'failed'],
    [0, 'failed'],
  ])('maps invite status %i to %s (TC-TEN09-002-E20)', async (status, kind) => {
    expect(await new UsersService(answer(status)).invite('n@a.example', 'tenant_viewer')).toEqual({ kind });
  });

  it('an invite answer that is not a person is a failure (TC-TEN09-002-E21)', async () => {
    expect(await new UsersService(answer(201, { id: 'x' })).invite('n@a.example', 'tenant_viewer')).toEqual({ kind: 'failed' });
  });

  it('posts a role change and reads the role it answers; a bad id is never sent (TC-TEN09-002-J21)', async () => {
    const transport = answer(200, { role: 'tenant_admin' });
    expect(await new UsersService(transport).setRole(ID, 'tenant_admin')).toEqual({ kind: 'changed', role: 'tenant_admin' });
    expect(transport).toHaveBeenCalledWith(`/admin/v1/users/${ID}/role`, {
      method: 'POST',
      body: { role: 'tenant_admin' },
    });
    const never = answer(200, { role: 'x' });
    expect(await new UsersService(never).setRole('../x', 'tenant_admin')).toEqual({ kind: 'failed' });
    expect(never).not.toHaveBeenCalled();
  });

  it.each([
    [401, 'session_ended'],
    [403, 'forbidden'],
    [404, 'not_found'],
    [500, 'failed'],
    [0, 'failed'],
  ])('maps role status %i to %s (TC-TEN09-002-E22)', async (status, kind) => {
    expect(await new UsersService(answer(status)).setRole(ID, 'tenant_admin')).toEqual({ kind });
  });

  it('posts send-again and cancel to the invitation of the account (TC-TEN09-003-J20)', async () => {
    const a = answer(200, { sent: true });
    expect(await new UsersService(a).invitation(ID, 'resend')).toEqual({
      kind: 'done',
    });
    expect(a).toHaveBeenCalledWith(`/admin/v1/users/${ID}/invitation/resend`, {
      method: 'POST',
    });
    const b = answer(200, { cancelled: true });
    expect(await new UsersService(b).invitation(ID, 'cancel')).toEqual({
      kind: 'done',
    });
    expect(b).toHaveBeenCalledWith(`/admin/v1/users/${ID}/invitation/cancel`, {
      method: 'POST',
    });
  });

  it.each([
    [401, 'session_ended'],
    [403, 'forbidden'],
    [404, 'not_found'],
    [409, 'conflict'],
    [503, 'mail_failed'],
    [500, 'failed'],
    [0, 'failed'],
  ])('maps invitation status %i to %s (TC-TEN09-003-E20)', async (status, kind) => {
    expect(await new UsersService(answer(status)).invitation(ID, 'resend')).toEqual({ kind });
  });

  it('never sends an invitation call for an id that is not an identifier (TC-TEN09-003-S20)', async () => {
    const t = answer(200, {});
    expect(await new UsersService(t).invitation('../x', 'cancel')).toEqual({
      kind: 'failed',
    });
    expect(t).not.toHaveBeenCalled();
  });
});

describe('UsersService remove and resetFactor', () => {
  it('lists with the read-only mark (TC-PLT04-014-J21)', async () => {
    const out = await new UsersService(answer(200, { items: [ROW], read_only: true })).list();
    expect(out).toEqual({ kind: 'ok', items: [ROW], readOnly: true });
  });

  it('removes with DELETE and maps each status (TC-PLT04-013-J20)', async () => {
    const transport = answer(204);
    expect(await new UsersService(transport).remove(ID)).toEqual({ kind: 'removed' });
    expect(transport).toHaveBeenCalledWith('/admin/v1/users/' + ID, { method: 'DELETE' });
    for (const [status, kind] of [[401, 'session_ended'], [403, 'forbidden'], [404, 'not_found'], [409, 'last_super_admin'], [500, 'failed']] as const) {
      expect(await new UsersService(answer(status)).remove(ID)).toEqual({ kind });
    }
  });

  it('tells the last Administrator of a tenant from the last Super Administrator on a 409 (TC-PLT04-017-F10)', async () => {
    expect(await new UsersService(answer(409, { error: { code: 'LAST_TENANT_ADMIN' } })).remove(ID)).toEqual({ kind: 'last_tenant_admin' });
    expect(await new UsersService(answer(409, { error: { code: 'LAST_SUPER_ADMIN' } })).remove(ID)).toEqual({ kind: 'last_super_admin' });
  });

  it('resets the second factor with POST and maps each status (TC-TEN09-013-J20)', async () => {
    const transport = answer(200, { sent: true });
    expect(await new UsersService(transport).resetFactor(ID)).toEqual({ kind: 'sent' });
    expect(transport).toHaveBeenCalledWith('/admin/v1/users/' + ID + '/reset-mfa', { method: 'POST' });
    for (const [status, kind] of [[401, 'session_ended'], [403, 'forbidden'], [404, 'not_found'], [409, 'conflict'], [503, 'mail_failed'], [500, 'failed']] as const) {
      expect(await new UsersService(answer(status)).resetFactor(ID)).toEqual({ kind });
    }
  });

  it('never sends an id that is not an identifier (TC-PLT04-013-S20)', async () => {
    const transport = answer(204);
    const service = new UsersService(transport);
    expect(await service.remove('../x')).toEqual({ kind: 'failed' });
    expect(await service.resetFactor('../x')).toEqual({ kind: 'failed' });
    expect(transport).not.toHaveBeenCalled();
  });
});
