/**
 * @file     src/features/api-keys/hooks/useKeys.test.tsx
 * @module   ApiKeys
 * @description
 *   Tests of useKeys.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-05
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN05-001, US-TEN05-002, US-TEN05-003
 * @subtask  ST-TEN05-001-FE-03
 * @contract C-TEN05-01
 */
import { act, renderHook, waitFor } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

import { useKeys } from './useKeys';

const ID = 'fdk_abcdefgh1234';
const ROW = { key_id: ID, label: 'Gate', scopes: ['enroll'], status: 'active', created_at: '2026-12-08T10:00:00Z', last_used_at: null, revoked_at: null };
const MADE = { key_id: ID, key: `${ID}.secret`, label: 'Gate', scopes: ['enroll'] };
const make = (create: () => Promise<{ kind: string }> = async () => ({ kind: 'created', key: MADE }), revoke: () => Promise<{ kind: string }> = async () => ({ kind: 'revoked' }), list: () => Promise<unknown> = async () => ({ kind: 'ok', items: [ROW] })) => ({ list: vi.fn(list), create: vi.fn(create), revoke: vi.fn(revoke) }) as never;

describe('useKeys', () => {
  it('loads the list (TC-TEN05-001-J22)', async () => {
    const svc = make();
    const { result } = renderHook(() => useKeys(svc));
    expect(result.current.state.kind).toBe('loading');
    await waitFor(() => expect(result.current.state).toEqual({ kind: 'ready', items: [ROW] }));
  });

  it.each([{ kind: 'session_ended' }, { kind: 'forbidden' }, { kind: 'failed' }])('shows %j from the load (TC-TEN05-001-E22)', async (answer) => {
    const svc = make(undefined, undefined, async () => answer);
    const { result } = renderHook(() => useKeys(svc));
    await waitFor(() => expect(result.current.state).toEqual(answer));
  });

  it('a make holds the whole key until it is closed and reloads the list (TC-TEN05-002-J22)', async () => {
    const svc = make();
    const { result } = renderHook(() => useKeys(svc));
    await waitFor(() => expect(result.current.state.kind).toBe('ready'));
    await act(async () => result.current.create('Gate', ['enroll']));
    expect(result.current.created).toEqual(MADE);
    expect(result.current.createOutcome).toEqual({ kind: 'idle' });
    expect((svc as { list: { mock: { calls: unknown[] } } }).list.mock.calls).toHaveLength(2);
    act(() => result.current.closeSecret());
    expect(result.current.created).toBeNull();
  });

  it.each([{ kind: 'invalid' }, { kind: 'forbidden' }, { kind: 'failed' }])('a refused make shows %j and holds no key (TC-TEN05-002-E22)', async (answer) => {
    const svc = make(async () => answer);
    const { result } = renderHook(() => useKeys(svc));
    await waitFor(() => expect(result.current.state.kind).toBe('ready'));
    await act(async () => result.current.create('Gate', ['enroll']));
    expect(result.current.createOutcome).toEqual(answer);
    expect(result.current.created).toBeNull();
  });

  it('a make that ends the session ends the screen and a throw is one failure (TC-TEN05-002-E23)', async () => {
    const svcA = make(async () => ({ kind: 'session_ended' }));
    const svcB = make(async () => {
      throw new Error('x');
    });
    const a = renderHook(() => useKeys(svcA));
    await waitFor(() => expect(a.result.current.state.kind).toBe('ready'));
    await act(async () => a.result.current.create('Gate', ['enroll']));
    expect(a.result.current.state.kind).toBe('session_ended');
    const b = renderHook(() => useKeys(svcB));
    await waitFor(() => expect(b.result.current.state.kind).toBe('ready'));
    await act(async () => b.result.current.create('Gate', ['enroll']));
    expect(b.result.current.createOutcome).toEqual({ kind: 'failed' });
  });

  it('a revoke keeps its outcome and reloads (TC-TEN05-003-J22)', async () => {
    const svc = make();
    const { result } = renderHook(() => useKeys(svc));
    await waitFor(() => expect(result.current.state.kind).toBe('ready'));
    await act(async () => result.current.revoke(ID));
    expect(result.current.revokes[ID]).toEqual({ kind: 'revoked' });
    expect((svc as { list: { mock: { calls: unknown[] } } }).list.mock.calls).toHaveLength(2);
  });

  it('a second click while a revoke runs does nothing; an ended session ends the screen (TC-TEN05-003-E22)', async () => {
    let finish: (v: { kind: string }) => void = () => undefined;
    const svc = make(undefined, () => new Promise((resolve) => { finish = resolve; }));
    const { result } = renderHook(() => useKeys(svc));
    await waitFor(() => expect(result.current.state.kind).toBe('ready'));
    act(() => {
      void result.current.revoke(ID);
      void result.current.revoke(ID);
    });
    expect((svc as { revoke: { mock: { calls: unknown[] } } }).revoke.mock.calls).toHaveLength(1);
    await act(async () => finish({ kind: 'session_ended' }));
    expect(result.current.state.kind).toBe('session_ended');
  });

  it.each([{ kind: 'forbidden' }, { kind: 'conflict' }, { kind: 'failed' }])('a refused revoke shows %j (TC-TEN05-003-E23)', async (answer) => {
    const svc = make(undefined, async () => answer);
    const { result } = renderHook(() => useKeys(svc));
    await waitFor(() => expect(result.current.state.kind).toBe('ready'));
    await act(async () => result.current.revoke(ID));
    expect(result.current.revokes[ID]).toEqual(answer);
  });
});
