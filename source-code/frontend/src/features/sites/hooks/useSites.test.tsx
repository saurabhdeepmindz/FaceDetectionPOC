/**
 * @file     src/features/sites/hooks/useSites.test.tsx
 * @module   Sites
 * @description
 *   Tests of useSites.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-04
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN04-006, US-TEN04-007, US-TEN04-008, US-TEN04-009, US-TEN04-010
 * @subtask  ST-TEN04-006-FE-03
 * @contract C-TEN04-01
 */
import { act, renderHook, waitFor } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

import { useSites } from './useSites';

const ID = 'grp_0123456789abcdef0123';
const ROW = { site_id: ID, name: 'Main gate', state: 'active', employee_count: 0 };
const done = async () => ({ kind: 'done', site: ROW });
const make = (over: Record<string, () => Promise<unknown>> = {}) => {
  const base: Record<string, () => Promise<unknown>> = { list: async () => ({ kind: 'ok', items: [ROW] }), add: done, rename: done, setState: done, ...over };
  return Object.fromEntries(Object.entries(base).map(([k, f]) => [k, vi.fn(f)])) as never;
};
const calls = (svc: unknown, name: string) => (svc as Record<string, { mock: { calls: unknown[] } }>)[name].mock.calls.length;

describe('useSites', () => {
  it('loads the list (TC-TEN04-006-J22)', async () => {
    const svc = make();
    const { result } = renderHook(() => useSites(svc));
    expect(result.current.state.kind).toBe('loading');
    await waitFor(() => expect(result.current.state).toEqual({ kind: 'ready', items: [ROW] }));
  });

  it.each([{ kind: 'session_ended' }, { kind: 'forbidden' }, { kind: 'failed' }])('shows %j from the load (TC-TEN04-006-E22)', async (answer) => {
    const svc = make({ list: async () => answer });
    const { result } = renderHook(() => useSites(svc));
    await waitFor(() => expect(result.current.state).toEqual(answer));
  });

  it('an add reloads the list quietly and says it was added (TC-TEN04-007-J22)', async () => {
    const svc = make();
    const { result } = renderHook(() => useSites(svc));
    await waitFor(() => expect(result.current.state.kind).toBe('ready'));
    await act(async () => result.current.add('Main gate'));
    expect(result.current.addOutcome).toEqual({ kind: 'added' });
    expect(calls(svc, 'list')).toBe(2);
  });

  it.each([{ kind: 'invalid' }, { kind: 'duplicate' }, { kind: 'too_many' }, { kind: 'forbidden' }, { kind: 'failed' }])('a refused add shows %j (TC-TEN04-007-E22)', async (answer) => {
    const svc = make({ add: async () => answer });
    const { result } = renderHook(() => useSites(svc));
    await waitFor(() => expect(result.current.state.kind).toBe('ready'));
    await act(async () => result.current.add('Main gate'));
    expect(result.current.addOutcome).toEqual(answer);
  });

  it('an add that ends the session ends the screen and a throw is one failure (TC-TEN04-007-E23)', async () => {
    const a = make({ add: async () => ({ kind: 'session_ended' }) });
    const b = make({
      add: async () => {
        throw new Error('x');
      },
    });
    const ra = renderHook(() => useSites(a));
    await waitFor(() => expect(ra.result.current.state.kind).toBe('ready'));
    await act(async () => ra.result.current.add('Main gate'));
    expect(ra.result.current.state.kind).toBe('session_ended');
    const rb = renderHook(() => useSites(b));
    await waitFor(() => expect(rb.result.current.state.kind).toBe('ready'));
    await act(async () => rb.result.current.add('Main gate'));
    expect(rb.result.current.addOutcome).toEqual({ kind: 'failed' });
  });

  it('a rename and a state change keep their outcome per row and reload (TC-TEN04-008-J22)', async () => {
    const svc = make();
    const { result } = renderHook(() => useSites(svc));
    await waitFor(() => expect(result.current.state.kind).toBe('ready'));
    await act(async () => result.current.rename(ID, 'North gate'));
    expect(result.current.rows[ID]).toEqual({ kind: 'renamed' });
    await act(async () => result.current.setSiteState(ID, 'deactivated'));
    expect(result.current.rows[ID]).toEqual({ kind: 'deactivated' });
    await act(async () => result.current.setSiteState(ID, 'active'));
    expect(result.current.rows[ID]).toEqual({ kind: 'activated' });
    expect(calls(svc, 'list')).toBe(4);
  });

  it('a second click while a call runs does nothing; an ended session ends the screen (TC-TEN04-008-E22)', async () => {
    let finish: (v: { kind: string }) => void = () => undefined;
    const svc = make({ rename: () => new Promise((resolve) => (finish = resolve as never)) });
    const { result } = renderHook(() => useSites(svc));
    await waitFor(() => expect(result.current.state.kind).toBe('ready'));
    act(() => {
      void result.current.rename(ID, 'North gate');
      void result.current.rename(ID, 'North gate');
    });
    expect(calls(svc, 'rename')).toBe(1);
    await act(async () => finish({ kind: 'session_ended' }));
    expect(result.current.state.kind).toBe('session_ended');
  });

  it.each([{ kind: 'invalid' }, { kind: 'duplicate' }, { kind: 'invalid_transition' }, { kind: 'forbidden' }, { kind: 'failed' }])('a refused change shows %j on its row (TC-TEN04-008-E23)', async (answer) => {
    const svc = make({ rename: async () => answer, setState: async () => answer });
    const { result } = renderHook(() => useSites(svc));
    await waitFor(() => expect(result.current.state.kind).toBe('ready'));
    await act(async () => result.current.rename(ID, 'North gate'));
    expect(result.current.rows[ID]).toEqual(answer);
    await act(async () => result.current.setSiteState(ID, 'deactivated'));
    expect(result.current.rows[ID]).toEqual(answer);
  });
});
