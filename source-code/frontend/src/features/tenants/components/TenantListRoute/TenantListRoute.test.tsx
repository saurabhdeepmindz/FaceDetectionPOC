/**
 * @file     src/features/tenants/components/TenantListRoute/TenantListRoute.test.tsx
 * @module   Tenant administration
 * @description
 *   Tests of TenantListRoute.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT01-007
 * @subtask  ST-PLT01-007-FE-17
 */
import { act, fireEvent, render, screen, waitFor } from '@testing-library/react';
import { afterEach, describe, expect, it, vi } from 'vitest';

import { sessionStore } from '../../../../store/sessionStore';
import { TenantListRoute } from './TenantListRoute';

const ITEM = { id: 'aaaaaaaa-1111-4111-8111-111111111111', display_no: 7, name: 'Acme Corp', short_code: 'ACME', status: 'active', delivery_type: 'cloud_hosted', region: 'ap-south-1', primary_contact: 'x@acme.example', created_at: '2026-12-01T00:00:00Z' };
const ok = () => ({ listTenants: vi.fn(async () => ({ kind: 'ok' as const, page: { items: [ITEM as never], total: 1 } })) });

describe('TenantListRoute', () => {
  afterEach(() => sessionStore.clear());

  it('lists the tenants and opens Create for a super administrator (TC-PLT01-007-J15)', async () => {
    act(() => sessionStore.set({ role: 'platform_super_admin' }));
    const onCreate = vi.fn();
    render(<TenantListRoute onCreate={onCreate} onSessionEnded={vi.fn()} service={ok()} />);
    await waitFor(() => expect(screen.getByTestId('tenant-row')).toBeTruthy());
    fireEvent.click(screen.getByTestId('create-tenant'));
    expect(onCreate).toHaveBeenCalled();
  });

  it('shows no Create button to support (TC-PLT01-007-J16)', async () => {
    act(() => sessionStore.set({ role: 'platform_support' }));
    render(<TenantListRoute onCreate={vi.fn()} onSessionEnded={vi.fn()} service={ok()} />);
    await waitFor(() => expect(screen.getByTestId('tenant-row')).toBeTruthy());
    expect(screen.queryByTestId('create-tenant')).toBeNull();
  });

  it('an ended session is reported (TC-PLT01-007-E15)', async () => {
    const ended = vi.fn();
    render(<TenantListRoute onCreate={vi.fn()} onSessionEnded={ended} service={{ listTenants: vi.fn(async () => ({ kind: 'session_ended' as const })) }} />);
    await waitFor(() => expect(ended).toHaveBeenCalled());
  });
});
