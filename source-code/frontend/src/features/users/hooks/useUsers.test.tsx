/**
 * @file     src/features/users/hooks/useUsers.test.tsx
 * @module   Users
 * @description
 *   Tests of useUsers.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-003
 * @subtask  ST-LGN01-003-FE-03
 * @contract C-LGN01-03
 */
import { act, renderHook, waitFor } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

import { useUsers } from './useUsers';

const ID = '11111111-1111-4111-8111-111111111111';
const ROW = {
  id: ID,
  username: 'v@a.example',
  role: 'tenant_viewer',
  status: 'active',
  locked: true,
};
const make = (
  unlock: () => Promise<{ kind: string }> = async () => ({ kind: 'unlocked' }),
  list: () => Promise<unknown> = async () => ({ kind: 'ok', items: [ROW] }),
  change: () => Promise<{ kind: string; status?: string }> = async () => ({
    kind: 'changed',
    status: 'disabled',
  }),
  invite: (...a: unknown[]) => Promise<{ kind: string; person?: unknown }> = async () => ({
    kind: 'invited',
    person: {
      ...ROW,
      id: '22222222-2222-4222-8222-222222222222',
      username: 'n@a.example',
      status: 'invited',
      locked: false,
    },
  }),
  setRole: (...a: unknown[]) => Promise<{ kind: string; role?: string }> = async () => ({
    kind: 'changed',
    role: 'tenant_admin',
  }),
  invitation: (...a: unknown[]) => Promise<{ kind: string }> = async () => ({
    kind: 'done',
  }),
) =>
  ({
    list: vi.fn(list),
    unlock: vi.fn(unlock),
    change: vi.fn(change),
    invite: vi.fn(invite),
    setRole: vi.fn(setRole),
    invitation: vi.fn(invitation),
  }) as never;

