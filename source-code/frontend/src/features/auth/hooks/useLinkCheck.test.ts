/**
 * @file     src/features/auth/hooks/useLinkCheck.test.ts
 * @module   Sign-in
 * @description
 *   Tests of useLinkCheck.
 *   In plain words: open, invalid for every refusal, throttled, unreachable, no call for an odd value.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-018
 * @subtask  ST-LGN01-018-FE-06
 */
import { act, renderHook } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

import { LINK_CHECK_PATH, useLinkCheck } from './useLinkCheck';

const TOKEN = 'A'.repeat(43);
const run = async (answer: { status: number; body: unknown }, token = TOKEN) => {
  const transport = vi.fn(async () => answer);
  const { result } = renderHook(() => useLinkCheck(transport));
  await act(async () => { await result.current.check(token); });
  return { state: result.current.state, transport };
};

describe('useLinkCheck', () => {
  it('opens for a good link with the purpose and the next step, posting only the token (TC-LGN01-018-J01)', async () => {
    const { state, transport } = await run({ status: 200, body: { purpose: 'invitation', next_step: 'set_password' } });
    expect(state).toEqual({ kind: 'open', purpose: 'invitation', nextStep: 'set_password' });
    expect(transport).toHaveBeenCalledWith(LINK_CHECK_PATH, { token: TOKEN });
  });

  it('knows a reset and an app reset (TC-LGN01-018-J03)', async () => {
    expect((await run({ status: 200, body: { purpose: 'reset', next_step: 'set_password' } })).state).toEqual({ kind: 'open', purpose: 'reset', nextStep: 'set_password' });
    expect((await run({ status: 200, body: { purpose: 'mfa_reset', next_step: 'set_up_app' } })).state).toEqual({ kind: 'open', purpose: 'mfa_reset', nextStep: 'set_up_app' });
  });

  it.each([
    [410, undefined],
    [400, undefined],
    [200, {}],
    [200, { purpose: 'admin', next_step: 'set_password' }],
    [200, { purpose: 'invitation', next_step: 'anything' }],
    [200, 'text'],
    [404, null],
  ])('reads status %s with body %j as the one invalid link (TC-LGN01-018-J02)', async (status, body) => {
    expect((await run({ status, body })).state).toEqual({ kind: 'invalid' });
  });

  it('sends nothing for a value that is not shaped like a token (TC-LGN01-018-E02)', async () => {
    for (const bad of ['', 'short', 'A'.repeat(42) + '=', 'A/'.repeat(30), 'A'.repeat(201)]) {
      const { state, transport } = await run({ status: 200, body: {} }, bad);
      expect(state).toEqual({ kind: 'invalid' });
      expect(transport).not.toHaveBeenCalled();
    }
  });

  it('says throttled and unreachable apart from invalid', async () => {
    expect((await run({ status: 429, body: undefined })).state).toEqual({ kind: 'throttled' });
    expect((await run({ status: 0, body: undefined })).state).toEqual({ kind: 'unreachable' });
    expect((await run({ status: 503, body: undefined })).state).toEqual({ kind: 'unreachable' });
  });

  it('makes one call when asked twice at the same time (TC-LGN01-018-E02)', async () => {
    let release: (a: { status: number; body: unknown }) => void = () => undefined;
    const transport = vi.fn(() => new Promise<{ status: number; body: unknown }>((resolve) => { release = resolve; }));
    const { result } = renderHook(() => useLinkCheck(transport));
    await act(async () => {
      const first = result.current.check(TOKEN);
      void result.current.check(TOKEN);
      release({ status: 410, body: undefined });
      await first;
    });
    expect(transport).toHaveBeenCalledTimes(1);
  });
});
