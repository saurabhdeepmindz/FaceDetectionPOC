/**
 * @file     src/features/parameters/hooks/useParameterHistory.test.tsx
 * @module   Tenant parameters
 * @description
 *   Tests of the Parameter History state.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-05
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT05-008, US-PLT05-009
 * @subtask  ST-PLT05-003-FE-07
 * @contract C-PLT05-03, C-PLT05-04, C-PLT05-05, C-PLT05-07
 */
import { act, renderHook, waitFor } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

import { filterOk, useParameterHistory } from './useParameterHistory';

const REQ = { id: 5, key: 'dashboard_default_days', old_value: 7, new_value: 14, reason: 'Longer view', state: 'waiting', origin: 'tenant', requested_by: 'ab***@x.com', requested_at: '2026-12-08T10:00:00+00:00', decided_by: null, decided_at: null, decision_note: null };
const ITEM = { key: 'dashboard_default_days', name: 'Days shown by the Dashboard at first', unit: 'days', default: 7, min: 1, max: 92, safe: null, value: 7, source: 'default', waiting: null, last_decision: null };
const SAFE = { key: 'export_row_limit', name: 'Rows in one CSV export', unit: 'rows', default: 100000, min: 1000, max: 100000, safe: 'down', value: 100000, source: 'default', waiting: null, last_decision: null };
const STRICT = { key: 'min_face_px', name: 'Smallest face (pixels)', unit: 'pixels', default: 80, min: 40, max: 300, safe: null, value: 80, source: 'default', waiting: null, last_decision: null };

const page = (items: unknown[], next: number | null = null) => ({ kind: 'ok', data: { items, next_before: next, read_only: false } });
const make = (over: Record<string, unknown> = {}) => ({
  history: vi.fn().mockResolvedValue(page([REQ])),
  exportHistory: vi.fn().mockResolvedValue({ kind: 'ok', text: 'a', filename: 'parameter-history.csv' }),
  ...over,
});

const hook = (over: Record<string, unknown> = {}) => {
  const service = make(over);
  return renderHook(() => useParameterHistory(vi.fn(), service as never));
};

describe('filterOk (TC-PLT05-008-H01)', () => {
  it('accepts empty and well-formed filters only', () => {
    expect(filterOk({})).toBe(true);
    expect(filterOk({ from: '2026-12-01', to: '2026-12-08', tenant: '8e829dcd-2be8-424c-961b-487f66874db4' })).toBe(true);
    expect(filterOk({ from: '1 Dec' })).toBe(false);
    expect(filterOk({ tenant: 'abc' })).toBe(false);
  });
});

describe('useParameterHistory (TC-PLT05-008-H02)', () => {
  it('reads the first page, applies a good filter and refuses a bad one without a call', async () => {
    const service = make();
    const { result } = renderHook(() => useParameterHistory(vi.fn(), service as never));
    await waitFor(() => expect(result.current.state.kind).toBe('ready'));
    act(() => {
      expect(result.current.apply({ from: 'x' })).toBe(false);
    });
    expect(service.history).toHaveBeenCalledTimes(1);
    act(() => {
      expect(result.current.apply({ from: '2026-12-01' })).toBe(true);
    });
    await waitFor(() => expect(service.history).toHaveBeenCalledWith({ from: '2026-12-01' }));
  });
  it('adds the next page after the rows already shown', async () => {
    const service = make({ history: vi.fn().mockResolvedValueOnce(page([REQ], 5)).mockResolvedValueOnce(page([{ ...REQ, id: 4 }])) });
    const { result } = renderHook(() => useParameterHistory(vi.fn(), service as never));
    await waitFor(() => expect(result.current.state.kind).toBe('ready'));
    await act(async () => result.current.more());
    expect(service.history).toHaveBeenLastCalledWith({}, 5);
    expect(result.current.state.kind === 'ready' && result.current.state.items.map((i) => i.id)).toEqual([5, 4]);
    expect(result.current.state.kind === 'ready' && result.current.state.next).toBeNull();
  });
  it('exports the filter and hands the file to save; a refusal is a note', async () => {
    const save = vi.fn();
    const service = make();
    const { result } = renderHook(() => useParameterHistory(save, service as never));
    await waitFor(() => expect(result.current.state.kind).toBe('ready'));
    await act(async () => result.current.exportCsv());
    expect(save).toHaveBeenCalledWith('a', 'parameter-history.csv');
    expect(result.current.note).toEqual({ kind: 'ok' });
    service.exportHistory.mockResolvedValue({ kind: 'rate_limited' });
    await act(async () => result.current.exportCsv());
    expect(result.current.note).toEqual({ kind: 'error', error: 'rate_limited' });
    service.exportHistory.mockRejectedValue(new Error('x'));
    await act(async () => result.current.exportCsv());
    expect(result.current.note).toEqual({ kind: 'error', error: 'failed' });
    service.exportHistory.mockResolvedValue({ kind: 'session_ended' });
    await act(async () => result.current.exportCsv());
    expect(result.current.state.kind).toBe('session_ended');
  });
  it('follows a read that is forbidden, ended, failed or thrown, and reads again on retry', async () => {
    for (const [kind, want] of [['forbidden', 'forbidden'], ['session_ended', 'session_ended'], ['failed', 'failed']] as const) {
      const { result } = hook({ history: vi.fn().mockResolvedValue({ kind }) });
      await waitFor(() => expect(result.current.state.kind).toBe(want));
    }
    const thrown = hook({ history: vi.fn().mockRejectedValue(new Error('x')) });
    await waitFor(() => expect(thrown.result.current.state.kind).toBe('failed'));
    const service = make({ history: vi.fn().mockResolvedValueOnce({ kind: 'failed' }).mockResolvedValue(page([])) });
    const { result } = renderHook(() => useParameterHistory(vi.fn(), service as never));
    await waitFor(() => expect(result.current.state.kind).toBe('failed'));
    act(() => result.current.retry());
    await waitFor(() => expect(result.current.state.kind).toBe('ready'));
  });
});