describe('useUsers', () => {
  it('loads the list (TC-LGN01-003-J23)', async () => {
    const svc = make();
    const { result } = renderHook(() => useUsers(svc));
    expect(result.current.state.kind).toBe('loading');
    await waitFor(() => expect(result.current.state).toEqual({ kind: 'ready', items: [ROW] }));
  });

  it.each([{ kind: 'session_ended' }, { kind: 'failed' }])('shows %j from the load (TC-LGN01-003-E23)', async (answer) => {
    const svc = make(undefined, async () => answer);
    const { result } = renderHook(() => useUsers(svc));
    await waitFor(() => expect(result.current.state).toEqual(answer));
  });

  it('unlocks one row, keeps the outcome until a reload (TC-LGN01-003-J24)', async () => {
    const svc = make();
    const { result } = renderHook(() => useUsers(svc));
    await waitFor(() => expect(result.current.state.kind).toBe('ready'));
    await act(async () => result.current.unlock(ID));
    expect(result.current.unlocks[ID]).toEqual({ kind: 'unlocked' });
    await act(async () => result.current.reload());
    expect(result.current.unlocks).toEqual({});
  });

  it('a second click while it runs does nothing and an ended session ends the screen (TC-LGN01-003-E24)', async () => {
    let finish: (v: { kind: string }) => void = () => undefined;
    const svc = make(() => new Promise((r) => (finish = r)));
    const { result } = renderHook(() => useUsers(svc));
    await waitFor(() => expect(result.current.state.kind).toBe('ready'));
    act(() => {
      void result.current.unlock(ID);
      void result.current.unlock(ID);
    });
    expect((svc as unknown as { unlock: ReturnType<typeof vi.fn> }).unlock).toHaveBeenCalledTimes(1);
    await act(async () => finish({ kind: 'session_ended' }));
    expect(result.current.state.kind).toBe('session_ended');
  });

  it('a call that throws is one failed note (TC-LGN01-003-E25)', async () => {
    const svc = make(async () => {
      throw new Error('x');
    });
    const { result } = renderHook(() => useUsers(svc));
    await waitFor(() => expect(result.current.state.kind).toBe('ready'));
    await act(async () => result.current.unlock(ID));
    expect(result.current.unlocks[ID]).toEqual({ kind: 'failed' });
  });

  it('disables a row: the outcome is kept and the row takes the new state, then enable turns it back (TC-LGN01-004-J23)', async () => {
    const svc = make(undefined, undefined, async () => ({
      kind: 'changed',
      status: 'disabled',
    }));
    const { result } = renderHook(() => useUsers(svc));
    await waitFor(() => expect(result.current.state.kind).toBe('ready'));
    await act(async () => result.current.disable(ID));
    expect(result.current.changes[ID]).toEqual({ kind: 'disabled' });
    expect(result.current.state).toEqual({
      kind: 'ready',
      items: [{ ...ROW, status: 'disabled' }],
    });
    expect((svc as unknown as { change: ReturnType<typeof vi.fn> }).change).toHaveBeenCalledWith(ID, 'disable');
    await act(async () => result.current.enable(ID));
    expect((svc as unknown as { change: ReturnType<typeof vi.fn> }).change).toHaveBeenLastCalledWith(ID, 'enable');
  });

  it.each([{ kind: 'forbidden' }, { kind: 'not_found' }, { kind: 'failed' }])('keeps the row and notes %j (TC-LGN01-004-E21)', async (answer) => {
    const svc = make(undefined, undefined, async () => answer);
    const { result } = renderHook(() => useUsers(svc));
    await waitFor(() => expect(result.current.state.kind).toBe('ready'));
    await act(async () => result.current.disable(ID));
    expect(result.current.changes[ID]).toEqual(answer);
    expect(result.current.state).toEqual({ kind: 'ready', items: [ROW] });
  });

  it('an ended session ends the screen and a throw is one failed note (TC-LGN01-004-E22)', async () => {
    const ended = make(undefined, undefined, async () => ({
      kind: 'session_ended',
    }));
    const a = renderHook(() => useUsers(ended));
    await waitFor(() => expect(a.result.current.state.kind).toBe('ready'));
    await act(async () => a.result.current.disable(ID));
    expect(a.result.current.state.kind).toBe('session_ended');
    const thrower = make(undefined, undefined, async () => {
      throw new Error('x');
    });
    const b = renderHook(() => useUsers(thrower));
    await waitFor(() => expect(b.result.current.state.kind).toBe('ready'));
    await act(async () => b.result.current.enable(ID));
    expect(b.result.current.changes[ID]).toEqual({ kind: 'failed' });
  });

  it('an invite adds the new person to the list and keeps the outcome; a refusal adds nothing (TC-TEN09-002-J22)', async () => {
    const svc = make();
    const { result } = renderHook(() => useUsers(svc));
    await waitFor(() => expect(result.current.state.kind).toBe('ready'));
    await act(async () => result.current.invite('n@a.example', 'tenant_viewer'));
    expect(result.current.inviteOutcome).toEqual({
      kind: 'invited',
      username: 'n@a.example',
    });
    expect(result.current.state.kind === 'ready' && result.current.state.items.map((p) => p.username)).toEqual(['v@a.example', 'n@a.example']);
    const no = make(undefined, undefined, undefined, async () => ({
      kind: 'conflict',
    }));
    const b = renderHook(() => useUsers(no));
    await waitFor(() => expect(b.result.current.state.kind).toBe('ready'));
    await act(async () => b.result.current.invite('v@a.example', 'tenant_viewer'));
    expect(b.result.current.inviteOutcome).toEqual({ kind: 'conflict' });
    expect(b.result.current.state.kind === 'ready' && b.result.current.state.items).toHaveLength(1);
  });

  it('a second invite while one runs does nothing; an ended session ends the screen; a throw is one failed note (TC-TEN09-002-E23)', async () => {
    let finish: (v: { kind: string }) => void = () => undefined;
    const svc = make(undefined, undefined, undefined, () => new Promise((r) => (finish = r)));
    const { result } = renderHook(() => useUsers(svc));
    await waitFor(() => expect(result.current.state.kind).toBe('ready'));
    act(() => {
      void result.current.invite('n@a.example', 'tenant_viewer');
      void result.current.invite('n@a.example', 'tenant_viewer');
    });
    expect((svc as unknown as { invite: ReturnType<typeof vi.fn> }).invite).toHaveBeenCalledTimes(1);
    await act(async () => finish({ kind: 'session_ended' }));
    expect(result.current.state.kind).toBe('session_ended');
    const thrower = make(undefined, undefined, undefined, async () => {
      throw new Error('x');
    });
    const b = renderHook(() => useUsers(thrower));
    await waitFor(() => expect(b.result.current.state.kind).toBe('ready'));
    await act(async () => b.result.current.invite('n@a.example', 'tenant_viewer'));
    expect(b.result.current.inviteOutcome).toEqual({ kind: 'failed' });
  });

  it('a role change updates the row and notes it; a refusal keeps the row (TC-TEN09-002-J23)', async () => {
    const svc = make();
    const { result } = renderHook(() => useUsers(svc));
    await waitFor(() => expect(result.current.state.kind).toBe('ready'));
    await act(async () => result.current.setRole(ID, 'tenant_admin'));
    expect(result.current.changes[ID]).toEqual({ kind: 'role_changed' });
    expect(result.current.state).toEqual({
      kind: 'ready',
      items: [{ ...ROW, role: 'tenant_admin' }],
    });
    const no = make(undefined, undefined, undefined, undefined, async () => ({
      kind: 'forbidden',
    }));
    const b = renderHook(() => useUsers(no));
    await waitFor(() => expect(b.result.current.state.kind).toBe('ready'));
    await act(async () => b.result.current.setRole(ID, 'tenant_admin'));
    expect(b.result.current.changes[ID]).toEqual({ kind: 'forbidden' });
    expect(b.result.current.state).toEqual({ kind: 'ready', items: [ROW] });
  });

  it('send again and cancel keep one outcome per row; a refusal and a throw are notes; an ended session ends the screen (TC-TEN09-003-J21)', async () => {
    const svc = make();
    const { result } = renderHook(() => useUsers(svc));
    await waitFor(() => expect(result.current.state.kind).toBe('ready'));
    await act(async () => result.current.resend(ID));
    expect(result.current.changes[ID]).toEqual({ kind: 'sent' });
    await act(async () => result.current.cancel(ID));
    expect(result.current.changes[ID]).toEqual({ kind: 'cancelled' });
    expect((svc as unknown as { invitation: ReturnType<typeof vi.fn> }).invitation).toHaveBeenLastCalledWith(ID, 'cancel');
    const no = make(undefined, undefined, undefined, undefined, undefined, async () => ({ kind: 'mail_failed' }));
    const b = renderHook(() => useUsers(no));
    await waitFor(() => expect(b.result.current.state.kind).toBe('ready'));
    await act(async () => b.result.current.resend(ID));
    expect(b.result.current.changes[ID]).toEqual({ kind: 'mail_failed' });
    const ended = make(undefined, undefined, undefined, undefined, undefined, async () => ({ kind: 'session_ended' }));
    const c = renderHook(() => useUsers(ended));
    await waitFor(() => expect(c.result.current.state.kind).toBe('ready'));
    await act(async () => c.result.current.resend(ID));
    expect(c.result.current.state.kind).toBe('session_ended');
    const thrower = make(undefined, undefined, undefined, undefined, undefined, async () => {
      throw new Error('x');
    });
    const d = renderHook(() => useUsers(thrower));
    await waitFor(() => expect(d.result.current.state.kind).toBe('ready'));
    await act(async () => d.result.current.cancel(ID));
    expect(d.result.current.changes[ID]).toEqual({ kind: 'failed' });
  });
});

