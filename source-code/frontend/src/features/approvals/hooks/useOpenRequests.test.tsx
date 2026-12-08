/**
 * @file     src/features/approvals/hooks/useOpenRequests.test.tsx
 * @module   Approvals
 * @description
 *   Tests of the open requests hook.
 *   In plain words: the load, an approval with its own key, one call at a time, each refusal on its row and a 401.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-011
 * @subtask  ST-LGN01-011-FE-05
 */
import { act, renderHook, waitFor } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

import type { OpenRequest } from '../types/resetRequests.types';
import { useOpenRequests } from './useOpenRequests';

const ID = '11111111-1111-4111-8111-111111111111';
const ITEM: OpenRequest = { id: ID, username: 'v@a.example', role: 'tenant_viewer', kind: 'password', requestedAt: '2026-12-08T09:00:00+00:00', expiresAt: '2026-12-15T09:00:00+00:00', locked: false };
const service = (approve: () => Promise<{ kind: string }> = async () => ({ kind: 'approved' }), list: () => Promise<unknown> = async () => ({ kind: 'ok', items: [ITEM] })) =>
  ({ list: vi.fn(list), approve: vi.fn(approve) }) as never;

describe('useOpenRequests', () => {
  it('loads the list on open (TC-LGN01-011-J02)', async () => {
    const svc = service();
    const { result } = renderHook(() => useOpenRequests(svc));
    expect(result.current.list.kind).toBe('loading');
    await waitFor(() => expect(result.current.list).toEqual({ kind: 'ready', items: [ITEM] }));
  });

  it.each([{ kind: 'session_ended' }, { kind: 'failed' }])('shows %j from the load (TC-LGN01-011-E01)', async (answer) => {
    const svc = service(undefined, async () => answer);
    const { result } = renderHook(() => useOpenRequests(svc));
    await waitFor(() => expect(result.current.list).toEqual(answer));
  });

  it('shows failed when the load throws (TC-LGN01-011-E01)', async () => {
    const svc = service(undefined, async () => { throw new Error('x'); });
    const { result } = renderHook(() => useOpenRequests(svc));
    await waitFor(() => expect(result.current.list).toEqual({ kind: 'failed' }));
  });

  it('approves with a key made for the click and shows it on the row (TC-LGN01-011-J01)', async () => {
    const s = service();
    const { result } = renderHook(() => useOpenRequests(s));
    await waitFor(() => expect(result.current.list.kind).toBe('ready'));
    await act(() => result.current.approve(ID));
    expect(result.current.rows[ID]).toEqual({ kind: 'approved' });
    const [[, first]] = (s as unknown as { approve: { mock: { calls: string[][] } } }).approve.mock.calls;
    expect(first).toMatch(/^approve-/);
  });

  it.each(['forbidden', 'already_decided', 'not_found', 'mail_down', 'failed'])('shows %s on the row (TC-LGN01-011-E02)', async (kind) => {
    const svc = service(async () => ({ kind }));
    const { result } = renderHook(() => useOpenRequests(svc));
    await waitFor(() => expect(result.current.list.kind).toBe('ready'));
    await act(() => result.current.approve(ID));
    expect(result.current.rows[ID]).toEqual({ kind });
  });

  it('shows failed on the row when the call throws and ends the screen on a 401 (TC-LGN01-011-E03)', async () => {
    const thrownSvc = service(async () => { throw new Error('x'); });
    const thrown = renderHook(() => useOpenRequests(thrownSvc));
    await waitFor(() => expect(thrown.result.current.list.kind).toBe('ready'));
    await act(() => thrown.result.current.approve(ID));
    expect(thrown.result.current.rows[ID]).toEqual({ kind: 'failed' });
    const endedSvc = service(async () => ({ kind: 'session_ended' }));
    const ended = renderHook(() => useOpenRequests(endedSvc));
    await waitFor(() => expect(ended.result.current.list.kind).toBe('ready'));
    await act(() => ended.result.current.approve(ID));
    expect(ended.result.current.list).toEqual({ kind: 'session_ended' });
  });

  it('does nothing on a second click while the call runs (TC-LGN01-011-P01)', async () => {
    let release: (v: { kind: string }) => void = () => undefined;
    const s = service(() => new Promise((resolve) => (release = resolve)));
    const { result } = renderHook(() => useOpenRequests(s));
    await waitFor(() => expect(result.current.list.kind).toBe('ready'));
    let first: Promise<void> = Promise.resolve();
    act(() => {
      first = result.current.approve(ID);
      void result.current.approve(ID);
    });
    expect((s as unknown as { approve: { mock: { calls: unknown[] } } }).approve.mock.calls).toHaveLength(1);
    await act(async () => {
      release({ kind: 'approved' });
      await first;
    });
  });

  it('reload loads again and clears the row outcomes (TC-LGN01-011-J03)', async () => {
    const svc = service();
    const { result } = renderHook(() => useOpenRequests(svc));
    await waitFor(() => expect(result.current.list.kind).toBe('ready'));
    await act(() => result.current.approve(ID));
    await act(() => result.current.reload());
    expect(result.current.rows).toEqual({});
  });
});

describe('useOpenRequests unlock', () => {
  const unlockService = (unlock: () => Promise<{ kind: string }>) => ({ list: vi.fn(async () => ({ kind: 'ok', items: [ITEM] })), approve: vi.fn(), unlock: vi.fn(unlock) }) as never;

  it('unlocks one row and keeps the outcome until the list is loaded again (TC-LGN01-003-J05)', async () => {
    const svc = unlockService(async () => ({ kind: 'unlocked' }));
    const { result } = renderHook(() => useOpenRequests(svc));
    await waitFor(() => expect(result.current.list.kind).toBe('ready'));
    await act(async () => {
      await result.current.unlock(ID);
    });
    expect(result.current.unlocks[ID]).toEqual({ kind: 'unlocked' });
    await act(async () => {
      await result.current.reload();
    });
    expect(result.current.unlocks).toEqual({});
  });

  it('a second click while it runs does nothing, and an ended session ends the screen (TC-LGN01-003-E04)', async () => {
    let finish: (v: { kind: string }) => void = () => undefined;
    const svc = unlockService(() => new Promise((r) => (finish = r)));
    const { result } = renderHook(() => useOpenRequests(svc));
    await waitFor(() => expect(result.current.list.kind).toBe('ready'));
    act(() => {
      void result.current.unlock(ID);
      void result.current.unlock(ID);
    });
    expect((svc as unknown as { unlock: ReturnType<typeof vi.fn> }).unlock).toHaveBeenCalledTimes(1);
    await act(async () => finish({ kind: 'session_ended' }));
    expect(result.current.list.kind).toBe('session_ended');
  });

  it('a call that throws is one failed note (TC-LGN01-003-E04)', async () => {
    const svc = unlockService(async () => {
      throw new Error('x');
    });
    const { result } = renderHook(() => useOpenRequests(svc));
    await waitFor(() => expect(result.current.list.kind).toBe('ready'));
    await act(async () => {
      await result.current.unlock(ID);
    });
    expect(result.current.unlocks[ID]).toEqual({ kind: 'failed' });
  });
});
