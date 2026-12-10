/**
 * @file     src/features/parameters/hooks/useParameters.test.tsx
 * @module   Tenant parameters
 * @description
 *   Tests of the Parameters state.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-05
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT05-003, US-PLT05-004, US-PLT05-006, US-PLT05-008
 * @subtask  ST-PLT05-003-FE-07
 * @contract C-PLT05-03, C-PLT05-04, C-PLT05-05, C-PLT05-07
 */
import { act, renderHook, waitFor } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

import { useParameters, valueProblem } from './useParameters';

const REQ = { id: 5, key: 'dashboard_default_days', old_value: 7, new_value: 14, reason: 'Longer view', state: 'waiting', origin: 'tenant', requested_by: 'ab***@x.com', requested_at: '2026-12-08T10:00:00+00:00', decided_by: null, decided_at: null, decision_note: null };
const ITEM = { key: 'dashboard_default_days', name: 'Days shown by the Dashboard at first', unit: 'days', default: 7, min: 1, max: 92, safe: null, value: 7, source: 'default', waiting: null, last_decision: null };
const SAFE = { key: 'export_row_limit', name: 'Rows in one CSV export', unit: 'rows', default: 100000, min: 1000, max: 100000, safe: 'down', value: 100000, source: 'default', waiting: null, last_decision: null };
const STRICT = { key: 'min_face_px', name: 'Smallest face (pixels)', unit: 'pixels', default: 80, min: 40, max: 300, safe: null, value: 80, source: 'default', waiting: null, last_decision: null };

const make = (over: Record<string, unknown> = {}) => ({
  list: vi.fn().mockResolvedValue({ kind: 'ok', data: { items: [ITEM, SAFE], read_only: false, notices: [] } }),
  ask: vi.fn().mockResolvedValue({ kind: 'ok', request: REQ }),
  withdraw: vi.fn().mockResolvedValue({ kind: 'ok' }),
  ...over,
});

const hook = (over: Record<string, unknown> = {}) => {
  const service = make(over);
  return renderHook(() => useParameters(service as never));
};

describe('valueProblem (TC-PLT05-003-H01)', () => {
  it('says not whole, outside, unsafe and same, and nothing for a good value', () => {
    const a = ITEM as never;
    expect(valueProblem(a, 'x')).toBe('notWhole');
    expect(valueProblem(a, '1.5')).toBe('notWhole');
    expect(valueProblem(a, '0')).toBe('outside');
    expect(valueProblem(a, '93')).toBe('outside');
    expect(valueProblem(a, '7')).toBe('same');
    expect(valueProblem(a, '14')).toBeNull();
    expect(valueProblem(SAFE as never, '100000')).toBe('same');
    expect(valueProblem({ ...SAFE, value: 5000 } as never, '100000')).toBeNull();
    expect(valueProblem({ ...SAFE, default: 5000, value: 5000 } as never, '6000')).toBe('unsafe');
    expect(valueProblem({ ...ITEM, safe: 'up', default: 30, value: 30 } as never, '20')).toBe('unsafe');
  });
});

describe('useParameters (TC-PLT05-003-H02)', () => {
  it('reads the parameters', async () => {
    const { result } = hook();
    await waitFor(() => expect(result.current.state.kind).toBe('ready'));
  });
  it('asks, notes it on the key and reads again', async () => {
    const service = make();
    const { result } = renderHook(() => useParameters(service as never));
    await waitFor(() => expect(result.current.state.kind).toBe('ready'));
    let ok = false;
    await act(async () => {
      ok = await result.current.ask('dashboard_default_days', 14, 'Longer view');
    });
    expect(ok).toBe(true);
    expect(service.ask).toHaveBeenCalledWith('dashboard_default_days', 14, 'Longer view');
    expect(result.current.note).toEqual({ kind: 'ok', key: 'dashboard_default_days', what: 'sent' });
    await waitFor(() => expect(service.list).toHaveBeenCalledTimes(2));
  });
  it('withdraws a request and notes it', async () => {
    const service = make();
    const { result } = renderHook(() => useParameters(service as never));
    await waitFor(() => expect(result.current.state.kind).toBe('ready'));
    await act(async () => {
      await result.current.withdraw('dashboard_default_days', 5);
    });
    expect(service.withdraw).toHaveBeenCalledWith(5);
    expect(result.current.note).toEqual({ kind: 'ok', key: 'dashboard_default_days', what: 'withdrawn' });
  });
  it('shows a refusal on the key, a thrown call as failed, and follows an ended session', async () => {
    const a = hook({ ask: vi.fn().mockResolvedValue({ kind: 'conflict' }) });
    await waitFor(() => expect(a.result.current.state.kind).toBe('ready'));
    await act(async () => {
      expect(await a.result.current.ask('export_row_limit', 5000, 'abc')).toBe(false);
    });
    expect(a.result.current.note).toEqual({ kind: 'error', key: 'export_row_limit', error: 'conflict' });
    const b = hook({ ask: vi.fn().mockRejectedValue(new Error('x')) });
    await waitFor(() => expect(b.result.current.state.kind).toBe('ready'));
    await act(async () => {
      await b.result.current.ask('export_row_limit', 5000, 'abc');
    });
    expect(b.result.current.note).toEqual({ kind: 'error', key: 'export_row_limit', error: 'failed' });
    const c = hook({ ask: vi.fn().mockResolvedValue({ kind: 'session_ended' }) });
    await waitFor(() => expect(c.result.current.state.kind).toBe('ready'));
    await act(async () => {
      await c.result.current.ask('export_row_limit', 5000, 'abc');
    });
    expect(c.result.current.state.kind).toBe('session_ended');
  });
  it('follows a read that is forbidden, ended, failed or thrown, and reads again on retry', async () => {
    for (const [kind, want] of [['forbidden', 'forbidden'], ['session_ended', 'session_ended'], ['conflict', 'failed']] as const) {
      const { result } = hook({ list: vi.fn().mockResolvedValue({ kind }) });
      await waitFor(() => expect(result.current.state.kind).toBe(want));
    }
    const thrown = hook({ list: vi.fn().mockRejectedValue(new Error('x')) });
    await waitFor(() => expect(thrown.result.current.state.kind).toBe('failed'));
    const service = make({ list: vi.fn().mockResolvedValueOnce({ kind: 'failed' }).mockResolvedValue({ kind: 'ok', data: { items: [ITEM], read_only: false, notices: [] } }) });
    const { result } = renderHook(() => useParameters(service as never));
    await waitFor(() => expect(result.current.state.kind).toBe('failed'));
    act(() => result.current.retry());
    await waitFor(() => expect(result.current.state.kind).toBe('ready'));
  });
});
