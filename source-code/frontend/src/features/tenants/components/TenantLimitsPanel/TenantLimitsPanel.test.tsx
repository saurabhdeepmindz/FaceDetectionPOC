/**
 * @file     src/features/tenants/components/TenantLimitsPanel/TenantLimitsPanel.test.tsx
 * @module   Tenant limits
 * @description
 *   Tests of the allowance and capabilities cards.
 *   In plain words: the figures are the server's; the warning shows from 80 per cent; a role that may not change sees the ticks disabled with no save button.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-02
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT02-009, US-PLT02-010
 * @subtask  ST-PLT02-009-FE-08
 * @contract C-PLT02-03
 */
import { fireEvent, render, screen } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

import { TenantLimitsPanel } from './TenantLimitsPanel';
import type { TenantLimitsPanelProps } from './TenantLimitsPanel';

const F = { infrared: false, standalone_liveness: true };
const A = (over: Record<string, unknown> = {}) => ({ month: '2026-12-01', monthly_allowance: 1000, used: 500, percent: 50, warned: false, ...over });
function show(over: Partial<TenantLimitsPanelProps> = {}) {
  const props: TenantLimitsPanelProps = { state: { kind: 'ready', features: F, allowance: A() }, note: null, canChange: true, finished: false, onSave: vi.fn(), onRetry: vi.fn(), ...over };
  render(<TenantLimitsPanel {...props} />);
  return props;
}

describe('TenantLimitsPanel allowance (TC-PLT02-010-J02)', () => {
  it('shows the checks used as the server counted them', () => {
    show();
    expect(screen.getByTestId('allowance-used').textContent).toBe('500 of 1,000 checks used (50%)');
    expect(screen.queryByTestId('allowance-warning')).toBeNull();
    expect(screen.queryByTestId('allowance-exhausted')).toBeNull();
  });
  it('warns from 80 per cent and says when the warning was raised', () => {
    show({ state: { kind: 'ready', features: F, allowance: A({ used: 800, percent: 80, warned: true }) } });
    expect(screen.getByTestId('allowance-warning').textContent).toContain('Eighty per cent');
    expect(screen.getByTestId('allowance-warned')).toBeTruthy();
  });
  it('says the allowance is used up at 100 per cent and over', () => {
    show({ state: { kind: 'ready', features: F, allowance: A({ used: 1200, percent: 120 }) } });
    expect(screen.getByTestId('allowance-exhausted').textContent).toBe('The monthly allowance is used up.');
    expect(screen.queryByTestId('allowance-warning')).toBeNull();
  });
  it('says so when the figures could not be read and still shows the capabilities', () => {
    show({ state: { kind: 'ready', features: F, allowance: null } });
    expect(screen.getByTestId('allowance-missing')).toBeTruthy();
    expect(screen.getByTestId('capabilities-card')).toBeTruthy();
  });
});

describe('TenantLimitsPanel capabilities (TC-PLT02-009-J04)', () => {
  it('shows each capability with its state and saves the ticks', () => {
    const props = show();
    const infrared = screen.getByLabelText('Infrared check') as HTMLInputElement;
    expect(infrared.checked).toBe(false);
    expect((screen.getByLabelText('Standalone live-person check') as HTMLInputElement).checked).toBe(true);
    const save = screen.getByRole('button', { name: 'Save capabilities' }) as HTMLButtonElement;
    expect(save.disabled).toBe(true);
    fireEvent.click(infrared);
    expect(save.disabled).toBe(false);
    fireEvent.click(save);
    expect(props.onSave).toHaveBeenCalledWith({ infrared: true, standalone_liveness: true });
  });
  it('shows the ticks without a save button to a role that may not change', () => {
    show({ canChange: false });
    expect((screen.getByLabelText('Infrared check') as HTMLInputElement).disabled).toBe(true);
    expect(screen.queryByRole('button', { name: 'Save capabilities' })).toBeNull();
    expect(screen.getByTestId('capabilities-view-only')).toBeTruthy();
  });
  it('shows an offboarded tenant as fixed', () => {
    show({ finished: true });
    expect((screen.getByLabelText('Infrared check') as HTMLInputElement).disabled).toBe(true);
    expect(screen.queryByRole('button', { name: 'Save capabilities' })).toBeNull();
  });
  it('shows the saved note, the reason of a refusal and a busy button', () => {
    const a = render(<TenantLimitsPanel state={{ kind: 'ready', features: F, allowance: null }} note={{ kind: 'ok' }} canChange finished={false} onSave={vi.fn()} onRetry={vi.fn()} />);
    expect(screen.getByTestId('capabilities-note').textContent).toBe('The capabilities are saved.');
    a.unmount();
    const b = render(<TenantLimitsPanel state={{ kind: 'ready', features: F, allowance: null }} note={{ kind: 'error', error: 'not_allowed' }} canChange finished={false} onSave={vi.fn()} onRetry={vi.fn()} />);
    expect(screen.getByTestId('capabilities-note').textContent).toContain('may have been offboarded');
    b.unmount();
    render(<TenantLimitsPanel state={{ kind: 'ready', features: F, allowance: null }} note={{ kind: 'busy' }} canChange finished={false} onSave={vi.fn()} onRetry={vi.fn()} />);
    expect(screen.getByRole('button', { name: 'Saving...' })).toBeTruthy();
  });
});

describe('TenantLimitsPanel states (TC-PLT02-009-J05)', () => {
  it('says loading, forbidden, failed with a retry, and nothing when the session ended', () => {
    const a = render(<TenantLimitsPanel state={{ kind: 'loading' }} note={null} canChange finished={false} onSave={vi.fn()} onRetry={vi.fn()} />);
    expect(screen.getByTestId('limits-loading')).toBeTruthy();
    a.unmount();
    const b = render(<TenantLimitsPanel state={{ kind: 'forbidden' }} note={null} canChange finished={false} onSave={vi.fn()} onRetry={vi.fn()} />);
    expect(screen.getByTestId('limits-forbidden')).toBeTruthy();
    b.unmount();
    const onRetry = vi.fn();
    const c = render(<TenantLimitsPanel state={{ kind: 'failed' }} note={null} canChange finished={false} onSave={vi.fn()} onRetry={onRetry} />);
    fireEvent.click(screen.getByRole('button', { name: 'Try again' }));
    expect(onRetry).toHaveBeenCalled();
    c.unmount();
    const d = render(<TenantLimitsPanel state={{ kind: 'session_ended' }} note={null} canChange finished={false} onSave={vi.fn()} onRetry={vi.fn()} />);
    expect(d.container.textContent).toBe('');
  });
});
