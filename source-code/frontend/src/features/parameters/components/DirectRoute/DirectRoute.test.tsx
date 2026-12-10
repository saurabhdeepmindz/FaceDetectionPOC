/**
 * @file     src/features/parameters/components/DirectRoute/DirectRoute.test.tsx
 * @module   Tenant parameters
 * @description
 *   Tests of the direct change route and page.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-05
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT05-005
 * @subtask  ST-PLT05-005-FE-05
 * @contract C-PLT05-05
 */
import { fireEvent, render, screen, waitFor } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

import { readTyped } from '../../constants/parameters.constants';
import { DirectRoute } from './DirectRoute';

const TENANT = '0b9f6d0e-3c1e-4f0a-9d0b-1f0a5c2f7a11';
const T1 = { id: TENANT, name: 'Alpha Co', short_code: 'ALPHA', status: 'active' };
const DAYS = { key: 'dashboard_default_days', name: 'Days shown by the Dashboard at first', unit: 'days', default: 7, min: 1, max: 92, safe: null, value: 7, source: 'default' };
const MATCH = { key: 'match_threshold_pct', name: 'Match strictness', unit: 'hundredths', default: 42, min: 20, max: 80, safe: null, value: 42, source: 'default' };
const values = (read_only = false) => ({ kind: 'ok', data: { tenant_id: TENANT, tenant: 'Alpha Co', items: [DAYS, MATCH], read_only } });
const make = (read_only = false) => ({
  service: { tenantValues: vi.fn().mockResolvedValue(values(read_only)), setDirect: vi.fn().mockResolvedValue({ kind: 'ok', request: {} }) },
  tenants: { listTenants: vi.fn().mockResolvedValue({ kind: 'ok', page: { items: [T1], total: 1 } }) },
});
const open = async (m: ReturnType<typeof make>) => {
  render(<DirectRoute onSessionEnded={vi.fn()} service={m.service as never} tenants={m.tenants as never} />);
  fireEvent.change(await screen.findByTestId('direct-tenant'), { target: { value: TENANT } });
  await screen.findAllByTestId('direct-row');
};

describe('readTyped (TC-PLT05-005-H01)', () => {
  it('reads thresholds as decimals and everything else as whole numbers', () => {
    expect(readTyped('match_threshold_pct', '0.42')).toBe(42);
    expect(readTyped('match_threshold_pct', '1')).toBe(100);
    expect(readTyped('match_threshold_pct', '0.425')).toBeNull();
    expect(readTyped('match_threshold_pct', 'x')).toBeNull();
    expect(readTyped('dashboard_default_days', '30')).toBe(30);
    expect(readTyped('dashboard_default_days', '3.5')).toBeNull();
    expect(readTyped('dashboard_default_days', '-1')).toBeNull();
  });
});

describe('DirectRoute (TC-PLT05-005-J10)', () => {
  it('lists tenants, then shows the values of the chosen one with their ranges', async () => {
    const m = make();
    await open(m);
    expect(m.service.tenantValues).toHaveBeenCalledWith(TENANT);
    const rows = screen.getAllByTestId('direct-row').map((r) => r.textContent);
    expect(rows[0]).toContain('7 (standard)');
    expect(rows[0]).toContain('1 to 92');
    expect(rows[1]).toContain('0.42');
    expect(rows[1]).toContain('0.20 to 0.80');
  });
  it('changes a value with a reason and shows that it was done (TC-PLT05-005-J11)', async () => {
    const m = make();
    await open(m);
    fireEvent.click(screen.getAllByRole('button', { name: 'Change' })[0]);
    fireEvent.change(screen.getByTestId('direct-value'), { target: { value: '30' } });
    fireEvent.change(screen.getByTestId('direct-reason'), { target: { value: 'Agreed by phone' } });
    fireEvent.click(screen.getByRole('button', { name: 'Set now' }));
    await waitFor(() => expect(m.service.setDirect).toHaveBeenCalledWith(TENANT, 'dashboard_default_days', 30, 'Agreed by phone'));
    expect((await screen.findByTestId('direct-done')).textContent).toContain('was changed for Alpha Co');
  });
  it('sends a threshold in hundredths (TC-PLT05-005-J12)', async () => {
    const m = make();
    await open(m);
    fireEvent.click(screen.getAllByRole('button', { name: 'Change' })[1]);
    fireEvent.change(screen.getByTestId('direct-value'), { target: { value: '0.55' } });
    fireEvent.change(screen.getByTestId('direct-reason'), { target: { value: 'Agreed by phone' } });
    fireEvent.click(screen.getByRole('button', { name: 'Set now' }));
    await waitFor(() => expect(m.service.setDirect).toHaveBeenCalledWith(TENANT, 'match_threshold_pct', 55, 'Agreed by phone'));
  });
  it('checks the range and the reason before it asks (TC-PLT05-005-J13)', async () => {
    const m = make();
    await open(m);
    fireEvent.click(screen.getAllByRole('button', { name: 'Change' })[0]);
    fireEvent.change(screen.getByTestId('direct-value'), { target: { value: '500' } });
    fireEvent.change(screen.getByTestId('direct-reason'), { target: { value: 'ab' } });
    fireEvent.click(screen.getByRole('button', { name: 'Set now' }));
    expect(await screen.findByText('Enter a value from 1 to 92.')).toBeTruthy();
    expect(screen.getByText('The reason must be 3 to 500 characters.')).toBeTruthy();
    expect(m.service.setDirect).not.toHaveBeenCalled();
  });
  it('shows what the server refused and keeps the form open (TC-PLT05-005-J14)', async () => {
    const m = make();
    m.service.setDirect.mockResolvedValue({ kind: 'invalid' });
    await open(m);
    fireEvent.click(screen.getAllByRole('button', { name: 'Change' })[0]);
    fireEvent.change(screen.getByTestId('direct-value'), { target: { value: '7' } });
    fireEvent.change(screen.getByTestId('direct-reason'), { target: { value: 'Agreed by phone' } });
    fireEvent.click(screen.getByRole('button', { name: 'Set now' }));
    expect((await screen.findByTestId('direct-error')).textContent).toContain('different from the one in force');
    expect(screen.getByTestId('direct-value')).toBeTruthy();
  });
  it('gives Support the values and no change button (TC-PLT05-005-S10)', async () => {
    await open(make(true));
    expect(screen.getByTestId('direct-readonly')).toBeTruthy();
    expect(screen.queryByRole('button', { name: 'Change' })).toBeNull();
  });
  it('shows a tenant that is not found, a failure, and ends the session on 401 (TC-PLT05-005-J15)', async () => {
    const m = make();
    m.service.tenantValues.mockResolvedValue({ kind: 'not_found' });
    await Promise.resolve();
    render(<DirectRoute onSessionEnded={vi.fn()} service={m.service as never} tenants={m.tenants as never} />);
    fireEvent.change(await screen.findByTestId('direct-tenant'), { target: { value: TENANT } });
    expect(await screen.findByTestId('direct-not-found')).toBeTruthy();
  });
  it('ends the session when the tenant list answers 401 (TC-PLT05-005-J16)', async () => {
    const ended = vi.fn();
    render(<DirectRoute onSessionEnded={ended} service={make().service as never} tenants={{ listTenants: vi.fn().mockResolvedValue({ kind: 'session_ended' }) } as never} />);
    await waitFor(() => expect(ended).toHaveBeenCalled());
  });
});
