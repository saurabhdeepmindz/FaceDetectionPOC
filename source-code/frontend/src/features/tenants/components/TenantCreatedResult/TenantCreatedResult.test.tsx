/**
 * @file     src/features/tenants/components/TenantCreatedResult/TenantCreatedResult.test.tsx
 * @module   Tenant administration
 * @description
 *   Tests of TenantCreatedResult.
 *   In plain words: the success box, the next steps, the not-sent warning with Send again, and plain-text output.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT01-011
 * @subtask  ST-PLT01-011-FE-01
 */
import { fireEvent, render, screen } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

import type { ResendState } from '../../hooks/useResendInvitation';
import type { CreatedTenant } from '../../types/tenant.types';
import { TenantCreatedResult } from './TenantCreatedResult';

const tenant = (over: Partial<CreatedTenant> = {}): CreatedTenant => ({
  id: 'a1b2c3d4-0000-4000-8000-000000000001', display_no: 8, name: 'Deccan Auto', short_code: 'DECAUTO', status: 'active', delivery_type: 'cloud_hosted', region: 'ap-south-1',
  primary_contact: 'S', created_at: '2026-12-07T10:00:00+00:00', limits: { requests_per_minute: 60, monthly_allowance: 300000 }, first_admin: { name: 'S. Kulkarni', email: 's***@deccanauto.example' },
  invitation_sent: true, ...over,
});

function setup(t: CreatedTenant, resend: ResendState = { kind: 'idle' }, busy = false) {
  const onResend = vi.fn();
  const onBackToList = vi.fn();
  render(<TenantCreatedResult tenant={t} resend={resend} resendBusy={busy} onResend={onResend} onBackToList={onBackToList} />);
  return { onResend, onBackToList };
}

describe('TenantCreatedResult', () => {
  it('says what was created and where the invitation went (TC-PLT01-011-J01)', () => {
    setup(tenant());
    const box = screen.getByTestId('tenant-created-box').textContent ?? '';
    expect(box).toContain('Tenant created');
    expect(box).toContain('TEN-008 (Deccan Auto, code DECAUTO)');
    expect(box).toContain('An invitation was sent to s***@deccanauto.example; it is valid for 7 days.');
    expect(screen.queryByTestId('invitation-not-sent')).toBeNull();
  });

  it('lists the next steps with the first done and the second current (TC-PLT01-011-J01)', () => {
    setup(tenant());
    const dots = Array.from(document.querySelectorAll('.tl .dot'));
    expect(dots.map((d) => d.className)).toEqual(['dot done', 'dot done', 'dot ']);
    expect(screen.getByText('Cloud-hosted \u00b7 India (Mumbai)')).toBeTruthy();
  });

  it('shows the warning and Send again when the invitation was not sent (TC-PLT01-011-E01)', () => {
    const { onResend } = setup(tenant({ invitation_sent: false }));
    expect(screen.getByTestId('invitation-not-sent').textContent).toContain('Invitation not sent');
    expect(screen.getByTestId('tenant-created-box').textContent).not.toContain('An invitation was sent');
    fireEvent.click(screen.getByRole('button', { name: 'Send again' }));
    expect(onResend).toHaveBeenCalledTimes(1);
  });

  it('turns to the sent text once Send again worked (TC-PLT01-011-J02)', () => {
    setup(tenant({ invitation_sent: false }), { kind: 'sent' });
    expect(screen.queryByTestId('invitation-not-sent')).toBeNull();
    expect(screen.getByTestId('resend-note').textContent).toBe('The invitation was sent again.');
    expect(screen.getByTestId('tenant-created-box').textContent).toContain('An invitation was sent to');
  });

  it('says plainly when it failed or the administrator already accepted (TC-PLT01-011-E02)', () => {
    const { unmount } = render(<TenantCreatedResult tenant={tenant({ invitation_sent: false })} resend={{ kind: 'failed' }} resendBusy={false} onResend={vi.fn()} onBackToList={vi.fn()} />);
    expect(screen.getByTestId('resend-note').textContent).toBe('The invitation could not be sent. Try again later.');
    unmount();
    render(<TenantCreatedResult tenant={tenant({ invitation_sent: false })} resend={{ kind: 'already_accepted' }} resendBusy={false} onResend={vi.fn()} onBackToList={vi.fn()} />);
    expect(screen.getByTestId('resend-note').textContent).toBe('The administrator has already accepted the invitation.');
  });

  it('switches Send again off while a request runs (TC-PLT01-011-E02)', () => {
    setup(tenant({ invitation_sent: false }), { kind: 'idle' }, true);
    expect((screen.getByRole('button', { name: 'Send again' }) as HTMLButtonElement).disabled).toBe(true);
  });

  it('shows names as text and leaves with Back to Tenant List (TC-PLT01-011-S01)', () => {
    const { onBackToList } = setup(tenant({ name: '<img src=x onerror=alert(1)>', first_admin: { name: 'x', email: '<b>a</b>@x.example' } }));
    expect(document.querySelector('img')).toBeNull();
    expect(document.querySelector('[data-testid="tenant-created-box"] b b')).toBeNull();
    fireEvent.click(screen.getByRole('button', { name: 'Back to Tenant List' }));
    expect(onBackToList).toHaveBeenCalledTimes(1);
  });
});
