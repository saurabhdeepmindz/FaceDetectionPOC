/**
 * @file     src/features/auth/hooks/useMfaSetup.test.ts
 * @module   Sign-in
 * @description
 *   Tests of useMfaSetup.
 *   In plain words: start once, register once, keep the secret on a refused code.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-019
 * @subtask  ST-LGN01-019-FE-05
 */
import { act, renderHook } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

import { sessionStore } from '../../../store/sessionStore';
import { useMfaSetup } from './useMfaSetup';

const SEED = 'JBSWY3DPEHPK3PXPJBSWY3DPEHPK3PXP';
const URI = `otpauth://totp/FaceDetectAPI:meera?secret=${SEED}&issuer=FaceDetectAPI`;
const READY = { status: 200, body: { secret: SEED, otpauth_uri: URI } };

function make(...answers: { status: number; body?: unknown }[]) {
  const queue = [...answers];
  const transport = vi.fn(async () => {
    const next = queue.shift() ?? { status: 500 };
    return { status: next.status, body: next.body };
  });
  return { transport, ...renderHook(() => useMfaSetup(transport)) };
}

describe('useMfaSetup', () => {
  it('asks for the secret once and holds it in state (TC-LGN01-019-J01)', async () => {
    const h = make(READY);
    await act(async () => {
      await h.result.current.start();
      await h.result.current.start();
    });
    expect(h.transport).toHaveBeenCalledTimes(1);
    expect(h.result.current.state).toEqual({ kind: 'ready', secret: SEED, uri: URI });
  });

  it('refuses an odd secret or address from the server (TC-LGN01-019-J01)', async () => {
    const h = make({ status: 200, body: { secret: 'x', otpauth_uri: 'http://evil.example/' } });
    await act(async () => h.result.current.start());
    expect(h.result.current.state.kind).toBe('unreachable');
  });

  it('a right code gives the role and the page and sets the role store (TC-LGN01-019-J01)', async () => {
    const h = make(READY, { status: 200, body: { role: 'platform_super_admin', redirect_to: '/platform/overview' } });
    await act(async () => h.result.current.start());
    await act(async () => h.result.current.register('123456'));
    expect(h.result.current.state).toEqual({ kind: 'done', role: 'platform_super_admin', redirectTo: '/platform/overview' });
    expect(sessionStore.get()?.role).toBe('platform_super_admin');
    expect(h.transport).toHaveBeenLastCalledWith('/admin/v1/auth/mfa/register', { code: '123456' });
  });

  it('a page outside this site is not followed (TC-LGN01-019-S01)', async () => {
    const h = make(READY, { status: 200, body: { role: 'platform_super_admin', redirect_to: 'https://evil.example/' } });
    await act(async () => h.result.current.start());
    await act(async () => h.result.current.register('123456'));
    expect(h.result.current.state.kind).toBe('unreachable');
  });

  it('a wrong code keeps the secret so the person can try again (TC-LGN01-019-J01)', async () => {
    const h = make(READY, { status: 401, body: { error: { code: 'INVALID_CODE' } } });
    await act(async () => h.result.current.start());
    await act(async () => h.result.current.register('000000'));
    expect(h.result.current.state).toEqual({ kind: 'code_refused', secret: SEED, uri: URI });
  });

  it('odd digits are refused here without a call (TC-LGN01-019-J01)', async () => {
    const h = make(READY);
    await act(async () => h.result.current.start());
    await act(async () => h.result.current.register('12ab'));
    expect(h.result.current.state.kind).toBe('invalid');
    expect(h.transport).toHaveBeenCalledTimes(1);
  });

  it.each([
    [410, 'link_invalid'],
    [429, 'throttled'],
    [503, 'unreachable'],
  ])('status %i gives %s (TC-LGN01-019-J01)', async (status, kind) => {
    const h = make(READY, { status });
    await act(async () => h.result.current.start());
    await act(async () => h.result.current.register('123456'));
    expect(h.result.current.state.kind).toBe(kind);
  });

  it('a start that the step refuses shows the invalid link (TC-LGN01-019-J01)', async () => {
    const h = make({ status: 410 });
    await act(async () => h.result.current.start());
    expect(h.result.current.state.kind).toBe('link_invalid');
  });
});
