/**
 * @file     src/features/parameters/hooks/useApprovals.test.tsx
 * @module   Tenant parameters
 * @description
 *   Tests of the Parameter Approvals state.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-05
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT05-006, US-PLT05-007
 * @subtask  ST-PLT05-003-FE-07
 * @contract C-PLT05-03, C-PLT05-04, C-PLT05-05, C-PLT05-07
 */
import { act, renderHook, waitFor } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

import { useApprovals } from './useApprovals';

const REQ = { id: 5, key: 'dashboard_default_days', old_value: 7, new_value: 14, reason: 'Longer view', state: 'waiting', origin: 'tenant', requested_by: 'ab***@x.com', requested_at: '2026-12-08T10:00:00+00:00', decided_by: null, decided_at: null, decision_note: null };
const ITEM = { key: 'dashboard_default_days', name: 'Days shown by the Dashboard at first', unit: 'days', default: 7, min: 1, max: 92, safe: null, value: 7, source: 'default', waiting: null, last_decision: null };
const SAFE = { key: 'export_row_limit', name: 'Rows in one CSV export', unit: 'rows', default: 100000, min: 1000, max: 100000, safe: 'down', value: 100000, source: 'default', waiting: null, last_decision: null };
const STRICT = { key: 'min_face_px', name: 'Smallest face (pixels)', unit: 'pixels', default: 80, min: 40, max: 300, safe: null, value: 80, source: 'default', waiting: null, last_decision: null };

const make = (over: Record<string, unknown> = {}) => ({
  queue: vi.fn().mockResolvedValue({ kind: 'ok', data: { items: [REQ], next_before: null, read_only: false } }),
  approve: vi.fn().mockResolvedValue({ kind: 'ok', request: { ...REQ, state: 'approved' } }),
  reject: vi.fn().mockResolvedValue({ kind: 'ok', request: { ...REQ, state: 'rejected' } }),
  ...over,
});

const hook = (over: Record<string, unknown> = {}) => {
  const service = make(over);
  return renderHook(() => useApprovals(service as never));
};

describe('useApprovals (TC-PLT05-006-H01)', () => {
  it('reads the waiting list first and another state when chosen', async () => {
    const service = make();
    const { result } = renderHook(() => useApprovals(service as never));
    await waitFor(() => expect(result.current.state.kind).toBe('ready'));
    expect(service.queue).toHaveBeenCalledWith('waiting');
    act(() => result.current.choose('approved'));
    await waitFor(() => expect(service.queue).toHaveBeenCalledWith('approved'));
  });
  it('approves and rejects one request, marks the row and reads again', async () => {
    const service = make();
    const { result } = renderHook(() => useApprovals(service as never));
    await waitFor(() => expect(result.current.state.kind).toBe('ready'));
    await act(async () => result.current.decide(5, 'approve', 'fine'));
    expect(service.approve).toHaveBeenCalledWith(5, 'fine');
    expect(result.current.rows[5]).toEqual({ kind: 'approved' });
    await act(async () => result.current.decide(5, 'reject', 'Not now'));
    expect(service.reject).toHaveBeenCalledWith(5, 'Not now');
    expect(result.current.rows[5]).toEqual({ kind: 'rejected' });
    await waitFor(() => expect(service.queue.mock.calls.length).toBeGreaterThanOrEqual(3));
  });
  it('shows a refused or thrown decision on the row and follows an ended session', async () => {
    const a = hook({ approve: vi.fn().mockResolvedValue({ kind: 'conflict' }) });
    await waitFor(() => expect(a.result.current.state.kind).toBe('ready'));
    await act(async () => a.result.current.decide(5, 'approve', ''));
    expect(a.result.current.rows[5]).toEqual({ kind: 'error', error: 'conflict' });
    const b = hook({ reject: vi.fn().mockRejectedValue(new Error('x')) });
    await waitFor(() => expect(b.result.current.state.kind).toBe('ready'));
    await act(async () => b.result.current.decide(5, 'reject', 'Not now'));
    expect(b.result.current.rows[5]).toEqual({ kind: 'error', error: 'failed' });
    const c = hook({ approve: vi.fn().mockResolvedValue({ kind: 'session_ended' }) });
    await waitFor(() => expect(c.result.current.state.kind).toBe('ready'));
    await act(async () => c.result.current.decide(5, 'approve', ''));
    expect(c.result.current.state.kind).toBe('session_ended');
  });
  it('follows a read that is forbidden, ended, failed or thrown, and reads again on retry', async () => {
    for (const [kind, want] of [['forbidden', 'forbidden'], ['session_ended', 'session_ended'], ['failed', 'failed']] as const) {
      const { result } = hook({ queue: vi.fn().mockResolvedValue({ kind }) });
      await waitFor(() => expect(result.current.state.kind).toBe(want));
    }
    const thrown = hook({ queue: vi.fn().mockRejectedValue(new Error('x')) });
    await waitFor(() => expect(thrown.result.current.state.kind).toBe('failed'));
    const service = make({ queue: vi.fn().mockResolvedValueOnce({ kind: 'failed' }).mockResolvedValue({ kind: 'ok', data: { items: [], next_before: null, read_only: false } }) });
    const { result } = renderHook(() => useApprovals(service as never));
    await waitFor(() => expect(result.current.state.kind).toBe('failed'));
    act(() => result.current.retry());
    await waitFor(() => expect(result.current.state.kind).toBe('ready'));
  });
});
