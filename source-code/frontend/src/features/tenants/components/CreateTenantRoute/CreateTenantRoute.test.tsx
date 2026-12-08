/**
 * @file     src/features/tenants/components/CreateTenantRoute/CreateTenantRoute.test.tsx
 * @module   Tenant administration
 * @description
 *   Tests of CreateTenantRoute.
 *   In plain words: the form for the Super Administrator and an unknown role, a sentence for other known roles, the result page after a create.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT01-010
 * @subtask  ST-PLT01-010-FE-02
 */
import { act, fireEvent, render, screen, waitFor } from '@testing-library/react';
import { afterEach, describe, expect, it, vi } from 'vitest';

import { sessionStore } from '../../../../store/sessionStore';
import type { CreatedTenant } from '../../types/tenant.types';
import { CreateTenantRoute } from './CreateTenantRoute';

const created: CreatedTenant = {
  id: 'a1b2c3d4-0000-4000-8000-000000000001', display_no: null, name: 'Alpha', short_code: 'ALPHA', status: 'active', delivery_type: 'cloud_hosted', region: 'ap-south-1', primary_contact: 'R',
  created_at: '2026-12-07T10:00:00+00:00', limits: { requests_per_minute: 60, monthly_allowance: 300000 }, first_admin: { name: 'Asha', email: 'a***@example.com' }, invitation_sent: false,
};
const fill = () => {
  const type = (l: RegExp, v: string) => fireEvent.change(screen.getByLabelText(l), { target: { value: v } });
  type(/Company name/, 'Alpha');
  type(/Short code/, 'ALPHA');
  type(/Primary contact/, 'R');
  type(/First administrator, name/, 'Asha');
  type(/First administrator, e-mail/, 'asha@example.com');
};
const notReached = async () => ({ status: 0, body: undefined });
const props = () => ({ onCancel: vi.fn(), onBackToList: vi.fn(), onSessionEnded: vi.fn(), whoAmI: notReached });
const ready = () => screen.findByTestId('create-tenant');

afterEach(() => sessionStore.clear());

describe('CreateTenantRoute', () => {
  it('shows the form to the Super Administrator and to a role that could not be learnt (TC-PLT01-010-J06)', async () => {
    sessionStore.set({ role: 'platform_super_admin' });
    const { unmount } = render(<CreateTenantRoute {...props()} />);
    expect(screen.getByTestId('create-tenant')).toBeTruthy();
    unmount();
    sessionStore.clear();
    render(<CreateTenantRoute {...props()} />);
    expect(await ready()).toBeTruthy();
  });

  it('asks the server for the role after a reload and shows nothing until it answers (CD-15)', async () => {
    let answer: (a: { status: number; body: unknown }) => void = () => undefined;
    const whoAmI = vi.fn(() => new Promise<{ status: number; body: unknown }>((resolve) => { answer = resolve; }));
    render(<CreateTenantRoute {...props()} whoAmI={whoAmI} />);
    expect(screen.queryByTestId('create-tenant')).toBeNull();
    expect(screen.queryByTestId('create-tenant-view-only')).toBeNull();
    await act(async () => answer({ status: 200, body: { role: 'tenant_viewer' } }));
    expect(screen.getByTestId('create-tenant-view-only')).toBeTruthy();
    expect(screen.queryByTestId('create-tenant')).toBeNull();
    expect(whoAmI).toHaveBeenCalledTimes(1);
  });

  it('shows the form once the lookup says Super Administrator (CD-15)', async () => {
    render(<CreateTenantRoute {...props()} whoAmI={async () => ({ status: 200, body: { role: 'platform_super_admin' } })} />);
    expect(await ready()).toBeTruthy();
  });

  it('goes to the Session ended page when the lookup says there is no session (CD-15)', async () => {
    const p = props();
    render(<CreateTenantRoute {...p} whoAmI={async () => ({ status: 401, body: undefined })} />);
    await waitFor(() => expect(p.onSessionEnded).toHaveBeenCalled());
    expect(screen.queryByTestId('create-tenant')).toBeNull();
  });

  it('shows a sentence and no form to Support, a tenant administrator and a viewer (TC-PLT01-010-E06)', () => {
    for (const role of ['platform_support', 'tenant_admin', 'tenant_viewer'] as const) {
      sessionStore.set({ role });
      const { unmount } = render(<CreateTenantRoute {...props()} />);
      expect(screen.queryByTestId('create-tenant')).toBeNull();
      expect(screen.queryByRole('form')).toBeNull();
      expect(screen.getByTestId('create-tenant-view-only').textContent).toContain('Only the Platform Super Administrator');
      unmount();
    }
  });

  it('shows the result page after a create and sends the invitation again on request (TC-PLT01-010-J06)', async () => {
    const createTenant = vi.fn(async () => ({ kind: 'created' as const, tenant: created }));
    const resendInvitation = vi.fn(async () => ({ kind: 'sent' as const }));
    render(<CreateTenantRoute {...props()} service={{ createTenant, resendInvitation }} />);
    await ready();
    fill();
    fireEvent.click(screen.getByRole('button', { name: 'Create tenant' }));
    await waitFor(() => expect(screen.getByTestId('tenant-created')).toBeTruthy());
    expect(screen.getByTestId('invitation-not-sent')).toBeTruthy();
    fireEvent.click(screen.getByRole('button', { name: 'Send again' }));
    await waitFor(() => expect(screen.getByTestId('resend-note').textContent).toBe('The invitation was sent again.'));
    expect(resendInvitation).toHaveBeenCalledWith(created.id);
  });

  it('goes to the Session ended page when the session ended (TC-PLT01-010-E06)', async () => {
    const p = props();
    const createTenant = vi.fn(async () => ({ kind: 'session_ended' as const }));
    render(<CreateTenantRoute {...p} service={{ createTenant, resendInvitation: vi.fn() }} />);
    await ready();
    fill();
    await act(async () => {
      fireEvent.click(screen.getByRole('button', { name: 'Create tenant' }));
    });
    await waitFor(() => expect(p.onSessionEnded).toHaveBeenCalled());
  });

  it('leaves on Cancel and on Back to Tenant List (TC-PLT01-010-J06)', async () => {
    const p = props();
    render(<CreateTenantRoute {...p} service={{ createTenant: vi.fn(async () => ({ kind: 'created' as const, tenant: { ...created, invitation_sent: true } })), resendInvitation: vi.fn() }} />);
    await ready();
    fireEvent.click(screen.getByRole('button', { name: 'Cancel' }));
    expect(p.onCancel).toHaveBeenCalledTimes(1);
    fill();
    fireEvent.click(screen.getByRole('button', { name: 'Create tenant' }));
    await waitFor(() => screen.getByTestId('tenant-created'));
    fireEvent.click(screen.getByRole('button', { name: 'Back to Tenant List' }));
    expect(p.onBackToList).toHaveBeenCalledTimes(1);
  });
});
