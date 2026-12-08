/**
 * @file     src/features/auth/hooks/useSignIn.test.ts
 * @module   Sign-in
 * @description
 *   Tests of useSignIn.
 *   In plain words: step 1 call, answers, no secret kept.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-015
 * @subtask  ST-LGN01-015-FE-18
 */
import { act, renderHook } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

import { LOGIN_PATH, type AuthTransport, type TransportAnswer, useSignIn } from './useSignIn';

const GOOD = 'a-long-secret-1';
const reply = (status: number, body: unknown): AuthTransport => vi.fn(async () => ({ status, body }));

async function run(transport: AuthTransport, user = 'meera', pass = GOOD) {
  const hook = renderHook(() => useSignIn(transport));
  await act(async () => {
    await hook.result.current.submit(user, pass);
  });
  return hook;
}

describe('useSignIn', () => {
  it('posts the pair to the login path and moves to the code step (TC-LGN01-015-J01)', async () => {
    const transport = reply(200, { mfa_required: true });
    const { result } = await run(transport, '  meera  ');
    expect(transport).toHaveBeenCalledWith(LOGIN_PATH, { username: 'meera', password: GOOD });
    expect(result.current.state).toEqual({ kind: 'code_needed' });
  });

  it('shows the one refusal with the attempts left (TC-LGN01-015-E01, TC-LGN01-015-J02)', async () => {
    const { result } = await run(reply(401, { code: 'INVALID_CREDENTIALS', attempts_left: 3 }));
    expect(result.current.state).toEqual({ kind: 'refused', attemptsLeft: 3 });
  });

  it('has no number when the server gives none (TC-LGN01-015-E02)', async () => {
    const { result } = await run(reply(401, { code: 'INVALID_CREDENTIALS' }));
    expect(result.current.state).toEqual({ kind: 'refused', attemptsLeft: null });
  });

  it('does not call the server for an empty field (TC-LGN01-015-E01)', async () => {
    const transport = reply(200, { mfa_required: true });
    const { result } = await run(transport, '', GOOD);
    expect(transport).not.toHaveBeenCalled();
    expect(result.current.state).toEqual({ kind: 'invalid' });
    const second = await run(transport, 'meera', '');
    expect(second.result.current.state).toEqual({ kind: 'invalid' });
  });

  it('says throttled for 429 and unreachable for a network failure (TC-LGN01-015-E02)', async () => {
    expect((await run(reply(429, {}))).result.current.state).toEqual({ kind: 'throttled' });
    expect((await run(reply(0, undefined))).result.current.state).toEqual({ kind: 'unreachable' });
    expect((await run(reply(500, {}))).result.current.state).toEqual({ kind: 'unreachable' });
  });

  it('treats a 200 without mfa_required as a refusal, never as signed in (TC-LGN01-015-S02)', async () => {
    const { result } = await run(reply(200, { role: 'tenant_admin' }));
    expect(result.current.state).toEqual({ kind: 'refused', attemptsLeft: null });
  });

  it('keeps the password out of its state (TC-LGN01-015-S02)', async () => {
    const { result } = await run(reply(401, { attempts_left: 2 }));
    expect(JSON.stringify(result.current.state)).not.toContain(GOOD);
  });

  it('is busy only while the call runs and ignores a second click (TC-LGN01-015-J01)', async () => {
    let release: (v: TransportAnswer) => void = () => undefined;
    const transport: AuthTransport = vi.fn(() => new Promise<TransportAnswer>((resolve) => { release = resolve; }));
    const hook = renderHook(() => useSignIn(transport));
    let first: Promise<void> = Promise.resolve();
    act(() => { first = hook.result.current.submit('meera', GOOD); });
    expect(hook.result.current.busy).toBe(true);
    await act(async () => { await hook.result.current.submit('meera', GOOD); });
    expect(transport).toHaveBeenCalledTimes(1);
    await act(async () => { release({ status: 200, body: { mfa_required: true } }); await first; });
    expect(hook.result.current.busy).toBe(false);
  });

  it('goes back to step 1 on restart, with a notice when the pass ran out (TC-LGN01-016-E02)', async () => {
    const hook = await run(reply(200, { mfa_required: true }));
    act(() => hook.result.current.restart());
    expect(hook.result.current.state).toEqual({ kind: 'idle' });
    act(() => hook.result.current.restart(true));
    expect(hook.result.current.state).toEqual({ kind: 'step_expired' });
  });
});
