/**
 * @file     src/features/auth/hooks/useCodeSignIn.test.ts
 * @module   Sign-in
 * @description
 *   Tests of useCodeSignIn.
 *   In plain words: step 2 call, answers, safe redirect.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-016
 * @subtask  ST-LGN01-016-FE-04
 */
import { act, renderHook } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

import { sessionStore } from '../../../store/sessionStore';
import { type AuthTransport, type TransportAnswer } from './useSignIn';
import { CODE_PATH, useCodeSignIn } from './useCodeSignIn';

const reply = (status: number, body: unknown): AuthTransport => vi.fn(async (): Promise<TransportAnswer> => ({ status, body }));

async function run(transport: AuthTransport, code = '123456', returnTo?: string) {
  const hook = renderHook(() => useCodeSignIn(transport, returnTo));
  await act(async () => {
    await hook.result.current.submit(code);
  });
  return hook;
}

describe('useCodeSignIn', () => {
  it('keeps the role, and only the role, in the screen state after a right code (TC-LGN01-016-J01)', async () => {
    sessionStore.clear();
    await run(reply(200, { role: 'platform_support', redirect_to: '/platform/usage', token: 'secret' }));
    expect(sessionStore.get()).toEqual({ role: 'platform_support' });
    sessionStore.clear();
    await run(reply(200, { role: 'root', redirect_to: '/x' }));
    expect(sessionStore.get()).toBeNull();
  });

  it('posts the code and opens the page the server names (TC-LGN01-016-J01)', async () => {
    const transport = reply(200, { role: 'tenant_admin', redirect_to: '/dashboard' });
    const { result } = await run(transport);
    expect(transport).toHaveBeenCalledWith(CODE_PATH, { code: '123456' });
    expect(result.current.state).toEqual({ kind: 'signed_in', role: 'tenant_admin', redirectTo: '/dashboard' });
  });

  it('sends the page to return to when there is one (TC-LGN01-016-J03)', async () => {
    const transport = reply(200, { role: 'platform_support', redirect_to: '/platform/usage' });
    await run(transport, '123456', '/platform/usage');
    expect(transport).toHaveBeenCalledWith(CODE_PATH, { code: '123456', return_to: '/platform/usage' });
  });

  it('does not call the server for a code that is not six digits (TC-LGN01-016-E01)', async () => {
    const transport = reply(200, {});
    const { result } = await run(transport, '12345');
    expect(transport).not.toHaveBeenCalled();
    expect(result.current.state).toEqual({ kind: 'invalid' });
  });

  it('shows the wrong-code answer with the attempts left (TC-LGN01-016-E02)', async () => {
    const { result } = await run(reply(401, { code: 'INVALID_CODE', attempts_left: 2 }));
    expect(result.current.state).toEqual({ kind: 'code_refused', attemptsLeft: 2 });
  });

  it('says the step-1 pass ran out when the server refuses with the sign-in code (TC-LGN01-016-E03)', async () => {
    const { result } = await run(reply(401, { code: 'INVALID_CREDENTIALS' }));
    expect(result.current.state).toEqual({ kind: 'step_expired' });
  });

  it('refuses a redirect that leaves the site or a role that is unknown (TC-LGN01-016-S01)', async () => {
    for (const to of ['https://evil.example/x', '//evil.example', '/\\evil', 'dashboard', '', '/a b', 7]) {
      const { result } = await run(reply(200, { role: 'tenant_admin', redirect_to: to }));
      expect(result.current.state).toEqual({ kind: 'unreachable' });
    }
    const odd = await run(reply(200, { role: 'root', redirect_to: '/dashboard' }));
    expect(odd.result.current.state).toEqual({ kind: 'unreachable' });
  });

  it('says throttled for 429 and unreachable for a network failure (TC-LGN01-016-E03)', async () => {
    expect((await run(reply(429, {}))).result.current.state).toEqual({ kind: 'throttled' });
    expect((await run(reply(0, undefined))).result.current.state).toEqual({ kind: 'unreachable' });
  });

  it('ignores a second click while the call runs and keeps no code in its state (TC-LGN01-016-S01)', async () => {
    let release: (v: TransportAnswer) => void = () => undefined;
    const transport: AuthTransport = vi.fn(() => new Promise<TransportAnswer>((resolve) => { release = resolve; }));
    const hook = renderHook(() => useCodeSignIn(transport));
    let first: Promise<void> = Promise.resolve();
    act(() => { first = hook.result.current.submit('123456'); });
    await act(async () => { await hook.result.current.submit('123456'); });
    expect(transport).toHaveBeenCalledTimes(1);
    await act(async () => { release({ status: 401, body: { code: 'INVALID_CODE', attempts_left: 1 } }); await first; });
    expect(JSON.stringify(hook.result.current.state)).not.toContain('123456');
  });
});