describe('useUsers remove and reset (TC-PLT04-013-J21)', () => {
  const OTHER = { ...ROW, id: '33333333-3333-4333-8333-333333333333', username: 'o@a.example' };
  const build = (remove: unknown, resetFactor: unknown = vi.fn()) =>
    ({
      list: vi.fn(async () => ({ kind: 'ok', items: [ROW, OTHER], readOnly: false })),
      remove,
      resetFactor,
    }) as never;

  it('a removal drops the row and says who was removed', async () => {
    const remove = vi.fn(async () => ({ kind: 'removed' }));
    const { result } = (() => {
      const svc = build(remove);
      return renderHook(() => useUsers(svc));
    })();
    await waitFor(() => expect(result.current.state.kind).toBe('ready'));
    await act(async () => result.current.remove(ROW.id, ROW.username));
    expect(remove).toHaveBeenCalledWith(ROW.id);
    expect(result.current.state).toMatchObject({ kind: 'ready', items: [OTHER] });
    expect(result.current.removed).toBe(ROW.username);
  });

  it('the last Super Administrator is said in words and the row stays', async () => {
    const svc = build(vi.fn(async () => ({ kind: 'last_super_admin' })));
    const { result } = renderHook(() => useUsers(svc));
    await waitFor(() => expect(result.current.state.kind).toBe('ready'));
    await act(async () => result.current.remove(ROW.id, ROW.username));
    expect(result.current.changes[ROW.id]).toEqual({ kind: 'last_super_admin' });
    expect(result.current.state).toMatchObject({ items: [ROW, OTHER] });
    expect(result.current.removed).toBeNull();
  });

  it('an ended session on a removal ends the page', async () => {
    const svc = build(vi.fn(async () => ({ kind: 'session_ended' })));
    const { result } = renderHook(() => useUsers(svc));
    await waitFor(() => expect(result.current.state.kind).toBe('ready'));
    await act(async () => result.current.remove(ROW.id, ROW.username));
    expect(result.current.state).toEqual({ kind: 'session_ended' });
  });

  it.each([
    ['sent', 'factor_reset'],
    ['conflict', 'nothing_to_reset'],
    ['mail_failed', 'factor_mail_failed'],
    ['forbidden', 'forbidden'],
  ])('a second-factor reset answering %s shows %s', async (answer, shown) => {
    const svc = build(
      vi.fn(),
      vi.fn(async () => ({ kind: answer })),
    );
    const { result } = renderHook(() => useUsers(svc));
    await waitFor(() => expect(result.current.state.kind).toBe('ready'));
    await act(async () => result.current.resetFactor(ROW.id));
    expect(result.current.changes[ROW.id]).toEqual({ kind: shown });
  });

  it('a call that throws is a failure and a second press while it runs is ignored', async () => {
    const remove = vi.fn(async () => {
      throw new Error('x');
    });
    const { result } = (() => {
      const svc = build(remove);
      return renderHook(() => useUsers(svc));
    })();
    await waitFor(() => expect(result.current.state.kind).toBe('ready'));
    await act(async () => {
      void result.current.remove(ROW.id, ROW.username);
      void result.current.remove(ROW.id, ROW.username);
    });
    expect(remove).toHaveBeenCalledTimes(1);
    expect(result.current.changes[ROW.id]).toEqual({ kind: 'failed' });
  });
});
