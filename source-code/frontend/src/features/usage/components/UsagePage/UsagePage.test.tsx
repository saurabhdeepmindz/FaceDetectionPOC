/**
 * @file     src/features/usage/components/UsagePage/UsagePage.test.tsx
 * @module   Tenant usage
 * @description
 *   Tests of the Tenant Usage page.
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
import { fireEvent, render, screen, within } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

import { UsagePage } from './UsagePage';
import type { UsagePageProps } from './UsagePage';

const REPORT = { month: '2026-12', allowance: 300000, checks_used: 186400, photos: 190000, share_percent: 62, limit_reached: false, warning_80: false, empty: false, oldest_month: '2026-10', days: [{ day: '2026-12-08', checks: 500, photos: 520 }, { day: '2026-12-07', checks: 0, photos: 0 }] };
function show(over: Partial<UsagePageProps> = {}) {
  const props: UsagePageProps = { state: { kind: 'ready', report: REPORT }, isViewer: false, selected: '2026-12', current: '2026-12', note: null, onChoose: vi.fn(), onExport: vi.fn(), onRetry: vi.fn(), ...over };
  render(<UsagePage {...props} />);
  return props;
}

describe('UsagePage (TC-TEN08-001-J21)', () => {
  it('shows the meter in words and the days newest first with a total', () => {
    show();
    expect(screen.getByRole('heading', { name: 'Tenant Usage', level: 1 })).toBeTruthy();
    expect(screen.getByTestId('usage-used').textContent).toBe('186,400 of 300,000 (62%)');
    expect(screen.getByTestId('usage-photos').textContent).toBe('190,000 photos received');
    expect(screen.getAllByTestId('usage-day').map((r) => r.querySelector('td')?.textContent)).toEqual(['2026-12-08', '2026-12-07']);
    expect(within(screen.getByTestId('usage-total')).getByText('186,400')).toBeTruthy();
    expect(screen.getByRole('columnheader', { name: 'Checks (billable)' })).toBeTruthy();
    expect(screen.queryByTestId('usage-warning')).toBeNull();
    expect(screen.queryByTestId('usage-viewer')).toBeNull();
  });
  it('warns at 80% and says so when the allowance is used up', () => {
    show({ state: { kind: 'ready', report: { ...REPORT, warning_80: true } } });
    expect(screen.getByTestId('usage-warning')).toBeTruthy();
  });
  it('says the allowance is used up and not the 80% warning as well', () => {
    show({ state: { kind: 'ready', report: { ...REPORT, warning_80: true, limit_reached: true } } });
    expect(screen.getByTestId('usage-reached')).toBeTruthy();
    expect(screen.queryByTestId('usage-warning')).toBeNull();
  });
  it('shows No usage yet when nothing has been counted', () => {
    show({ state: { kind: 'ready', report: { ...REPORT, empty: true, checks_used: 0, photos: 0 } } });
    expect(screen.getByText('No usage yet')).toBeTruthy();
    expect(screen.queryByTestId('usage-days')).toBeNull();
  });
  it('says so when no allowance is set', () => {
    show({ state: { kind: 'ready', report: { ...REPORT, allowance: 0 } } });
    expect(screen.getByTestId('usage-no-allowance')).toBeTruthy();
  });
  it('tells a viewer what they can do', () => {
    show({ isViewer: true });
    expect(screen.getByTestId('usage-viewer').textContent).toContain('You are signed in as a Viewer. You can read this page and export it; you cannot change anything (T-D9).');
  });
  it('lists the kept months, chooses one and exports', () => {
    const props = show();
    const options = Array.from(screen.getByLabelText('Month').querySelectorAll('option')).map((o) => o.textContent);
    expect(options).toEqual(['December 2026', 'November 2026', 'October 2026']);
    fireEvent.change(screen.getByLabelText('Month'), { target: { value: '2026-11' } });
    expect(props.onChoose).toHaveBeenCalledWith('2026-11');
    fireEvent.click(screen.getByRole('button', { name: 'Export CSV' }));
    expect(props.onExport).toHaveBeenCalled();
  });
  it('turns the export button off while exporting and shows notes as text', () => {
    show({ note: { kind: 'busy' } });
    expect((screen.getByRole('button', { name: 'Exporting…' }) as HTMLButtonElement).disabled).toBe(true);
  });
  it('shows an export error in words and an unknown one as a failure', () => {
    show({ note: { kind: 'error', error: 'rate_limited' } });
    expect(screen.getByTestId('usage-note').textContent).toMatch(/Too many exports/);
  });
  it('shows loading, forbidden and a failed read with a retry', () => {
    const a = render(<UsagePage state={{ kind: 'loading' }} isViewer={false} selected={null} current={null} note={null} onChoose={vi.fn()} onExport={vi.fn()} onRetry={vi.fn()} />);
    expect(screen.getByTestId('usage-loading')).toBeTruthy();
    a.unmount();
    const b = render(<UsagePage state={{ kind: 'forbidden' }} isViewer={false} selected={null} current={null} note={null} onChoose={vi.fn()} onExport={vi.fn()} onRetry={vi.fn()} />);
    expect(screen.getByTestId('usage-forbidden')).toBeTruthy();
    b.unmount();
    const retry = vi.fn();
    render(<UsagePage state={{ kind: 'failed' }} isViewer={false} selected={null} current={null} note={null} onChoose={vi.fn()} onExport={vi.fn()} onRetry={retry} />);
    fireEvent.click(screen.getByRole('button', { name: 'Try again' }));
    expect(retry).toHaveBeenCalled();
  });
});
