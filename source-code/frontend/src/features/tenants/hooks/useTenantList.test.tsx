/**
 * @file     src/features/tenants/hooks/useTenantList.test.tsx
 * @module   Tenant administration
 * @description
 *   Tests of useTenantList.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT01-007
 * @subtask  ST-PLT01-007-FE-15
 */
import { act, renderHook, waitFor } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

import { useTenantList } from './useTenantList';

const ITEM = { id: 'aaaaaaaa-1111-4111-8111-111111111111', display_no: 7, name: 'Acme Corp', short_code: 'ACME', status: 'active', delivery_type: 'cloud_hosted', region: 'ap-south-1', primary_contact: 'x@acme.example', created_at: '2026-12-01T00:00:00Z' };
const make = (answer: unknown = { kind: 'ok', page: { items: [ITEM], total: 1 } }) => ({ listTenants: vi.fn(async () => answer) }) as never;

describe('useTenantList', () => {
  it('loads the first page on open (TC-PLT01-007-J10)', async () => {
    const svc = make();
    const { result } = renderHook(() => useTenantList(svc));
    expect(result.current.state.kind).toBe('loading');
    await waitFor(() => expect(result.current.state.kind).toBe('ready'));
    expect((svc as { listTenants: ReturnType<typeof vi.fn> }).listTenants).toHaveBeenCalledWith({ q: undefined, status: undefined, offset: 0, limit: 25 });
  });

  it('a new search or status goes back to the first page (TC-PLT01-007-J11)', async () => {
    const svc = make();
    const { result } = renderHook(() => useTenantList(svc));
    await waitFor(() => expect(result.current.state.kind).toBe('ready'));
    act(() => result.current.setOffset(25));
    act(() => result.current.setSearch(' acme '));
    await waitFor(() => expect((svc as { listTenants: ReturnType<typeof vi.fn> }).listTenants).toHaveBeenLastCalledWith({ q: 'acme', status: undefined, offset: 0, limit: 25 }));
    act(() => result.current.setStatus('suspended'));
    await waitFor(() => expect((svc as { listTenants: ReturnType<typeof vi.fn> }).listTenants).toHaveBeenLastCalledWith({ q: 'acme', status: 'suspended', offset: 0, limit: 25 }));
    act(() => result.current.clear());
    await waitFor(() => expect((svc as { listTenants: ReturnType<typeof vi.fn> }).listTenants).toHaveBeenLastCalledWith({ q: undefined, status: undefined, offset: 0, limit: 25 }));
  });

  it.each([{ kind: 'forbidden' }, { kind: 'session_ended' }, { kind: 'failed' }])('shows %j (TC-PLT01-007-E10)', async (answer) => {
    const svc = make(answer);
    const { result } = renderHook(() => useTenantList(svc));
    await waitFor(() => expect(result.current.state).toEqual(answer));
  });

  it('a call that throws is a failed load, and retry loads again (TC-PLT01-007-E11)', async () => {
    const listTenants = vi.fn().mockRejectedValueOnce(new Error('x')).mockResolvedValue({ kind: 'ok', page: { items: [], total: 0 } });
    const svc = { listTenants } as never;
    const { result } = renderHook(() => useTenantList(svc));
    await waitFor(() => expect(result.current.state.kind).toBe('failed'));
    act(() => result.current.retry());
    await waitFor(() => expect(result.current.state.kind).toBe('ready'));
  });
});
