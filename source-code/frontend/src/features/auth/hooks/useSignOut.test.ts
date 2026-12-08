/**
 * @file     src/features/auth/hooks/useSignOut.test.ts
 * @module   Session
 * @description
 *   Tests of useSignOut.
 *   In plain words: the server first, the screen state always, then the sign-in page.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-021
 * @subtask  ST-LGN01-021-FE-05
 */
import { act, renderHook } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

import { sessionStore } from '../../../store/sessionStore';
import { useSignOut } from './useSignOut';

describe('useSignOut', () => {
  it('ends the session on the server, clears the screen state and opens the sign-in page (TC-LGN01-021-J01)', async () => {
    sessionStore.set({ role: 'tenant_admin' });
    const order: string[] = [];
    const signOut = vi.fn(async () => { order.push('server'); sessionStore.clear(); });
    const navigate = vi.fn(() => { order.push('page'); });
    const { result } = renderHook(() => useSignOut({ signOut, navigate }));
    await act(async () => { await result.current.signOut(); });
    expect(order).toEqual(['server', 'page']);
    expect(navigate).toHaveBeenCalledWith('/login');
    expect(sessionStore.get()).toBeNull();
  });

  it('still leaves the console when the call to the server fails (TC-LGN01-021-E06)', async () => {
    sessionStore.set({ role: 'tenant_admin' });
    const signOut = vi.fn(async () => { throw new Error('offline'); });
    const navigate = vi.fn();
    const { result } = renderHook(() => useSignOut({ signOut, navigate }));
    await act(async () => { await result.current.signOut(); });
    expect(sessionStore.get()).toBeNull();
    expect(navigate).toHaveBeenCalledWith('/login');
  });
});
