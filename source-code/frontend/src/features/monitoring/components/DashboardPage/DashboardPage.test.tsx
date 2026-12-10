/**
 * @file     src/features/monitoring/components/DashboardPage/DashboardPage.test.tsx
 * @module   Tenant dashboard
 * @description
 *   Tests of the Tenant Dashboard page.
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
import { fireEvent, render, screen, within } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

import { EMPTY_KPI_FILTER } from '../../types/kpis.types';
import { DashboardPage } from './DashboardPage';
import type { DashboardPageProps } from './DashboardPage';

const SUMMARY = {
  from: '2026-12-02', to: '2026-12-08', gate: null,
  tiles: { checks: 90, spoofs_blocked: 3, refused: 10, refused_percent: 10, latency_p95_ms: 180.5, latency_avg_ms: 120, target_ms: 250 },
  outcome_mix: [{ outcome: 'matched', count: 60, share_percent: 60 }, { outcome: 'not_matched', count: 30, share_percent: 30 }, { outcome: 'refused', count: 7, share_percent: 7 }, { outcome: 'spoof', count: 3, share_percent: 3 }],
  reasons: [{ reason: 'FACE_TOO_SMALL', count: 5, share_percent: 50 }, { reason: 'SPOOF_SUSPECTED', count: 3, share_percent: 30 }],
  extras: { spoof_reasons: [{ reason: 'SPOOF_SUSPECTED', count: 3 }], busiest: { at: '2026-12-08T14:31', checks: 9 }, server_errors: 2 },
  allowance: { limit: 1000, used: 850, percent: 85 }, has_data: true, tenant_status: 'active',
  gates: [{ id: 'grp_a', name: 'Main gate' }], data_to: '2026-12-08T10:00:00+00:00',
};
const SERIES = { step: 'hour', from: '2026-12-02', to: '2026-12-08', gate: null, target_ms: 250, points: [{ at: '2026-12-08T14:00', checks: 12, avg_ms: 110, p95_ms: 200 }, { at: '2026-12-08T15:00', checks: 8, avg_ms: null, p95_ms: null }], data_to: '2026-12-08T10:00:00+00:00' };
function show(over: Partial<DashboardPageProps> = {}, summary: Record<string, unknown> = {}) {
  const props: DashboardPageProps = { state: { kind: 'ready', summary: { ...SUMMARY, ...summary } as never, series: SERIES as never }, draft: EMPTY_KPI_FILTER, isViewer: false, note: null, onDraft: vi.fn(), onApply: vi.fn(), onClear: vi.fn(), onRefresh: vi.fn(), onExport: vi.fn(), onOpenKeys: vi.fn(), ...over };
  render(<DashboardPage {...props} />);
  return props;
}

describe('DashboardPage (TC-TEN01-008-J21)', () => {
  it('shows the four tiles with their figures and the target', () => {
    show();
    expect(screen.getByRole('heading', { name: 'Dashboard', level: 1 })).toBeTruthy();
    expect(within(screen.getByTestId('tile-checks')).getByText('90')).toBeTruthy();
    expect(within(screen.getByTestId('tile-spoofs')).getByText('3')).toBeTruthy();
    expect(within(screen.getByTestId('tile-refused')).getByText('10% of all calls')).toBeTruthy();
    expect(within(screen.getByTestId('tile-latency')).getByText('180.5 ms')).toBeTruthy();
    expect(within(screen.getByTestId('tile-latency')).getByText('Target 250 ms')).toBeTruthy();
    expect(screen.getByTestId('dashboard-window').textContent).toBe('Showing 2026-12-02 to 2026-12-08. Figures read at 2026-12-08 15:30 (IST).');
    expect(screen.queryByTestId('dashboard-viewer')).toBeNull();
    expect(screen.queryByTestId('dashboard-suspended')).toBeNull();
  });
  it('shows a dash for a response time that has no figure', () => {
    show({}, { tiles: { ...SUMMARY.tiles, latency_p95_ms: null } });
    expect(within(screen.getByTestId('tile-latency')).getByText('\u2014')).toBeTruthy();
  });
  it('shows the allowance meter in words and the 80 per cent warning', () => {
    show();
    expect(screen.getByTestId('allowance-used').textContent).toBe('850 of 1,000 checks (85%)');
    expect(screen.getByTestId('allowance-warning')).toBeTruthy();
  });
  it('says no allowance is set', () => {
    show({}, { allowance: { limit: 0, used: 0, percent: 0 } });
    expect(screen.getByTestId('allowance-none')).toBeTruthy();
    expect(screen.queryByTestId('allowance-warning')).toBeNull();
  });
  it('shows the outcome mix and the refusals by reason, and switches a panel to its table', () => {
    show();
    const mix = screen.getByTestId('panel-outcome');
    expect(within(mix).getByText('Verified')).toBeTruthy();
    expect(within(mix).getByText('Spoof blocked')).toBeTruthy();
    fireEvent.click(within(mix).getByRole('button', { name: 'Table' }));
    expect(within(mix).getByRole('columnheader', { name: 'Outcome' })).toBeTruthy();
    expect(within(screen.getByTestId('panel-reason')).getByText('FACE_TOO_SMALL')).toBeTruthy();
  });
  it('draws checks and response time over time and lists their points in the table', () => {
    show();
    expect(screen.getByTestId('chart-checks')).toBeTruthy();
    expect(screen.getByTestId('chart-target')).toBeTruthy();
    const latency = screen.getByTestId('panel-latency');
    fireEvent.click(within(latency).getByRole('button', { name: 'Table' }));
    expect(within(latency).getAllByTestId('table-row')).toHaveLength(2);
    expect(within(latency).getByText('2026-12-08 14:00')).toBeTruthy();
  });
  it('says no call was refused and no checks in the period', () => {
    show({ state: { kind: 'ready', summary: { ...SUMMARY, reasons: [], outcome_mix: SUMMARY.outcome_mix.map((m) => ({ ...m, count: 0, share_percent: 0 })) } as never, series: { ...SERIES, points: [] } as never } });
    expect(within(screen.getByTestId('panel-reason')).getByText('No call was refused in this period.')).toBeTruthy();
    expect(within(screen.getByTestId('panel-checks')).getByText('No checks in this period.')).toBeTruthy();
  });
  it('sends the typed filters on apply, clear and refresh', () => {
    const p = show();
    fireEvent.change(screen.getByLabelText('Gate'), { target: { value: 'grp_a' } });
    expect(p.onDraft).toHaveBeenCalledWith({ ...EMPTY_KPI_FILTER, gate: 'grp_a' });
    fireEvent.change(screen.getByLabelText('From'), { target: { value: '2026-12-01' } });
    fireEvent.click(screen.getByRole('button', { name: 'Apply' }));
    fireEvent.click(screen.getByRole('button', { name: 'Clear' }));
    fireEvent.click(screen.getByRole('button', { name: 'Refresh' }));
    expect(p.onApply).toHaveBeenCalled();
    expect(p.onClear).toHaveBeenCalled();
    expect(p.onRefresh).toHaveBeenCalled();
  });
});

describe('DashboardPage states (TC-TEN01-014-J21)', () => {
  it('says No checks yet with Go to API Keys for an administrator and a note for a viewer', () => {
    const p = show({}, { has_data: false });
    expect(screen.getByText('No checks yet')).toBeTruthy();
    expect(screen.queryByTestId('panel-outcome')).toBeNull();
    fireEvent.click(screen.getByRole('button', { name: 'Go to API Keys' }));
    expect(p.onOpenKeys).toHaveBeenCalled();
  });
  it('tells a viewer to ask the administrator for a key', () => {
    show({ isViewer: true }, { has_data: false });
    expect(screen.getByText('Ask your administrator to make an API key.')).toBeTruthy();
    expect(screen.queryByRole('button', { name: 'Go to API Keys' })).toBeNull();
    expect(screen.getByTestId('dashboard-viewer')).toBeTruthy();
  });
  it('shows the suspended banner', () => {
    show({}, { tenant_status: 'suspended' });
    expect(screen.getByTestId('dashboard-suspended')).toBeTruthy();
  });
  it('exports a panel and says its outcome only on that panel', () => {
    const p = show({ note: { kind: 'error', metric: 'reason', error: 'rate_limited' } });
    fireEvent.click(screen.getByRole('button', { name: 'Export CSV: Checks over time' }));
    expect(p.onExport).toHaveBeenCalledWith('checks');
    expect(screen.getByTestId('panel-note-reason').textContent).toBe('Too many exports in a minute. Wait a moment and try again.');
    expect(screen.queryByTestId('panel-note-checks')).toBeNull();
  });
  it('shows each way the read can end', () => {
    for (const [kind, id] of [['loading', 'dashboard-loading'], ['forbidden', 'dashboard-forbidden'], ['invalid', 'dashboard-invalid'], ['failed', 'dashboard-failed']] as const) {
      const { unmount } = render(<DashboardPage {...({ state: { kind }, draft: EMPTY_KPI_FILTER, isViewer: false, note: null, onDraft: vi.fn(), onApply: vi.fn(), onClear: vi.fn(), onRefresh: vi.fn(), onExport: vi.fn(), onOpenKeys: vi.fn() } as DashboardPageProps)} />);
      expect(screen.getByTestId(id)).toBeTruthy();
      unmount();
    }
  });

  it('shows spoof attempts by reason, the busiest minute and the server errors (TC-TEN01-003-F10)', () => {
    show();
    expect(screen.getByTestId('extras-spoof-row').textContent).toContain('SPOOF_SUSPECTED: 3');
    expect(screen.getByTestId('extras-busiest').textContent).toContain('2026-12-08 14:31 (IST) with 9 checks');
    expect(screen.getByTestId('extras-errors').textContent).toContain('2 calls ended in a server error.');
  });

  it('says so when there is no spoof, no busiest minute and no error (TC-TEN01-003-F11)', () => {
    show({}, { extras: { spoof_reasons: [], busiest: null, server_errors: 0 } });
    expect(screen.getByTestId('extras-no-spoofs')).toBeTruthy();
    expect(screen.getByTestId('extras-busiest').textContent).toContain('No check in this period.');
    expect(screen.getByTestId('extras-errors').textContent).toContain('None in this period.');
  });

  it('shows no extra card when the server sent none (TC-TEN01-003-F12)', () => {
    show({}, { extras: null });
    expect(screen.queryByTestId('dashboard-extras')).toBeNull();
  });
  it('offers the automatic refresh choice only when wired, and sends the chosen seconds (TC-TEN01-003-C30)', () => {
    const { unmount } = render(<DashboardPage {...({ state: { kind: 'ready', summary: SUMMARY as never, series: SERIES as never }, draft: EMPTY_KPI_FILTER, isViewer: false, note: null, onDraft: vi.fn(), onApply: vi.fn(), onClear: vi.fn(), onRefresh: vi.fn(), onExport: vi.fn(), onOpenKeys: vi.fn() } as DashboardPageProps)} />);
    expect(screen.queryByTestId('dashboard-auto')).toBeNull();
    unmount();
    const onAutoEvery = vi.fn();
    show({ autoEvery: 0, onAutoEvery });
    const sel = screen.getByTestId('dashboard-auto') as HTMLSelectElement;
    expect(Array.from(sel.options).map((o) => o.textContent)).toEqual(['Off', 'Every 30 seconds', 'Every 1 minute', 'Every 5 minutes']);
    fireEvent.change(sel, { target: { value: '60' } });
    expect(onAutoEvery).toHaveBeenCalledWith(60);
  });
});
