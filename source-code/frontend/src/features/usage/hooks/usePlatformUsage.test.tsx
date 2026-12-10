/**
 * @file     src/features/usage/hooks/usePlatformUsage.test.tsx
 * @module   Platform usage
 * @description
 *   Tests of the usePlatformUsage hook and the route.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-03
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT03-009, US-PLT03-010, US-PLT03-011
 * @subtask  ST-PLT03-009-FE-12
 * @contract C-PLT03-01, C-PLT03-02
 */
import { act, fireEvent, render, renderHook, screen, waitFor } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

import { usePlatformUsage } from './usePlatformUsage';
import { PlatformUsageRoute } from '../components/PlatformUsageRoute';

const REPORT = { from: '2026-12', to: '2026-12', current_month: '2026-12', oldest_month: '2025-01', empty: false, sums_agree: true,
  rows: [{ tenant_id: 'a1b2c3d4-0000-4000-8000-000000000001', name: 'Alpha Industries', code: 'ALPHA', status: 'active', checks: 10, matched: 6, not_matched: 4, refused: 2, spoof: 1, photos: 12 }, { tenant_id: 'a1b2c3d4-0000-4000-8000-000000000002', name: '<b>Beta</b>', code: 'BETA', status: 'suspended', checks: 0, matched: 0, not_matched: 0, refused: 0, spoof: 0, photos: 0 }],
  total: { checks: 10, matched: 6, not_matched: 4, refused: 2, spoof: 1, photos: 12 },
  tenant_options: [{ id: 'a1b2c3d4-0000-4000-8000-000000000001', name: 'Alpha Industries', code: 'ALPHA' }, { id: 'a1b2c3d4-0000-4000-8000-000000000002', name: '<b>Beta</b>', code: 'BETA' }] };
const make = (over: Record<string, unknown> = {}) => ({
  platformReport: vi.fn().mockResolvedValue({ kind: 'ok', report: REPORT }),
  exportPlatformCsv: vi.fn().mockResolvedValue({ kind: 'ok', text: 'x', filename: 'f.csv' }),
  ...over,
});
const hook = (service: ReturnType<typeof make>, save = vi.fn(), onFilter = vi.fn(), initial = {}) => renderHook(() => usePlatformUsage(save, initial, onFilter, service as never));

describe('usePlatformUsage (TC-PLT03-009-H01)', () => {
  it('reads the filter, reads again when it changes and tells the address', async () => {
    const service = make();
    const onFilter = vi.fn();
    const { result } = hook(service, vi.fn(), onFilter);
    await waitFor(() => expect(result.current.state.kind).toBe('ready'));
    act(() => result.current.change({ from: '2026-10', to: '2026-12' }));
    await waitFor(() => expect(service.platformReport).toHaveBeenLastCalledWith({ from: '2026-10', to: '2026-12' }));
    expect(onFilter).toHaveBeenCalledWith({ from: '2026-10', to: '2026-12' });
  });
  it('exports the period and tenant shown and hands the file on; a refusal is not saved', async () => {
    const service = make();
    const save = vi.fn();
    const { result } = hook(service, save, vi.fn(), { tenant: 'a1b2c3d4-0000-4000-8000-000000000001' });
    await waitFor(() => expect(result.current.state.kind).toBe('ready'));
    await act(async () => result.current.exportNow());
    expect(service.exportPlatformCsv).toHaveBeenCalledWith({ from: '2026-12', to: '2026-12', tenant: 'a1b2c3d4-0000-4000-8000-000000000001' });
    expect(save).toHaveBeenCalledWith('x', 'f.csv');
    const refusing = make({ exportPlatformCsv: vi.fn().mockResolvedValue({ kind: 'rate_limited' }) });
    const other = hook(refusing, save);
    await waitFor(() => expect(other.result.current.state.kind).toBe('ready'));
    await act(async () => other.result.current.exportNow());
    expect(other.result.current.note).toEqual({ kind: 'error', error: 'rate_limited' });
  });
  it('follows invalid, forbidden, ended, failed and a thrown read, and retries', async () => {
    for (const [answer, kind] of [[{ kind: 'invalid' }, 'invalid'], [{ kind: 'forbidden' }, 'forbidden'], [{ kind: 'session_ended' }, 'session_ended'], [{ kind: 'failed' }, 'failed']] as const) {
      const { result } = hook(make({ platformReport: vi.fn().mockResolvedValue(answer) }));
      await waitFor(() => expect(result.current.state.kind).toBe(kind));
    }
    const { result } = hook(make({ platformReport: vi.fn().mockRejectedValueOnce(new Error('x')).mockResolvedValue({ kind: 'ok', report: REPORT }) }));
    await waitFor(() => expect(result.current.state.kind).toBe('failed'));
    act(() => result.current.retry());
    await waitFor(() => expect(result.current.state.kind).toBe('ready'));
  });
});

describe('PlatformUsageRoute (TC-PLT03-009-J22)', () => {
  it('shows the page and exports through the saver', async () => {
    const save = vi.fn();
    render(<PlatformUsageRoute onSessionEnded={vi.fn()} service={make()} save={save} />);
    await screen.findByTestId('usage-table');
    fireEvent.click(screen.getByRole('button', { name: 'Export CSV' }));
    await waitFor(() => expect(save).toHaveBeenCalledWith('x', 'f.csv'));
  });
  it('tells the page when the session has ended', async () => {
    const ended = vi.fn();
    render(<PlatformUsageRoute onSessionEnded={ended} service={make({ platformReport: vi.fn().mockResolvedValue({ kind: 'session_ended' }) })} />);
    await waitFor(() => expect(ended).toHaveBeenCalled());
  });
});
