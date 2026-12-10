/**
 * @file     src/features/usage/components/PlatformUsagePage/PlatformUsagePage.test.tsx
 * @module   Platform usage
 * @description
 *   Tests of the Platform Usage Report page.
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
import { fireEvent, render, screen, within } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

import { PlatformUsagePage } from './PlatformUsagePage';
import type { PlatformUsagePageProps } from './PlatformUsagePage';

const REPORT = { from: '2026-12', to: '2026-12', current_month: '2026-12', oldest_month: '2025-01', empty: false, sums_agree: true,
  rows: [{ tenant_id: 'a1b2c3d4-0000-4000-8000-000000000001', name: 'Alpha Industries', code: 'ALPHA', status: 'active', checks: 10, matched: 6, not_matched: 4, refused: 2, spoof: 1, photos: 12 }, { tenant_id: 'a1b2c3d4-0000-4000-8000-000000000002', name: '<b>Beta</b>', code: 'BETA', status: 'suspended', checks: 0, matched: 0, not_matched: 0, refused: 0, spoof: 0, photos: 0 }],
  total: { checks: 10, matched: 6, not_matched: 4, refused: 2, spoof: 1, photos: 12 },
  tenant_options: [{ id: 'a1b2c3d4-0000-4000-8000-000000000001', name: 'Alpha Industries', code: 'ALPHA' }, { id: 'a1b2c3d4-0000-4000-8000-000000000002', name: '<b>Beta</b>', code: 'BETA' }] };
function show(over: Partial<PlatformUsagePageProps> = {}) {
  const props: PlatformUsagePageProps = { state: { kind: 'ready', report: REPORT }, filter: {}, note: null, onChange: vi.fn(), onExport: vi.fn(), onRetry: vi.fn(), ...over };
  render(<PlatformUsagePage {...props} />);
  return props;
}

describe('PlatformUsagePage (TC-PLT03-009-J21)', () => {
  it('shows a row for each tenant, a total row and the how-counted box; names are plain text', () => {
    show();
    expect(screen.getByRole('heading', { name: 'Platform Usage Report', level: 1 })).toBeTruthy();
    const rows = screen.getAllByTestId('usage-row');
    expect(rows[0].textContent).toContain('Alpha Industries (ALPHA)');
    expect(rows[1].textContent).toContain('<b>Beta</b> (BETA) (suspended)');
    expect(rows[1].querySelector('b')).toBeNull();
    expect(within(screen.getByTestId('usage-total')).getByText('10')).toBeTruthy();
    expect(screen.getByRole('columnheader', { name: 'Photos received' })).toBeTruthy();
    expect(screen.getByTestId('usage-how').textContent).toContain('does not price or invoice');
    expect(screen.queryByTestId('usage-not-agree')).toBeNull();
  });
  it('offers the months, this one back to the oldest, and tells the page what was chosen', () => {
    const props = show();
    const months = Array.from(screen.getByLabelText('From month').querySelectorAll('option')).map((o) => o.value);
    expect(months).toHaveLength(24);
    expect(months[0]).toBe('2026-12');
    expect(months[23]).toBe('2025-01');
    fireEvent.change(screen.getByLabelText('From month'), { target: { value: '2026-10' } });
    expect(props.onChange).toHaveBeenLastCalledWith({ from: '2026-10', to: '2026-12', tenant: undefined });
    fireEvent.change(screen.getByLabelText('Tenant'), { target: { value: 'a1b2c3d4-0000-4000-8000-000000000002' } });
    expect(props.onChange).toHaveBeenLastCalledWith({ from: '2026-12', to: '2026-12', tenant: 'a1b2c3d4-0000-4000-8000-000000000002' });
    fireEvent.click(screen.getByRole('button', { name: 'Export CSV' }));
    expect(props.onExport).toHaveBeenCalled();
  });
  it('shows No checks in this period and keeps the filter and the export', () => {
    show({ state: { kind: 'ready', report: { ...REPORT, empty: true } } });
    expect(screen.getByText('No checks in this period')).toBeTruthy();
    expect(screen.queryByTestId('usage-table')).toBeNull();
    expect(screen.getByRole('button', { name: 'Export CSV' })).toBeTruthy();
  });
  it('warns when the outcomes do not add up', () => {
    show({ state: { kind: 'ready', report: { ...REPORT, sums_agree: false } } });
    expect(screen.getByTestId('usage-not-agree')).toBeTruthy();
  });
  it('turns the export off while it runs and says an export refusal in words', () => {
    const a = render(<PlatformUsagePage state={{ kind: 'ready', report: REPORT }} filter={{}} note={{ kind: 'busy' }} onChange={vi.fn()} onExport={vi.fn()} onRetry={vi.fn()} />);
    expect((screen.getByRole('button', { name: 'Exporting…' }) as HTMLButtonElement).disabled).toBe(true);
    a.unmount();
    show({ note: { kind: 'error', error: 'rate_limited' } });
    expect(screen.getByTestId('usage-note').textContent).toMatch(/Too many exports/);
  });
  it('shows loading, forbidden, an invalid period and a failed read with a retry', () => {
    for (const [state, id] of [[{ kind: 'loading' }, 'usage-loading'], [{ kind: 'forbidden' }, 'usage-forbidden'], [{ kind: 'invalid' }, 'usage-invalid']] as const) {
      const r = render(<PlatformUsagePage state={state} filter={{}} note={null} onChange={vi.fn()} onExport={vi.fn()} onRetry={vi.fn()} />);
      expect(screen.getByTestId(id)).toBeTruthy();
      r.unmount();
    }
    const retry = vi.fn();
    render(<PlatformUsagePage state={{ kind: 'failed' }} filter={{}} note={null} onChange={vi.fn()} onExport={vi.fn()} onRetry={retry} />);
    fireEvent.click(screen.getByRole('button', { name: 'Try again' }));
    expect(retry).toHaveBeenCalled();
  });
});
