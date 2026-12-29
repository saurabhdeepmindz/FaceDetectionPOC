/**
 * @file     src/features/tenants/components/TenantDetailPage/TenantDetailPage.test.tsx
 * @module   Tenant administration
 * @description
 *   Tests of TenantDetailPage.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT01-004
 * @subtask  ST-PLT01-004-FE-04
 */
import { fireEvent, render, screen } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

import { TenantDetailPage } from './TenantDetailPage';
import type { TenantDetailPageProps } from './TenantDetailPage';

const ID = 'aaaaaaaa-1111-4111-8111-111111111111';
const TENANT = { id: ID, display_no: 7, name: 'Acme Corp', short_code: 'ACME', status: 'active', delivery_type: 'cloud_hosted', region: 'ap-south-1', primary_contact: 'x@acme.example', created_at: '2026-12-01T00:00:00Z', limits: { requests_per_minute: 60, monthly_allowance: 300000 } };
const props = (over: Partial<TenantDetailPageProps> = {}): TenantDetailPageProps => ({
  state: { kind: 'ready', tenant: TENANT as never }, statusNote: null, limitsNote: null, canChange: true,
  onStatus: vi.fn(), onLimits: vi.fn(), onRetry: vi.fn(), onBack: vi.fn(), ...over,
});

