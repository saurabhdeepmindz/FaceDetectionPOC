/**
 * @file     src/features/tenants/components/TenantKeepPanel/TenantKeepPanel.test.tsx
 * @module   Tenant administration
 * @description
 *   Tests of the keep-period card.
 *   In plain words: the months are shown; a Super Administrator can save a number from 1 to 120 and nothing else; any other role sees the figure with no button.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT01-014
 * @subtask  ST-PLT01-014-FE-02
 * @contract C-PLT01-14
 * @owasp    A01
 */
import { fireEvent, render, screen } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

import { TenantKeepPanel } from './TenantKeepPanel';
import type { TenantKeepPanelProps } from './TenantKeepPanel';

function show(over: Partial<TenantKeepPanelProps> = {}) {
  const props: TenantKeepPanelProps = { months: 12, canChange: true, note: null, onSave: vi.fn(), ...over };
  render(<TenantKeepPanel {...props} />);
  return props;
}

describe('TenantKeepPanel (TC-PLT01-014-F22)', () => {
  it('shows the months and saves a valid number', () => {
    const p = show();
    const box = screen.getByLabelText('Months to keep (1 to 120)') as HTMLInputElement;
    expect(box.value).toBe('12');
    fireEvent.change(box, { target: { value: '24' } });
    fireEvent.click(screen.getByRole('button', { name: 'Save keep period' }));
    expect(p.onSave).toHaveBeenCalledWith(24);
  });

  it('refuses 0, 121, a decimal and an empty box without sending', () => {
    const p = show();
    const box = screen.getByLabelText('Months to keep (1 to 120)');
    for (const bad of ['0', '121', '1.5', '']) {
      fireEvent.change(box, { target: { value: bad } });
      fireEvent.click(screen.getByRole('button', { name: 'Save keep period' }));
      expect(screen.getByText('Enter a whole number from 1 to 120.')).toBeTruthy();
    }
    expect(p.onSave).not.toHaveBeenCalled();
  });

  it('shows the figure and no button to a role that may not change it', () => {
    show({ canChange: false });
    expect((screen.getByLabelText('Months to keep (1 to 120)') as HTMLInputElement).disabled).toBe(true);
    expect(screen.queryByRole('button')).toBeNull();
  });

  it('says saved, or the refusal in words', () => {
    const { unmount } = render(<TenantKeepPanel months={12} canChange note={{ kind: 'ok' }} onSave={vi.fn()} />);
    expect(screen.getByTestId('keep-note').textContent).toBe('The keep period is saved.');
    unmount();
    render(<TenantKeepPanel months={12} canChange note={{ kind: 'error', error: 'forbidden' }} onSave={vi.fn()} />);
    expect(screen.getByTestId('keep-note').textContent).toBe('Only the Platform Super Administrator can change this.');
  });
});
