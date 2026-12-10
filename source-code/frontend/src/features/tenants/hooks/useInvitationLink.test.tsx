/**
 * @file     src/features/tenants/hooks/useInvitationLink.test.tsx
 * @module   Tenant administration
 * @description
 *   Tests of useInvitationLink.
 *   In plain words: a link is held in memory, cleared on request; a second click while one runs does nothing; every refusal becomes a small state.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT01-015
 * @subtask  ST-PLT01-015-FE-01
 */
import { act, renderHook } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

import { useInvitationLink } from './useInvitationLink';

const ID = 'a1b2c3d4-0000-4000-8000-000000000001';

describe('useInvitationLink (TC-PLT01-015-H30)', () => {
  it('holds a made link and clears it', async () => {
    const service = { newInvitationLink: vi.fn(async () => ({ kind: 'made' as const, link: 'https://c.example.org/set-password?token=t' })) };
    const { result } = renderHook(() => useInvitationLink(ID, service));
    await act(async () => { await result.current.make(); });
    expect(result.current.state).toEqual({ kind: 'made', link: 'https://c.example.org/set-password?token=t' });
    act(() => result.current.clear());
    expect(result.current.state).toEqual({ kind: 'idle' });
  });

  it('maps already accepted, other answers and a thrown error', async () => {
    for (const [answer, kind] of [[{ kind: 'already_accepted' }, 'already_accepted'], [{ kind: 'forbidden' }, 'failed'], [{ kind: 'session_ended' }, 'failed']] as const) {
      const { result } = renderHook(() => useInvitationLink(ID, { newInvitationLink: vi.fn(async () => answer) }));
      await act(async () => { await result.current.make(); });
      expect(result.current.state.kind).toBe(kind);
    }
    const { result } = renderHook(() => useInvitationLink(ID, { newInvitationLink: vi.fn(async () => { throw new Error('x'); }) }));
    await act(async () => { await result.current.make(); });
    expect(result.current.state.kind).toBe('failed');
  });

  it('ignores a second click while one is running', async () => {
    let release: (v: { kind: 'failed' }) => void = () => undefined;
    const newInvitationLink = vi.fn(() => new Promise<{ kind: 'failed' }>((r) => { release = r; }));
    const { result } = renderHook(() => useInvitationLink(ID, { newInvitationLink }));
    await act(async () => { void result.current.make(); void result.current.make(); });
    expect(newInvitationLink).toHaveBeenCalledTimes(1);
    await act(async () => { release({ kind: 'failed' }); });
  });
});