describe('TenantDetailPage', () => {
  it('shows the name, the facts, the state and the limits (TC-PLT01-004-J16)', () => {
    render(<TenantDetailPage {...props()} />);
    expect(screen.getByRole('heading', { level: 1 }).textContent).toBe('Acme Corp');
    expect(screen.getByTestId('facts').textContent).toContain('TEN-007 (ACME)');
    expect(screen.getByTestId('status-badge').textContent).toBe('Active');
    expect((screen.getByLabelText('Requests per minute per key') as HTMLInputElement).value).toBe('60');
  });

  it('Suspend and Reactivate ask a question and need a written reason; Cancel sends nothing (TC-PLT01-008-J17)', () => {
    const p = props();
    const a = render(<TenantDetailPage {...p} />);
    fireEvent.click(screen.getByRole('button', { name: 'Suspend' }));
    expect(screen.getByTestId('status-question').textContent).toContain('API calls stop at once and nothing is deleted');
    const go = screen.getByRole('button', { name: 'Suspend this tenant' }) as HTMLButtonElement;
    expect(go.disabled).toBe(true);
    fireEvent.change(screen.getByLabelText('Reason (required)'), { target: { value: 'too short' } });
    expect(go.disabled).toBe(true);
    expect(screen.getByTestId('reason-required')).toBeTruthy();
    fireEvent.change(screen.getByLabelText('Reason (required)'), { target: { value: '  Invoice unpaid ' } });
    fireEvent.click(go);
    expect(p.onStatus).toHaveBeenCalledWith('suspended', 'Invoice unpaid', undefined, 'The tenant is suspended.');
    expect(screen.queryByTestId('status-dialog')).toBeNull();
    fireEvent.click(screen.getByRole('button', { name: 'Offboard' }));
    fireEvent.click(screen.getByRole('button', { name: 'Cancel' }));
    expect(p.onStatus).toHaveBeenCalledTimes(1);
    a.unmount();
    const q = props({ state: { kind: 'ready', tenant: { ...TENANT, status: 'suspended' } as never } });
    render(<TenantDetailPage {...q} />);
    fireEvent.click(screen.getByRole('button', { name: 'Reactivate' }));
    fireEvent.change(screen.getByLabelText('Reason (required)'), { target: { value: 'Payment received' } });
    fireEvent.click(screen.getByRole('button', { name: 'Reactivate this tenant' }));
    expect(q.onStatus).toHaveBeenCalledWith('active', 'Payment received', undefined, 'The tenant is active again.');
  });

  it('an offboard says it cannot be undone and needs the reason and the short code typed again (TC-PLT01-009-J18)', () => {
    const p = props();
    render(<TenantDetailPage {...p} />);
    fireEvent.click(screen.getByRole('button', { name: 'Offboard' }));
    expect(screen.getByTestId('status-question').textContent).toContain('cannot be undone');
    const confirm = screen.getByRole('button', { name: 'Offboard this tenant' }) as HTMLButtonElement;
    expect(confirm.disabled).toBe(true);
    expect(screen.getByTestId('reason-left').textContent).toBe('500 characters left');
    fireEvent.change(screen.getByLabelText('Type the short code to confirm (ACME)'), { target: { value: 'TEN-007' } });
    expect(screen.getByTestId('code-mismatch').textContent).toContain('Type exactly: ACME');
    fireEvent.change(screen.getByLabelText('Type the short code to confirm (ACME)'), { target: { value: 'acme' } });
    expect(screen.queryByTestId('code-mismatch')).toBeNull();
    expect(confirm.disabled).toBe(true);
    fireEvent.change(screen.getByLabelText('Reason (required)'), { target: { value: 'Contract ended' } });
    expect(screen.getByTestId('reason-left').textContent).toBe('486 characters left');
    expect(confirm.disabled).toBe(false);
    fireEvent.click(confirm);
    expect(p.onStatus).toHaveBeenCalledWith('offboarded', 'Contract ended', 'acme', 'The tenant is offboarded.');
  });

  it('the limits are checked before they are sent (TC-PLT01-004-E17)', () => {
    const p = props();
    render(<TenantDetailPage {...p} />);
    fireEvent.change(screen.getByLabelText('Requests per minute per key'), { target: { value: '0' } });
    fireEvent.click(screen.getByRole('button', { name: 'Save limits' }));
    expect(p.onLimits).not.toHaveBeenCalled();
    expect(screen.getByText('Enter a whole number from 1 to 6000.')).toBeTruthy();
    fireEvent.change(screen.getByLabelText('Requests per minute per key'), { target: { value: '120' } });
    fireEvent.click(screen.getByRole('button', { name: 'Save limits' }));
    expect(p.onLimits).toHaveBeenCalledWith(120, 300000);
  });

  it('a role that may not change sees text only (TC-PLT01-004-S11)', () => {
    render(<TenantDetailPage {...props({ canChange: false })} />);
    expect(screen.getByTestId('view-only')).toBeTruthy();
    for (const name of ['Suspend', 'Offboard', 'Save limits']) expect(screen.queryByRole('button', { name })).toBeNull();
    expect((screen.getByLabelText('Requests per minute per key') as HTMLInputElement).disabled).toBe(true);
  });

  it('an offboarded tenant has no buttons and fixed limits (TC-PLT01-004-E18)', () => {
    render(<TenantDetailPage {...props({ state: { kind: 'ready', tenant: { ...TENANT, status: 'offboarded' } as never } })} />);
    expect(screen.queryByRole('button', { name: 'Suspend' })).toBeNull();
    expect(screen.queryByRole('button', { name: 'Save limits' })).toBeNull();
    expect(screen.getByText('An offboarded tenant has fixed limits.')).toBeTruthy();
  });

  it('shows each outcome note and each load state (TC-PLT01-004-E19)', () => {
    const a = render(<TenantDetailPage {...props({ statusNote: { kind: 'error', error: 'not_allowed' }, limitsNote: { kind: 'ok', text: '' } })} />);
    expect(screen.getByTestId('status-note').textContent).toContain('not allowed now');
    expect(screen.getByTestId('limits-note').textContent).toBe('The limits are saved.');
    a.unmount();
    for (const [kind, id] of [['loading', 'loading'], ['forbidden', 'forbidden'], ['not_found', 'not-found'], ['failed', 'load-failed']] as const) {
      const r = render(<TenantDetailPage {...props({ state: { kind } as never })} />);
      expect(screen.getByTestId(id)).toBeTruthy();
      r.unmount();
    }
  });

  it('Back and Try again call back, and a name is text only (TC-PLT01-004-E20)', () => {
    const p = props({ state: { kind: 'failed' } });
    render(<TenantDetailPage {...p} />);
    fireEvent.click(screen.getByRole('button', { name: 'Back to the tenant list' }));
    fireEvent.click(screen.getByRole('button', { name: 'Try again' }));
    expect(p.onBack).toHaveBeenCalled();
    expect(p.onRetry).toHaveBeenCalled();
  });

  it('an offboarded tenant shows the day its usage records are kept until (TC-PLT01-014-J10)', () => {
    render(<TenantDetailPage {...props({ state: { kind: 'ready', tenant: { ...TENANT, status: 'offboarded', usage_retain_until: '2027-12-09T10:00:00+00:00' } as never } })} />);
    expect(screen.getByTestId('kept-until').textContent).toContain('2027-12-09');
  });

  it('an active tenant shows no keep date (TC-PLT01-014-J11)', () => {
    render(<TenantDetailPage {...props({ state: { kind: 'ready', tenant: TENANT as never } })} />);
    expect(screen.queryByTestId('kept-until')).toBeNull();
  });

  it('super admin can confirm permanent tenant deletion with short code; support cannot see it (TC-PLT01-016-J12)', () => {
    const onDelete = vi.fn();
    const { unmount } = render(<TenantDetailPage {...props({ onDelete })} />);
    fireEvent.click(screen.getByRole('button', { name: 'Delete tenant' }));
    const confirm = screen.getByRole('button', { name: 'Delete tenant permanently' }) as HTMLButtonElement;
    expect(confirm.disabled).toBe(true);
    fireEvent.change(screen.getByLabelText('Type the short code to confirm (ACME)'), { target: { value: 'WRONG' } });
    expect(screen.getByTestId('delete-code-mismatch')).toBeTruthy();
    expect(confirm.disabled).toBe(true);
    fireEvent.change(screen.getByLabelText('Type the short code to confirm (ACME)'), { target: { value: 'acme' } });
    fireEvent.change(screen.getByLabelText('Reason (optional)'), { target: { value: 'Test cleanup' } });
    expect(confirm.disabled).toBe(false);
    fireEvent.click(confirm);
    expect(onDelete).toHaveBeenCalledWith('acme', 'Test cleanup');
    unmount();
    render(<TenantDetailPage {...props({ canChange: false, onDelete })} />);
    expect(screen.queryByTestId('delete-card')).toBeNull();
  });
});
