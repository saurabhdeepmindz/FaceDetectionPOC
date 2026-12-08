/**
 * @file     src/features/auth/hooks/useSetPassword.test.ts
 * @module   Sign-in
 * @description
 *   Tests of useSetPassword.
 *   In plain words: local rule check without a call, the answers, one call at a time, nothing kept.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-018
 * @subtask  ST-LGN01-018-FE-07
 */
import { act, renderHook } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

import { SET_CREDENTIAL_PATH, useSetPassword } from './useSetPassword';

const GOOD = 'amber-Harbour-92-meadow';
const run = async (answer: { status: number; body: unknown }, a = GOOD, b = GOOD) => {
  const transport = vi.fn(async () => answer);
  const { result } = renderHook(() => useSetPassword(transport));
  await act(async () => { await result.current.submit(a, b); });
  return { state: result.current.state, busy: result.current.busy, transport };
};
const refusal = (rule: string) => ({ status: 422, body: { error: { code: 'PASSWORD_REJECTED', fields: [{ field: 'new_password', rule }] } } });

describe('useSetPassword', () => {
  it('posts both fields and reads the next step (TC-LGN01-018-J01, TC-LGN01-018-J03)', async () => {
    const first = await run({ status: 200, body: { next_step: 'set_up_app' } });
    expect(first.state).toEqual({ kind: 'done', nextStep: 'set_up_app' });
    expect(first.transport).toHaveBeenCalledWith(SET_CREDENTIAL_PATH, { new_password: GOOD, repeat_password: GOOD });
    expect((await run({ status: 200, body: { next_step: 'sign_in' } })).state).toEqual({ kind: 'done', nextStep: 'sign_in' });
  });

  it('names the broken rule here and sends nothing (TC-LGN01-018-E01)', async () => {
    const { state, transport } = await run({ status: 200, body: {} }, 'short1', 'short1');
    expect(state).toEqual({ kind: 'broken', rule: 'min_length_12' });
    expect((await run({ status: 200, body: {} }, GOOD, GOOD + 'x')).state).toEqual({ kind: 'broken', rule: 'repeat_matches' });
    expect(transport).not.toHaveBeenCalled();
  });

  it.each(['not_the_user_name', 'common_password', 'not_one_of_last_5', 'needs_letter_and_digit'])('shows the rule the server names: %s (TC-LGN01-018-S01)', async (rule) => {
    expect((await run(refusal(rule))).state).toEqual({ kind: 'refused', rule });
  });

  it('reads a refusal with no known rule as a plain refusal (TC-LGN01-018-S01)', async () => {
    for (const body of [undefined, {}, { error: {} }, { error: { fields: [] } }, { error: { fields: [{ rule: 'hunter2' }] } }]) {
      expect((await run({ status: 422, body })).state).toEqual({ kind: 'refused', rule: null });
    }
    expect((await run({ status: 400, body: undefined })).state).toEqual({ kind: 'refused', rule: null });
    expect((await run({ status: 200, body: { next_step: 'elsewhere' } })).state).toEqual({ kind: 'refused', rule: null });
  });

  it('says the link ran out on a 410 (TC-LGN01-018-E02)', async () => {
    expect((await run({ status: 410, body: undefined })).state).toEqual({ kind: 'link_invalid' });
  });

  it('says throttled and unreachable', async () => {
    expect((await run({ status: 429, body: undefined })).state).toEqual({ kind: 'throttled' });
    expect((await run({ status: 0, body: undefined })).state).toEqual({ kind: 'unreachable' });
    expect((await run({ status: 502, body: undefined })).state).toEqual({ kind: 'unreachable' });
  });

  it('makes one call when asked twice at the same time and holds no password in its state (TC-LGN01-018-E03)', async () => {
    let release: (a: { status: number; body: unknown }) => void = () => undefined;
    const transport = vi.fn(() => new Promise<{ status: number; body: unknown }>((resolve) => { release = resolve; }));
    const { result } = renderHook(() => useSetPassword(transport));
    await act(async () => {
      const first = result.current.submit(GOOD, GOOD);
      void result.current.submit(GOOD, GOOD);
      release({ status: 200, body: { next_step: 'sign_in' } });
      await first;
    });
    expect(transport).toHaveBeenCalledTimes(1);
    expect(JSON.stringify(result.current.state)).not.toContain(GOOD);
    expect(result.current.busy).toBe(false);
  });
});
