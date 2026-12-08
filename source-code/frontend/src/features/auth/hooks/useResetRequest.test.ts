/**
 * @file     src/features/auth/hooks/useResetRequest.test.ts
 * @module   Sign-in
 * @description
 *   Tests of the reset request hook.
 *   In plain words: no call for a bad form, the same answer for every username, the limit, a lost connection, one call at a time.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-020
 * @subtask  ST-LGN01-020-FE-04
 */
import { act, renderHook } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

import { RESET_REQUEST_PATH, useResetRequest } from './useResetRequest';

const answer = (status: number) => vi.fn(async () => ({ status, body: undefined }));

describe('useResetRequest', () => {
  it('posts the username and the kind and says the approver was asked (TC-LGN01-020-J01)', async () => {
    const transport = answer(202);
    const { result } = renderHook(() => useResetRequest(transport));
    await act(() => result.current.submit('  meera@abc.example ', 'second_factor'));
    expect(transport).toHaveBeenCalledWith(RESET_REQUEST_PATH, { username: 'meera@abc.example', kind: 'second_factor' });
    expect(result.current.state).toEqual({ kind: 'asked' });
  });

  it('makes no call for an empty username (TC-LGN01-020-E01)', async () => {
    const transport = answer(202);
    const { result } = renderHook(() => useResetRequest(transport));
    await act(() => result.current.submit('   ', 'password'));
    expect(transport).not.toHaveBeenCalled();
    expect(result.current.state).toEqual({ kind: 'invalid' });
  });

  it.each([
    [429, 'throttled'],
    [400, 'invalid'],
    [0, 'unreachable'],
    [503, 'unreachable'],
  ])('maps status %i to %s (TC-LGN01-020-S01)', async (status, kind) => {
    const { result } = renderHook(() => useResetRequest(answer(status)));
    await act(() => result.current.submit('a', 'password'));
    expect(result.current.state).toEqual({ kind });
  });

  it('does nothing on a second click while a call runs (TC-LGN01-020-P01)', async () => {
    let release: (v: { status: number; body: unknown }) => void = () => undefined;
    const transport = vi.fn(() => new Promise<{ status: number; body: unknown }>((resolve) => (release = resolve)));
    const { result } = renderHook(() => useResetRequest(transport));
    let first: Promise<void> = Promise.resolve();
    act(() => {
      first = result.current.submit('a', 'password');
      void result.current.submit('a', 'password');
    });
    expect(transport).toHaveBeenCalledTimes(1);
    await act(async () => {
      release({ status: 202, body: undefined });
      await first;
    });
    expect(result.current.busy).toBe(false);
  });
});
