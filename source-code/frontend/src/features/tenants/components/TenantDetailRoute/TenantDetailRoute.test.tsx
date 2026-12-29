/**
 * @file     src/features/tenants/components/TenantDetailRoute/TenantDetailRoute.test.tsx
 * @module   Tenant administration
 * @description
 *   Tests of TenantDetailRoute.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT01-004
 * @subtask  ST-PLT01-004-FE-05
 */
import { act, fireEvent, render, screen, waitFor } from '@testing-library/react';
import { afterEach, describe, expect, it, vi } from 'vitest';

import { sessionStore } from '../../../../store/sessionStore';
import { TenantDetailRoute } from './TenantDetailRoute';

const ID = 'aaaaaaaa-1111-4111-8111-111111111111';
const TENANT = { id: ID, display_no: 7, name: 'Acme Corp', short_code: 'ACME', status: 'active', delivery_type: 'cloud_hosted', region: 'ap-south-1', primary_contact: 'x@acme.example', created_at: '2026-12-01T00:00:00Z', limits: { requests_per_minute: 60, monthly_allowance: 300000 } };
const svc = (over: Record<string, unknown> = {}) => ({ getTenant: vi.fn(async () => ({ kind: 'ok' as const, tenant: TENANT as never })), changeStatus: vi.fn(async () => ({ kind: 'ok' as const, tenant: { ...TENANT, status: 'suspended' } as never })), setLimits: vi.fn(), ...over }) as never;

describe('TenantDetailRoute', () => {
  afterEach(() => sessionStore.clear());

  it('a super administrator suspends the tenant and sees the new state (TC-PLT01-004-J19)', async () => {
    act(() => sessionStore.set({ role: 'platform_super_admin' }));
    const service = svc();
    render(<TenantDetailRoute tenantId={ID} onBack={vi.fn()} onSessionEnded={vi.fn()} service={service} />);
    await waitFor(() => expect(screen.getByTestId('state-card')).toBeTruthy());
    fireEvent.click(screen.getByRole('button', { name: 'Suspend' }));
    fireEvent.change(screen.getByLabelText('Reason (required)'), { target: { value: 'Invoice unpaid' } });
    fireEvent.click(screen.getByRole('button', { name: 'Suspend this tenant' }));
    await waitFor(() => expect(screen.getByTestId('status-badge').textContent).toBe('Suspended'));
    expect((service as unknown as { changeStatus: unknown }).changeStatus).toHaveBeenCalledWith(ID, 'suspended', 'Invoice unpaid', undefined);
  });

  it('support sees the page without any change button (TC-PLT01-004-S12)', async () => {
    act(() => sessionStore.set({ role: 'platform_support' }));
    render(<TenantDetailRoute tenantId={ID} onBack={vi.fn()} onSessionEnded={vi.fn()} service={svc()} />);
    await waitFor(() => expect(screen.getByTestId('view-only')).toBeTruthy());
    expect(screen.queryByRole('button', { name: 'Suspend' })).toBeNull();
  });

  it('an ended session is reported (TC-PLT01-004-E21)', async () => {
    const ended = vi.fn();
    render(<TenantDetailRoute tenantId={ID} onBack={vi.fn()} onSessionEnded={ended} service={svc({ getTenant: vi.fn(async () => ({ kind: 'session_ended' })) })} />);
    await waitFor(() => expect(ended).toHaveBeenCalled());
  });

  const FEATURES = { infrared: false, standalone_liveness: false };
  const ALLOWANCE = { month: '2026-12-01', monthly_allowance: 1000, used: 850, percent: 85, warned: true };
  const limitsSvc = (over: Record<string, unknown> = {}) => ({ getFeatures: vi.fn(async () => ({ kind: 'ok' as const, features: FEATURES })), getAllowance: vi.fn(async () => ({ kind: 'ok' as const, allowance: ALLOWANCE })), setFeatures: vi.fn(async () => ({ kind: 'ok' as const, features: { ...FEATURES, infrared: true } })), ...over }) as never;

  it('a super administrator sees the allowance and switches a capability on (TC-PLT02-009-J20)', async () => {
    act(() => sessionStore.set({ role: 'platform_super_admin' }));
    const limits = limitsSvc();
    render(<TenantDetailRoute tenantId={ID} onBack={vi.fn()} onSessionEnded={vi.fn()} service={svc()} limitsService={limits} />);
    await waitFor(() => expect(screen.getByTestId('allowance-warning')).toBeTruthy());
    expect(screen.getByTestId('allowance-used').textContent).toContain('850 of 1,000');
    fireEvent.click(screen.getByLabelText('Infrared check'));
    fireEvent.click(screen.getByRole('button', { name: 'Save capabilities' }));
    await waitFor(() => expect(screen.getByTestId('capabilities-note').textContent).toBe('The capabilities are saved.'));
    expect((limits as unknown as { setFeatures: { mock: { calls: unknown[][] } } }).setFeatures.mock.calls[0]).toEqual([ID, { infrared: true, standalone_liveness: false }]);
  });

  it('support reads the capabilities and cannot change them (TC-PLT02-009-S20)', async () => {
    act(() => sessionStore.set({ role: 'platform_support' }));
    render(<TenantDetailRoute tenantId={ID} onBack={vi.fn()} onSessionEnded={vi.fn()} service={svc()} limitsService={limitsSvc()} />);
    await waitFor(() => expect(screen.getByTestId('capabilities-view-only')).toBeTruthy());
    expect(screen.queryByRole('button', { name: 'Save capabilities' })).toBeNull();
  });

  it('an ended session of the limits calls is reported (TC-PLT02-009-E20)', async () => {
    const ended = vi.fn();
    render(<TenantDetailRoute tenantId={ID} onBack={vi.fn()} onSessionEnded={ended} service={svc()} limitsService={limitsSvc({ getFeatures: vi.fn(async () => ({ kind: 'session_ended' })) })} />);
    await waitFor(() => expect(ended).toHaveBeenCalled());
  });

  it('a failed read of the capabilities does not hide the rest of the page (TC-PLT02-009-E21)', async () => {
    render(<TenantDetailRoute tenantId={ID} onBack={vi.fn()} onSessionEnded={vi.fn()} service={svc()} limitsService={limitsSvc({ getFeatures: vi.fn(async () => ({ kind: 'failed' })) })} />);
    await waitFor(() => expect(screen.getByTestId('limits-failed')).toBeTruthy());
    expect(screen.getByTestId('limits-card')).toBeTruthy();
  });

  it('a super administrator deletes a tenant and returns to the tenant list (TC-PLT01-016-J13)', async () => {
    act(() => sessionStore.set({ role: 'platform_super_admin' }));
    const onBack = vi.fn();
    const deleteTenant = vi.fn(async () => ({ kind: 'ok' as const }));
    render(<TenantDetailRoute tenantId={ID} onBack={onBack} onSessionEnded={vi.fn()} service={svc({ deleteTenant })} />);
    await waitFor(() => expect(screen.getByTestId('delete-card')).toBeTruthy());
    fireEvent.click(screen.getByRole('button', { name: 'Delete tenant' }));
    fireEvent.change(screen.getByLabelText('Type the short code to confirm (ACME)'), { target: { value: 'ACME' } });
    fireEvent.click(screen.getByRole('button', { name: 'Delete tenant permanently' }));
    await waitFor(() => expect(onBack).toHaveBeenCalled());
    expect(deleteTenant).toHaveBeenCalledWith(ID, 'ACME', undefined);
  });
});
