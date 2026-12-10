/**
 * @file     src/features/tenants/hooks/useTenantKeep.test.tsx
 * @module   Tenant administration
 * @description
 *   Tests of the keep-period hook.
 *   In plain words: a save shows busy, then ok and tells the page to reload the tenant; a refusal is a note; a 401 ends the screen; a second save while one runs does nothing.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT01-014
 * @subtask  ST-PLT01-014-FE-02
 * @contract C-PLT01-14
 * @owasp    A01
 */
import { act, renderHook } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

import { useTenantKeep } from './useTenantKeep';

describe('useTenantKeep (TC-PLT01-014-F21)', () => {
  it('saves, says ok and asks the page to reload', async () => {
    const service = { setKeepMonths: vi.fn(async () => ({ kind: 'ok' as const, months: 24 })) };
    const onSaved = vi.fn();
    const { result } = renderHook(() => useTenantKeep('t1', onSaved, vi.fn(), service));
    await act(async () => result.current.save(24));
    expect(service.setKeepMonths).toHaveBeenCalledWith('t1', 24);
    expect(result.current.note).toEqual({ kind: 'ok' });
    expect(onSaved).toHaveBeenCalledOnce();
  });

  it('keeps a refusal as a note and does not reload', async () => {
    const onSaved = vi.fn();
    const { result } = renderHook(() => useTenantKeep('t1', onSaved, vi.fn(), { setKeepMonths: async () => ({ kind: 'forbidden' as const }) }));
    await act(async () => result.current.save(24));
    expect(result.current.note).toEqual({ kind: 'error', error: 'forbidden' });
    expect(onSaved).not.toHaveBeenCalled();
  });

  it('ends the screen on a 401 and turns a thrown error into failed', async () => {
    const ended = vi.fn();
    const a = renderHook(() => useTenantKeep('t1', vi.fn(), ended, { setKeepMonths: async () => ({ kind: 'session_ended' as const }) }));
    await act(async () => a.result.current.save(1));
    expect(ended).toHaveBeenCalledOnce();
    const b = renderHook(() => useTenantKeep('t1', vi.fn(), vi.fn(), { setKeepMonths: async () => { throw new Error('x'); } }));
    await act(async () => b.result.current.save(1));
    expect(b.result.current.note).toEqual({ kind: 'error', error: 'failed' });
  });

  it('does nothing for a second save while one runs', async () => {
    let release: (v: { kind: 'ok'; months: number }) => void = () => undefined;
    const service = { setKeepMonths: vi.fn(() => new Promise<{ kind: 'ok'; months: number }>((r) => { release = r; })) };
    const { result } = renderHook(() => useTenantKeep('t1', vi.fn(), vi.fn(), service));
    let first: Promise<void> = Promise.resolve();
    act(() => { first = result.current.save(5); });
    await act(async () => result.current.save(6));
    expect(service.setKeepMonths).toHaveBeenCalledTimes(1);
    await act(async () => { release({ kind: 'ok', months: 5 }); await first; });
  });
});
