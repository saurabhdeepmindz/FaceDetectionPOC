/**
 * @file     src/features/monitoring/hooks/useDashboard.test.tsx
 * @module   Tenant dashboard
 * @description
 *   Tests of the dashboard hook.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN01-003, US-TEN01-004, US-TEN01-008, US-TEN01-009, US-TEN01-013
 * @subtask  ST-TEN01-008-FE-07
 * @contract C-TEN01-03, C-TEN01-04, C-TEN01-05
 */
import { act, renderHook, waitFor } from '@testing-library/react';
import { afterEach, describe, expect, it, vi } from 'vitest';

import { useDashboard } from './useDashboard';

const SUMMARY = {
  from: '2026-12-02', to: '2026-12-08', gate: null,
  tiles: { checks: 90, spoofs_blocked: 3, refused: 10, refused_percent: 10, latency_p95_ms: 180.5, latency_avg_ms: 120, target_ms: 250 },
  outcome_mix: [{ outcome: 'matched', count: 60, share_percent: 60 }, { outcome: 'not_matched', count: 30, share_percent: 30 }, { outcome: 'refused', count: 7, share_percent: 7 }, { outcome: 'spoof', count: 3, share_percent: 3 }],
  reasons: [{ reason: 'FACE_TOO_SMALL', count: 5, share_percent: 50 }, { reason: 'SPOOF_SUSPECTED', count: 3, share_percent: 30 }],
  allowance: { limit: 1000, used: 850, percent: 85 }, has_data: true, tenant_status: 'active',
  gates: [{ id: 'grp_a', name: 'Main gate' }], data_to: '2026-12-08T10:00:00+00:00',
};
const SERIES = { step: 'hour', from: '2026-12-02', to: '2026-12-08', gate: null, target_ms: 250, points: [{ at: '2026-12-08T14:00', checks: 12, avg_ms: 110, p95_ms: 200 }, { at: '2026-12-08T15:00', checks: 8, avg_ms: null, p95_ms: null }], data_to: '2026-12-08T10:00:00+00:00' };
const make = (over: Record<string, unknown> = {}) => ({
  summary: vi.fn().mockResolvedValue({ kind: 'ok', summary: SUMMARY }),
  series: vi.fn().mockResolvedValue({ kind: 'ok', series: SERIES }),
  exportCsv: vi.fn().mockResolvedValue({ kind: 'ok', text: 'Outcome\r\n', filename: 'f.csv' }),
  ...over,
});
const hook = (service: ReturnType<typeof make>, save = vi.fn()) => renderHook(() => useDashboard(save, service as never));

describe('useDashboard (TC-TEN01-008-H01)', () => {
  it('reads the summary and the series together', async () => {
    const service = make();
    const { result } = hook(service);
    await waitFor(() => expect(result.current.state.kind).toBe('ready'));
    expect(service.summary).toHaveBeenCalledTimes(1);
    expect(service.series).toHaveBeenCalledTimes(1);
  });
  it('applies the typed filters, clears them and refreshes', async () => {
    const service = make();
    const { result } = hook(service);
    await waitFor(() => expect(result.current.state.kind).toBe('ready'));
    act(() => result.current.setDraft({ ...result.current.draft, gate: 'grp_a' }));
    expect(service.summary).toHaveBeenCalledTimes(1);
    act(() => result.current.apply());
    await waitFor(() => expect(service.summary).toHaveBeenLastCalledWith(expect.objectContaining({ gate: 'grp_a' })));
    act(() => result.current.clear());
    await waitFor(() => expect(service.summary).toHaveBeenLastCalledWith(expect.objectContaining({ gate: '' })));
    expect(result.current.draft.gate).toBe('');
    const before = service.summary.mock.calls.length;
    act(() => result.current.refresh());
    await waitFor(() => expect(service.summary.mock.calls.length).toBe(before + 1));
  });
  it('follows a read that is forbidden, ended, invalid, failed, rate limited or thrown', async () => {
    for (const [kind, want] of [['forbidden', 'forbidden'], ['session_ended', 'session_ended'], ['invalid', 'invalid'], ['failed', 'failed'], ['rate_limited', 'failed']] as const) {
      const { result } = hook(make({ summary: vi.fn().mockResolvedValue({ kind }) }));
      await waitFor(() => expect(result.current.state.kind).toBe(want));
    }
    const second = hook(make({ series: vi.fn().mockResolvedValue({ kind: 'forbidden' }) }));
    await waitFor(() => expect(second.result.current.state.kind).toBe('forbidden'));
    const thrown = hook(make({ series: vi.fn().mockRejectedValue(new Error('x')) }));
    await waitFor(() => expect(thrown.result.current.state.kind).toBe('failed'));
  });
});

