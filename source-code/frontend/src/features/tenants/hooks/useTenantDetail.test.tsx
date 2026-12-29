/**
 * @file     src/features/tenants/hooks/useTenantDetail.test.tsx
 * @module   Tenant administration
 * @description
 *   Tests of useTenantDetail.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT01-004
 * @subtask  ST-PLT01-004-FE-03
 */
import { act, renderHook, waitFor } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

import { useTenantDetail } from './useTenantDetail';

const ID = 'aaaaaaaa-1111-4111-8111-111111111111';
const TENANT = { id: ID, display_no: 7, name: 'Acme Corp', short_code: 'ACME', status: 'active', delivery_type: 'cloud_hosted', region: 'ap-south-1', primary_contact: 'x@acme.example', created_at: '2026-12-01T00:00:00Z', limits: { requests_per_minute: 60, monthly_allowance: 300000 } };
const make = (over: Record<string, unknown> = {}) =>
  ({ getTenant: vi.fn(async () => ({ kind: 'ok', tenant: TENANT })), changeStatus: vi.fn(async () => ({ kind: 'ok', tenant: { ...TENANT, status: 'suspended' } })), setLimits: vi.fn(async () => ({ kind: 'ok', limits: { requests_per_minute: 90, monthly_allowance: 5 } })), ...over }) as never;

describe('useTenantDetail', () => {
  it('loads the tenant (TC-PLT01-004-J13)', async () => {
    const svc = make();
    const { result } = renderHook(() => useTenantDetail(ID, svc));
    expect(result.current.state.kind).toBe('loading');
    await waitFor(() => expect(result.current.state.kind).toBe('ready'));
  });

  it.each([{ kind: 'not_found' }, { kind: 'forbidden' }, { kind: 'session_ended' }, { kind: 'failed' }])('shows %j from the load (TC-PLT01-004-E14)', async (answer) => {
    const svc = make({ getTenant: vi.fn(async () => answer) });
    const { result } = renderHook(() => useTenantDetail(ID, svc));
    await waitFor(() => expect(result.current.state).toEqual(answer));
  });

  it('shows the tenant the server sent after a status change (TC-PLT01-004-J14)', async () => {
    const svc = make();
    const { result } = renderHook(() => useTenantDetail(ID, svc));
    await waitFor(() => expect(result.current.state.kind).toBe('ready'));
    await act(async () => result.current.changeStatus('suspended', 'Invoice unpaid', undefined, 'done'));
    expect(result.current.state.kind === 'ready' && result.current.state.tenant.status).toBe('suspended');
    expect(result.current.statusNote).toEqual({ kind: 'ok', text: 'done' });
  });

  it('a refused change leaves an error note and a step that is not allowed loads the tenant again (TC-PLT01-004-E15)', async () => {
    const svc = make({ changeStatus: vi.fn(async () => ({ kind: 'not_allowed' })) });
    const { result } = renderHook(() => useTenantDetail(ID, svc));
    await waitFor(() => expect(result.current.state.kind).toBe('ready'));
    await act(async () => result.current.changeStatus('active', 'Paid'));
    expect(result.current.statusNote).toEqual({ kind: 'error', error: 'not_allowed' });
    await waitFor(() => expect((svc as unknown as { getTenant: ReturnType<typeof vi.fn> }).getTenant).toHaveBeenCalledTimes(2));
  });

  it('saves the limits and keeps them on the page (TC-PLT01-004-J15)', async () => {
    const svc = make();
    const { result } = renderHook(() => useTenantDetail(ID, svc));
    await waitFor(() => expect(result.current.state.kind).toBe('ready'));
    await act(async () => result.current.saveLimits(90, 5));
    expect(result.current.state.kind === 'ready' && result.current.state.tenant.limits).toEqual({ requests_per_minute: 90, monthly_allowance: 5 });
    expect(result.current.limitsNote?.kind).toBe('ok');
  });

  it('an ended session at a change ends the screen, and a call that throws is one failed note (TC-PLT01-004-E16)', async () => {
    const ended = make({ setLimits: vi.fn(async () => ({ kind: 'session_ended' })) });
    const a = renderHook(() => useTenantDetail(ID, ended));
    await waitFor(() => expect(a.result.current.state.kind).toBe('ready'));
    await act(async () => a.result.current.saveLimits(1, 1));
    expect(a.result.current.state.kind).toBe('session_ended');
    const boom = make({ changeStatus: vi.fn(async () => { throw new Error('x'); }) });
    const b = renderHook(() => useTenantDetail(ID, boom));
    await waitFor(() => expect(b.result.current.state.kind).toBe('ready'));
    await act(async () => b.result.current.changeStatus('suspended', 'Invoice unpaid'));
    expect(b.result.current.statusNote).toEqual({ kind: 'error', error: 'failed' });
  });

  it('deletes a tenant and returns true, or keeps an error note on refusal (TC-PLT01-016-J11)', async () => {
    const okSvc = make({ deleteTenant: vi.fn(async () => ({ kind: 'ok' })) });
    const a = renderHook(() => useTenantDetail(ID, okSvc));
    await waitFor(() => expect(a.result.current.state.kind).toBe('ready'));
    let deleted = false;
    await act(async () => { deleted = await a.result.current.deleteTenant('ACME', 'Cleanup'); });
    expect(deleted).toBe(true);
    const badSvc = make({ deleteTenant: vi.fn(async () => ({ kind: 'invalid' })) });
    const b = renderHook(() => useTenantDetail(ID, badSvc));
    await waitFor(() => expect(b.result.current.state.kind).toBe('ready'));
    await act(async () => { deleted = await b.result.current.deleteTenant('NOPE'); });
    expect(deleted).toBe(false);
    expect(b.result.current.deleteNote).toEqual({ kind: 'error', error: 'invalid' });
  });
});
