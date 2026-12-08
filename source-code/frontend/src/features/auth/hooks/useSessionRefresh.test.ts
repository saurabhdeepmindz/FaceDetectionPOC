/**
 * @file     src/features/auth/hooks/useSessionRefresh.test.ts
 * @module   Session
 * @description
 *   Tests of useSessionRefresh.
 *   In plain words: renews only for an active person, stops, and tells when the server ended the session.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-021
 * @subtask  ST-LGN01-021-FE-04
 */
import { act, renderHook } from '@testing-library/react';
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';

import { useSessionRefresh } from './useSessionRefresh';

const EVERY = 1000;
beforeEach(() => vi.useFakeTimers());
afterEach(() => vi.useRealTimers());

function setup(refresh: () => Promise<boolean>) {
  const onEnded = vi.fn();
  const hook = renderHook(() => useSessionRefresh({ refresh, onEnded, everyMs: EVERY }));
  return { hook, onEnded };
}

describe('useSessionRefresh', () => {
  it('renews after a tick when the person was active (TC-LGN01-021-J01)', async () => {
    const refresh = vi.fn(async () => true);
    const { hook } = setup(refresh);
    act(() => hook.result.current.start());
    act(() => { window.dispatchEvent(new Event('keydown')); });
    await act(async () => { await vi.advanceTimersByTimeAsync(EVERY); });
    expect(refresh).toHaveBeenCalledTimes(1);
  });

  it('does not renew for an idle person, so the idle limit of the server still ends the session (TC-LGN01-021-E01)', async () => {
    const refresh = vi.fn(async () => true);
    const { hook } = setup(refresh);
    act(() => hook.result.current.start());
    await act(async () => { await vi.advanceTimersByTimeAsync(EVERY * 5); });
    expect(refresh).not.toHaveBeenCalled();
  });

  it('needs new activity for each renewal (TC-LGN01-021-E02)', async () => {
    const refresh = vi.fn(async () => true);
    const { hook } = setup(refresh);
    act(() => hook.result.current.start());
    act(() => { window.dispatchEvent(new Event('pointerdown')); });
    await act(async () => { await vi.advanceTimersByTimeAsync(EVERY * 3); });
    expect(refresh).toHaveBeenCalledTimes(1);
  });

  it('tells the caller once and stops when the server refuses the renewal (TC-LGN01-021-E03)', async () => {
    const refresh = vi.fn(async () => false);
    const { hook, onEnded } = setup(refresh);
    act(() => hook.result.current.start());
    act(() => { window.dispatchEvent(new Event('keydown')); });
    await act(async () => { await vi.advanceTimersByTimeAsync(EVERY); });
    act(() => { window.dispatchEvent(new Event('keydown')); });
    await act(async () => { await vi.advanceTimersByTimeAsync(EVERY * 3); });
    expect(onEnded).toHaveBeenCalledTimes(1);
    expect(refresh).toHaveBeenCalledTimes(1);
  });

  it('stops on stop() and on unmount (TC-LGN01-021-E04)', async () => {
    const refresh = vi.fn(async () => true);
    const { hook } = setup(refresh);
    act(() => hook.result.current.start());
    act(() => hook.result.current.stop());
    act(() => { window.dispatchEvent(new Event('keydown')); });
    await act(async () => { await vi.advanceTimersByTimeAsync(EVERY * 2); });
    expect(refresh).not.toHaveBeenCalled();
    act(() => hook.result.current.start());
    hook.unmount();
    act(() => { window.dispatchEvent(new Event('keydown')); });
    await act(async () => { await vi.advanceTimersByTimeAsync(EVERY * 2); });
    expect(refresh).not.toHaveBeenCalled();
  });

  it('keeps one timer when start is called twice (TC-LGN01-021-E05)', async () => {
    const refresh = vi.fn(async () => true);
    const { hook } = setup(refresh);
    act(() => { hook.result.current.start(); hook.result.current.start(); });
    act(() => { window.dispatchEvent(new Event('keydown')); });
    await act(async () => { await vi.advanceTimersByTimeAsync(EVERY); });
    expect(refresh).toHaveBeenCalledTimes(1);
  });
});
