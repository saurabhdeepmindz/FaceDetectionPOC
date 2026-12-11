/**
 * @file     src/features/monitoring/components/PlatformDashboardPanel/PlatformDashboardPanel.test.tsx
 * @module   Platform dashboard
 * @description
 *   Tests of the platform dashboard panel, the donut and the route.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-03
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT03-020, US-PLT03-021
 * @subtask  ST-PLT03-020-FE-06
 * @contract C-PLT03-20
 */
import { fireEvent, render, screen, waitFor } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

import { SERIES, SUMMARY } from '../../constants/platformDashboard.fixtures';
import { OutcomeDonut } from '../OutcomeDonut';
import { PlatformDashboardRoute } from '../PlatformDashboardRoute';

const service = (summary: unknown, series: unknown = { kind: 'ok', series: SERIES }) => ({ summary: vi.fn().mockResolvedValue(summary), series: vi.fn().mockResolvedValue(series) });
const OK = { kind: 'ok', summary: SUMMARY };

describe('PlatformDashboardRoute (TC-PLT03-020-J20)', () => {
  it('shows the tiles, the donut, both graphs, the reasons and the busiest tenants', async () => {
    render(<PlatformDashboardRoute onSessionEnded={vi.fn()} service={service(OK)} />);
    expect(await screen.findByTestId('pd-tiles')).not.toBeNull();
    expect(screen.getByTestId('pd-tile-checks').textContent).toContain('90');
    expect(screen.getByTestId('pd-tile-latency').textContent).toContain('240 ms');
    expect(screen.getByTestId('outcome-donut')).not.toBeNull();
    expect(screen.getByTestId('chart-latency')).not.toBeNull();
    expect(screen.getByTestId('chart-checks')).not.toBeNull();
    expect(screen.getByTestId('pd-reasons').textContent).toContain('ROAMING_TOO_FAR');
    expect(screen.getByTestId('pd-busiest').textContent).toContain('Alpha Co (ALPHA)');
  });
  it('asks again with the chosen tenant when Apply is pressed, and Clear goes back to all tenants', async () => {
    const s = service(OK);
    render(<PlatformDashboardRoute onSessionEnded={vi.fn()} service={s} />);
    await screen.findByTestId('pd-tiles');
    fireEvent.change(screen.getByLabelText('Tenant'), { target: { value: '00000000-0000-0000-0000-000000000001' } });
    fireEvent.click(screen.getByRole('button', { name: 'Apply' }));
    await waitFor(() => expect(s.summary).toHaveBeenLastCalledWith({ from: '', to: '', tenant: '00000000-0000-0000-0000-000000000001' }));
    fireEvent.click(screen.getByRole('button', { name: 'Clear' }));
    await waitFor(() => expect(s.summary).toHaveBeenLastCalledWith({ from: '', to: '', tenant: '' }));
  });
  it('says so when there are no checks', async () => {
    render(<PlatformDashboardRoute onSessionEnded={vi.fn()} service={service({ kind: 'ok', summary: { ...SUMMARY, has_data: false } })} />);
    expect(await screen.findByTestId('pd-empty')).not.toBeNull();
  });
  it('says what went wrong, and hands an ended session to the page', async () => {
    const ended = vi.fn();
    const a = render(<PlatformDashboardRoute onSessionEnded={ended} service={service({ kind: 'session_ended' })} />);
    await waitFor(() => expect(ended).toHaveBeenCalled());
    a.unmount();
    render(<PlatformDashboardRoute onSessionEnded={vi.fn()} service={service({ kind: 'forbidden' })} />);
    expect((await screen.findByTestId('platform-dashboard-error')).textContent).toContain('platform people');
  });
});

describe('OutcomeDonut (TC-PLT03-020-F12)', () => {
  it('draws an arc and a legend line for each outcome with a count, and an empty ring with none', () => {
    const a = render(<OutcomeDonut label="mix" slices={[{ key: 'matched', label: 'Verified', count: 8 }, { key: 'spoof', label: 'Spoofs', count: 2 }, { key: 'roaming', label: 'Roaming', count: 0 }]} />);
    expect(screen.getByTestId('donut-arc-matched')).not.toBeNull();
    expect(screen.getByTestId('donut-arc-spoof')).not.toBeNull();
    expect(screen.queryByTestId('donut-arc-roaming')).toBeNull();
    expect(screen.getByTestId('donut-legend-matched').textContent).toContain('Verified: 8');
    a.unmount();
    render(<OutcomeDonut label="mix" slices={[{ key: 'matched', label: 'Verified', count: 0 }]} />);
    expect(screen.queryByTestId('donut-arc-matched')).toBeNull();
  });
});
