/**
 * @file     src/features/usage/hooks/useUsage.test.tsx
 * @module   Tenant usage
 * @description
 *   Tests of the useUsage hook.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-08
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN08-001, US-TEN08-002
 * @subtask  ST-TEN08-001-FE-07
 * @contract C-TEN08-01, C-TEN08-02
 */
import { act, renderHook, waitFor } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

import { useUsage } from './useUsage';

const REPORT = { month: '2026-12', allowance: 10, checks_used: 1, photos: 1, share_percent: 10, limit_reached: false, warning_80: false, empty: false, oldest_month: '2026-10', days: [{ day: '2026-12-08', checks: 1, photos: 1 }, { day: '2026-12-07', checks: 0, photos: 0 }] };
const make = (over: Record<string, unknown> = {}) => ({
  report: vi.fn().mockResolvedValue({ kind: 'ok', report: REPORT }),
  exportCsv: vi.fn().mockResolvedValue({ kind: 'ok', text: 'day,checks,photos\r\n', filename: 'f.csv' }),
  ...over,
});
const hook = (service: ReturnType<typeof make>, save = vi.fn()) => renderHook(() => useUsage(save, service as never));

describe('useUsage (TC-TEN08-001-H01)', () => {
  it('reads the default month, then the chosen month', async () => {
    const service = make();
    const { result } = hook(service);
    await waitFor(() => expect(result.current.state.kind).toBe('ready'));
    expect(service.report).toHaveBeenCalledWith(undefined);
    expect(result.current.current).toBe('2026-12');
    act(() => result.current.choose('2026-11'));
    await waitFor(() => expect(service.report).toHaveBeenLastCalledWith('2026-11'));
    expect(result.current.current).toBe('2026-12');
  });
  it('exports the days shown, oldest to newest, and hands the file on', async () => {
    const service = make();
    const save = vi.fn();
    const { result } = hook(service, save);
    await waitFor(() => expect(result.current.state.kind).toBe('ready'));
    await act(async () => result.current.exportMonth());
    expect(service.exportCsv).toHaveBeenCalledWith('2026-12-07', '2026-12-08');
    expect(save).toHaveBeenCalledWith('day,checks,photos\r\n', 'f.csv');
    expect(result.current.note).toEqual({ kind: 'ok' });
  });
  it('shows an export refusal and does not save', async () => {
    const service = make({ exportCsv: vi.fn().mockResolvedValue({ kind: 'rate_limited' }) });
    const save = vi.fn();
    const { result } = hook(service, save);
    await waitFor(() => expect(result.current.state.kind).toBe('ready'));
    await act(async () => result.current.exportMonth());
    expect(result.current.note).toEqual({ kind: 'error', error: 'rate_limited' });
    expect(save).not.toHaveBeenCalled();
  });
  it('follows a read that is forbidden, ended or thrown', async () => {
    for (const [answer, kind] of [[{ kind: 'forbidden' }, 'forbidden'], [{ kind: 'session_ended' }, 'session_ended'], [{ kind: 'failed' }, 'failed']] as const) {
      const { result } = hook(make({ report: vi.fn().mockResolvedValue(answer) }));
      await waitFor(() => expect(result.current.state.kind).toBe(kind));
    }
    const { result } = hook(make({ report: vi.fn().mockRejectedValue(new Error('x')) }));
    await waitFor(() => expect(result.current.state.kind).toBe('failed'));
  });
  it('reads again on retry', async () => {
    const service = make({ report: vi.fn().mockResolvedValueOnce({ kind: 'failed' }).mockResolvedValue({ kind: 'ok', report: REPORT }) });
    const { result } = hook(service);
    await waitFor(() => expect(result.current.state.kind).toBe('failed'));
    act(() => result.current.retry());
    await waitFor(() => expect(result.current.state.kind).toBe('ready'));
  });
});