describe('useDashboard export (TC-TEN01-013-H01)', () => {
  it('exports one panel and hands the file on', async () => {
    const service = make();
    const save = vi.fn();
    const { result } = hook(service, save);
    await waitFor(() => expect(result.current.state.kind).toBe('ready'));
    await act(async () => result.current.exportPanel('reason'));
    expect(service.exportCsv).toHaveBeenCalledWith('reason', expect.anything());
    expect(save).toHaveBeenCalledWith('Outcome\r\n', 'f.csv');
    expect(result.current.note).toEqual({ kind: 'ok', metric: 'reason' });
  });
  it('shows a refusal, a thrown error and an ended session without saving', async () => {
    const save = vi.fn();
    const refused = hook(make({ exportCsv: vi.fn().mockResolvedValue({ kind: 'rate_limited' }) }), save);
    await waitFor(() => expect(refused.result.current.state.kind).toBe('ready'));
    await act(async () => refused.result.current.exportPanel('checks'));
    expect(refused.result.current.note).toEqual({ kind: 'error', metric: 'checks', error: 'rate_limited' });
    const thrown = hook(make({ exportCsv: vi.fn().mockRejectedValue(new Error('x')) }), save);
    await waitFor(() => expect(thrown.result.current.state.kind).toBe('ready'));
    await act(async () => thrown.result.current.exportPanel('latency'));
    expect(thrown.result.current.note).toEqual({ kind: 'error', metric: 'latency', error: 'failed' });
    const ended = hook(make({ exportCsv: vi.fn().mockResolvedValue({ kind: 'session_ended' }) }), save);
    await waitFor(() => expect(ended.result.current.state.kind).toBe('ready'));
    await act(async () => ended.result.current.exportPanel('outcome'));
    expect(ended.result.current.state.kind).toBe('session_ended');
    expect(save).not.toHaveBeenCalled();
  });
});

describe('useDashboard automatic refresh (TC-TEN01-003-H30)', () => {
  afterEach(() => vi.useRealTimers());

  it('is off by default and reads again quietly on the chosen interval', async () => {
    const service = make();
    const { result } = hook(service);
    await waitFor(() => expect(result.current.state.kind).toBe('ready'));
    expect(result.current.autoEvery).toBe(0);
    vi.useFakeTimers();
    act(() => result.current.setAutoEvery(30));
    await act(async () => {
      await vi.advanceTimersByTimeAsync(30_000);
    });
    expect(service.summary).toHaveBeenCalledTimes(2);
    expect(result.current.state.kind).toBe('ready');
    await act(async () => {
      await vi.advanceTimersByTimeAsync(30_000);
    });
    expect(service.summary).toHaveBeenCalledTimes(3);
  });

  it('keeps the last good figures when a quiet read fails, and stops when switched off', async () => {
    const service = make();
    const { result } = hook(service);
    await waitFor(() => expect(result.current.state.kind).toBe('ready'));
    vi.useFakeTimers();
    act(() => result.current.setAutoEvery(60));
    service.summary.mockRejectedValue(new Error('down'));
    await act(async () => {
      await vi.advanceTimersByTimeAsync(60_000);
    });
    expect(result.current.state.kind).toBe('ready');
    act(() => result.current.setAutoEvery(0));
    const calls = service.summary.mock.calls.length;
    await act(async () => {
      await vi.advanceTimersByTimeAsync(300_000);
    });
    expect(service.summary).toHaveBeenCalledTimes(calls);
  });

  it('does not read while the tab is hidden', async () => {
    const service = make();
    const { result } = hook(service);
    await waitFor(() => expect(result.current.state.kind).toBe('ready'));
    vi.useFakeTimers();
    Object.defineProperty(document, 'hidden', { configurable: true, get: () => true });
    act(() => result.current.setAutoEvery(30));
    await act(async () => {
      await vi.advanceTimersByTimeAsync(90_000);
    });
    expect(service.summary).toHaveBeenCalledTimes(1);
    Object.defineProperty(document, 'hidden', { configurable: true, get: () => false });
  });
});
