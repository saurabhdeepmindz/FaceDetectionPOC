/**
 * @file     src/features/tenants/hooks/useResendInvitation.test.tsx
 * @module   Tenant administration
 * @description
 *   Tests of useResendInvitation.
 *   In plain words: one request at a time, the answer kept, a thrown error is a plain failure.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT01-011
 * @subtask  ST-PLT01-011-FE-02
 */
import { act, renderHook } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

import { useResendInvitation } from './useResendInvitation';

describe('useResendInvitation', () => {
  it('sends only the tenant identifier and keeps the answer (TC-PLT01-011-J02)', async () => {
    const resendInvitation = vi.fn(async (_id: string) => ({ kind: 'sent' as const }));
    const { result } = renderHook(() => useResendInvitation('a1b2c3d4-0000', { resendInvitation }));
    await act(() => result.current.resend());
    expect(resendInvitation).toHaveBeenCalledWith('a1b2c3d4-0000');
    expect(result.current.state).toEqual({ kind: 'sent' });
  });

  it('ignores a click while a request is running (TC-PLT01-011-E02)', async () => {
    let release: (v: { kind: 'not_sent' }) => void = () => {};
    const resendInvitation = vi.fn((_id: string) => new Promise<{ kind: 'not_sent' }>((r) => (release = r)));
    const { result } = renderHook(() => useResendInvitation('a1b2c3d4-0000', { resendInvitation }));
    let first: Promise<void> = Promise.resolve();
    act(() => {
      first = result.current.resend();
    });
    await act(() => result.current.resend());
    expect(resendInvitation).toHaveBeenCalledTimes(1);
    expect(result.current.busy).toBe(true);
    await act(async () => {
      release({ kind: 'not_sent' });
      await first;
    });
    expect(result.current.busy).toBe(false);
    expect(result.current.state).toEqual({ kind: 'not_sent' });
  });

  it('turns a thrown error into a plain failure (TC-PLT01-011-E02)', async () => {
    const resendInvitation = vi.fn(async (_id: string) => {
      throw new Error('boom');
    });
    const { result } = renderHook(() => useResendInvitation('a1b2c3d4-0000', { resendInvitation }));
    await act(() => result.current.resend());
    expect(result.current.state).toEqual({ kind: 'failed' });
  });
});
