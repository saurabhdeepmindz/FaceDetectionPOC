/**
 * @file     src/features/auth/hooks/useCurrentRole.test.ts
 * @module   Session
 * @description
 *   Tests of useCurrentRole.
 *   In plain words: the role is asked only when the screen state is empty; a 401 ends the session; anything odd leaves the page to the server.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-021
 * @subtask  ST-LGN01-021-FE-09
 */
import { renderHook, waitFor } from '@testing-library/react';
import { afterEach, describe, expect, it, vi } from 'vitest';

import { sessionStore } from '../../../store/sessionStore';
import { ME_PATH, readRole, useCurrentRole } from './useCurrentRole';

afterEach(() => sessionStore.clear());

describe('useCurrentRole', () => {
  it('asks nothing when the role is already known', () => {
    sessionStore.set({ role: 'tenant_admin' });
    const request = vi.fn();
    const { result } = renderHook(() => useCurrentRole(request));
    expect(result.current).toBe('known');
    expect(request).not.toHaveBeenCalled();
  });

  it('asks once after a reload and keeps only the role', async () => {
    const request = vi.fn(async () => ({ status: 200, body: { role: 'platform_super_admin', token: 'x', email: 'a@b.c' } }));
    const { result } = renderHook(() => useCurrentRole(request));
    expect(result.current).toBe('checking');
    await waitFor(() => expect(result.current).toBe('known'));
    expect(request).toHaveBeenCalledWith(ME_PATH);
    expect(request).toHaveBeenCalledTimes(1);
    expect(sessionStore.get()).toEqual({ role: 'platform_super_admin' });
  });

  it('says the session ended on a 401 and keeps nothing', async () => {
    const { result } = renderHook(() => useCurrentRole(async () => ({ status: 401, body: undefined })));
    await waitFor(() => expect(result.current).toBe('ended'));
    expect(sessionStore.get()).toBeNull();
  });

  it.each([
    [0, undefined],
    [500, undefined],
    [404, undefined],
    [200, { role: 'root' }],
    [200, { role: 5 }],
    [200, null],
    [200, 'text'],
  ])('leaves the role unknown for status %s and body %j', async (status, body) => {
    const { result } = renderHook(() => useCurrentRole(async () => ({ status, body })));
    await waitFor(() => expect(result.current).toBe('unknown'));
    expect(sessionStore.get()).toBeNull();
  });

  it('does not set the state after it was left', async () => {
    let release: (a: { status: number; body: unknown }) => void = () => undefined;
    const request = () => new Promise<{ status: number; body: unknown }>((resolve) => { release = resolve; });
    const { unmount } = renderHook(() => useCurrentRole(request));
    unmount();
    release({ status: 200, body: { role: 'tenant_viewer' } });
    await Promise.resolve();
    expect(sessionStore.get()).toBeNull();
  });

  it('reads only the four role names', () => {
    expect(readRole({ status: 200, body: { role: 'platform_support' } })).toBe('platform_support');
    expect(readRole({ status: 201, body: { role: 'platform_support' } })).toBeNull();
  });
});
