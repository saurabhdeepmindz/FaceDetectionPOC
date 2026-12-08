/**
 * @file     src/features/tenants/hooks/useTenantLimits.test.tsx
 * @module   Tenant limits
 * @description
 *   Tests of the limits hook.
 *   In plain words: both parts load together; a failed allowance read keeps the capabilities; a save shows the answer of the server; a second save while one runs does nothing.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-02
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT02-009, US-PLT02-010
 * @subtask  ST-PLT02-009-FE-07
 * @contract C-PLT02-03
 */
import { act, renderHook, waitFor } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

import { useTenantLimits } from './useTenantLimits';

const ID = 'a1b2c3d4-0000-4000-8000-000000000001';
const F = { infrared: false, standalone_liveness: false };
const A = { month: '2026-12-01', monthly_allowance: 1000, used: 800, percent: 80, warned: false };
const build = (over: Record<string, unknown> = {}) => ({
  getFeatures: vi.fn().mockResolvedValue({ kind: 'ok', features: F }),
  getAllowance: vi.fn().mockResolvedValue({ kind: 'ok', allowance: A }),
  setFeatures: vi.fn().mockResolvedValue({ kind: 'ok', features: { ...F, infrared: true } }),
  ...over,
});

function hook(service: unknown) {
  return renderHook(() => useTenantLimits(ID, service as never));
}

describe('useTenantLimits (TC-PLT02-009-J03)', () => {
  it('loads the capabilities and the allowance', async () => {
    const { result } = hook(build());
    expect(result.current.state).toEqual({ kind: 'loading' });
    await waitFor(() => expect(result.current.state).toEqual({ kind: 'ready', features: F, allowance: A }));
  });

  it('keeps the capabilities when the allowance cannot be read', async () => {
    const { result } = hook(build({ getAllowance: vi.fn().mockRejectedValue(new Error('x')) }));
    await waitFor(() => expect(result.current.state).toEqual({ kind: 'ready', features: F, allowance: null }));
  });

  it('says forbidden, session ended and failed, and reads again on retry', async () => {
    for (const kind of ['forbidden', 'session_ended'] as const) {
      const { result } = hook(build({ getFeatures: vi.fn().mockResolvedValue({ kind }) }));
      await waitFor(() => expect(result.current.state).toEqual({ kind }));
    }
    const service = build({ getFeatures: vi.fn().mockResolvedValueOnce({ kind: 'failed' }).mockResolvedValue({ kind: 'ok', features: F }) });
    const { result } = hook(service);
    await waitFor(() => expect(result.current.state).toEqual({ kind: 'failed' }));
    act(() => result.current.retry());
    await waitFor(() => expect(result.current.state.kind).toBe('ready'));
    const boom = hook(build({ getFeatures: vi.fn().mockRejectedValue(new Error('x')) }));
    await waitFor(() => expect(boom.result.current.state).toEqual({ kind: 'failed' }));
  });

  it('saves and shows the switches the server answered', async () => {
    const service = build();
    const { result } = hook(service);
    await waitFor(() => expect(result.current.state.kind).toBe('ready'));
    await act(async () => result.current.save({ ...F, infrared: true }));
    expect(service.setFeatures).toHaveBeenCalledWith(ID, { ...F, infrared: true });
    expect(result.current.note).toEqual({ kind: 'ok' });
    expect(result.current.state).toEqual({ kind: 'ready', features: { ...F, infrared: true }, allowance: A });
  });

  it('shows the reason of a refusal and keeps what was shown', async () => {
    const service = build({ setFeatures: vi.fn().mockResolvedValue({ kind: 'not_allowed' }) });
    const { result } = hook(service);
    await waitFor(() => expect(result.current.state.kind).toBe('ready'));
    await act(async () => result.current.save({ ...F, infrared: true }));
    expect(result.current.note).toEqual({ kind: 'error', error: 'not_allowed' });
    expect(result.current.state).toMatchObject({ features: F });
    const thrown = build({ setFeatures: vi.fn().mockRejectedValue(new Error('x')) });
    const t = hook(thrown);
    await waitFor(() => expect(t.result.current.state.kind).toBe('ready'));
    await act(async () => t.result.current.save(F));
    expect(t.result.current.note).toEqual({ kind: 'error', error: 'failed' });
  });

  it('ends the session when the save says so and ignores a second save while one runs', async () => {
    const ended = build({ setFeatures: vi.fn().mockResolvedValue({ kind: 'session_ended' }) });
    const a = hook(ended);
    await waitFor(() => expect(a.result.current.state.kind).toBe('ready'));
    await act(async () => a.result.current.save(F));
    expect(a.result.current.state).toEqual({ kind: 'session_ended' });
    let release: (v: unknown) => void = () => undefined;
    const slow = build({ setFeatures: vi.fn().mockReturnValue(new Promise((r) => (release = r))) });
    const b = hook(slow);
    await waitFor(() => expect(b.result.current.state.kind).toBe('ready'));
    await act(async () => {
      void b.result.current.save(F);
      void b.result.current.save(F);
    });
    expect(slow.setFeatures).toHaveBeenCalledTimes(1);
    await act(async () => release({ kind: 'ok', features: F }));
  });
});
