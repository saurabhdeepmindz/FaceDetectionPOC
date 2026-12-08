/**
 * @file     src/features/tenants/components/TenantListPage/TenantListPage.test.tsx
 * @module   Tenant administration
 * @description
 *   Tests of TenantListPage.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT01-007
 * @subtask  ST-PLT01-007-FE-16
 */
import { fireEvent, render, screen } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

import { TenantListPage } from './TenantListPage';
import type { TenantListPageProps } from './TenantListPage';

const ITEM = { id: 'aaaaaaaa-1111-4111-8111-111111111111', display_no: 7, name: 'Acme Corp', short_code: 'ACME', status: 'active', delivery_type: 'cloud_hosted', region: 'ap-south-1', primary_contact: 'x@acme.example', created_at: '2026-12-01T00:00:00Z' };
const props = (over: Partial<TenantListPageProps> = {}): TenantListPageProps => ({
  state: { kind: 'ready', items: [ITEM as never], total: 1 }, search: '', status: '', offset: 0, canCreate: true,
  onSearch: vi.fn(), onStatus: vi.fn(), onPage: vi.fn(), onClear: vi.fn(), onRetry: vi.fn(), onCreate: vi.fn(), ...over,
});

describe('TenantListPage', () => {
  it('shows the row with its code, delivery and status (TC-PLT01-007-J12)', () => {
    render(<TenantListPage {...props()} />);
    const row = screen.getByTestId('tenant-row');
    expect(row.textContent).toContain('Acme Corp');
    expect(row.textContent).toContain('TEN-007');
    expect(row.textContent).toContain('Cloud-hosted');
    expect(row.textContent).toContain('Active');
    expect(screen.getByTestId('total').textContent).toBe('1 tenant');
  });

  it('a super administrator gets Create tenant; support gets the view-only note (TC-PLT01-007-J13)', () => {
    const create = vi.fn();
    const a = render(<TenantListPage {...props({ onCreate: create })} />);
    fireEvent.click(screen.getByTestId('create-tenant'));
    expect(create).toHaveBeenCalled();
    expect(screen.queryByTestId('view-only')).toBeNull();
    a.unmount();
    render(<TenantListPage {...props({ canCreate: false })} />);
    expect(screen.queryByTestId('create-tenant')).toBeNull();
    expect(screen.getByTestId('view-only')).toBeTruthy();
  });

  it('search, status and paging call back (TC-PLT01-007-J14)', () => {
    const p = props({ state: { kind: 'ready', items: [ITEM as never], total: 60 }, offset: 25 });
    render(<TenantListPage {...p} />);
    fireEvent.change(screen.getByLabelText('Search tenants'), { target: { value: 'ac' } });
    expect(p.onSearch).toHaveBeenCalledWith('ac');
    fireEvent.change(screen.getByLabelText('Status'), { target: { value: 'suspended' } });
    expect(p.onStatus).toHaveBeenCalledWith('suspended');
    fireEvent.click(screen.getByRole('button', { name: 'Next' }));
    expect(p.onPage).toHaveBeenCalledWith(50);
    fireEvent.click(screen.getByRole('button', { name: 'Previous' }));
    expect(p.onPage).toHaveBeenCalledWith(0);
  });

  it('an empty answer under a filter shows the empty card with Clear filter (TC-PLT01-007-E12)', () => {
    const p = props({ state: { kind: 'ready', items: [], total: 0 }, search: 'zz' });
    render(<TenantListPage {...p} />);
    expect(screen.getByTestId('empty').textContent).toContain('No tenants found');
    fireEvent.click(screen.getByRole('button', { name: 'Clear filter' }));
    expect(p.onClear).toHaveBeenCalled();
  });

  it('shows loading, forbidden and failed with a retry (TC-PLT01-007-E13)', () => {
    const a = render(<TenantListPage {...props({ state: { kind: 'loading' } })} />);
    expect(screen.getByTestId('loading')).toBeTruthy();
    a.unmount();
    const b = render(<TenantListPage {...props({ state: { kind: 'forbidden' } })} />);
    expect(screen.getByTestId('forbidden')).toBeTruthy();
    b.unmount();
    const p = props({ state: { kind: 'failed' } });
    render(<TenantListPage {...p} />);
    fireEvent.click(screen.getByRole('button', { name: 'Try again' }));
    expect(p.onRetry).toHaveBeenCalled();
  });

  it('shows a name as text, never as markup (TC-PLT01-007-E14)', () => {
    render(<TenantListPage {...props({ state: { kind: 'ready', items: [{ ...ITEM, name: '<img src=x onerror=alert(1)>' } as never], total: 1 } })} />);
    expect(document.querySelector('img')).toBeNull();
  });

  it('the name opens the tenant when the page can open one (TC-PLT01-004-J21)', () => {
    const onOpen = vi.fn();
    render(<TenantListPage {...props({ onOpen })} />);
    fireEvent.click(screen.getByRole('button', { name: 'Acme Corp' }));
    expect(onOpen).toHaveBeenCalledWith(ITEM.id);
  });
});
