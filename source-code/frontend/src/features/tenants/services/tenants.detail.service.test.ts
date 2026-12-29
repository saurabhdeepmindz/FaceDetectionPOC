/**
 * @file     src/features/tenants/services/tenants.detail.service.test.ts
 * @module   Tenant administration
 * @description
 *   Tests of the detail calls of TenantsService.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT01-004
 * @subtask  ST-PLT01-004-FE-01
 */
import { describe, expect, it, vi } from 'vitest';

import { TenantsService } from './tenants.service';

const ID = 'aaaaaaaa-1111-4111-8111-111111111111';
const TENANT = { id: ID, display_no: 7, name: 'Acme Corp', short_code: 'ACME', status: 'active', delivery_type: 'cloud_hosted', region: 'ap-south-1', primary_contact: 'x@acme.example', created_at: '2026-12-01T00:00:00Z', limits: { requests_per_minute: 60, monthly_allowance: 300000 } };
const answer = (status: number, body?: unknown) => vi.fn(async () => ({ status, body }));

describe('TenantsService detail calls', () => {
  it('reads one tenant with its limits (TC-PLT01-004-J10)', async () => {
    const transport = answer(200, TENANT);
    const r = await new TenantsService(transport).getTenant(ID);
    expect(r.kind === 'ok' && r.tenant.limits).toEqual({ requests_per_minute: 60, monthly_allowance: 300000 });
    expect(transport).toHaveBeenCalledWith(`/admin/v1/tenants/${ID}`, { method: 'GET' });
  });

  it('accepts a tenant with no limits row and refuses damaged limits (TC-PLT01-004-E10)', async () => {
    expect((await new TenantsService(answer(200, { ...TENANT, limits: null })).getTenant(ID)).kind).toBe('ok');
    expect(await new TenantsService(answer(200, { ...TENANT, limits: { requests_per_minute: '5' } })).getTenant(ID)).toEqual({ kind: 'failed' });
  });

  it.each([[401, 'session_ended'], [403, 'forbidden'], [404, 'not_found'], [500, 'failed'], [0, 'failed']])('maps detail status %i to %s (TC-PLT01-004-E11)', async (status, kind) => {
    expect(await new TenantsService(answer(status, {})).getTenant(ID)).toEqual({ kind });
  });

  it('sends the new status, and the short code only for an offboard (TC-PLT01-004-J11)', async () => {
    const transport = answer(200, { ...TENANT, status: 'suspended' });
    const r = await new TenantsService(transport).changeStatus(ID, 'suspended', 'Invoice unpaid');
    expect(r.kind === 'ok' && r.tenant.status).toBe('suspended');
    expect(transport).toHaveBeenCalledWith(`/admin/v1/tenants/${ID}/status`, { method: 'POST', body: { status: 'suspended', reason: 'Invoice unpaid' } });
    await new TenantsService(transport).changeStatus(ID, 'offboarded', 'Contract ended', 'ACME');
    expect(transport).toHaveBeenLastCalledWith(`/admin/v1/tenants/${ID}/status`, { method: 'POST', body: { status: 'offboarded', reason: 'Contract ended', confirm: 'ACME' } });
  });

  it.each([[400, 'invalid'], [401, 'session_ended'], [403, 'forbidden'], [404, 'not_found'], [409, 'not_allowed'], [500, 'failed']])('maps status-change status %i to %s (TC-PLT01-004-E12)', async (status, kind) => {
    expect(await new TenantsService(answer(status, {})).changeStatus(ID, 'suspended', 'Invoice unpaid')).toEqual({ kind });
  });

  it('puts both limits and reads them back (TC-PLT01-004-J12)', async () => {
    const transport = answer(200, { requests_per_minute: 90, monthly_allowance: 400000 });
    expect(await new TenantsService(transport).setLimits(ID, { requests_per_minute: 90, monthly_allowance: 400000 })).toEqual({ kind: 'ok', limits: { requests_per_minute: 90, monthly_allowance: 400000 } });
    expect(transport).toHaveBeenCalledWith(`/admin/v1/tenants/${ID}/limits`, { method: 'PUT', body: { requests_per_minute: 90, monthly_allowance: 400000 } });
  });

  it.each([[400, 'invalid'], [401, 'session_ended'], [403, 'forbidden'], [404, 'not_found'], [409, 'not_allowed'], [500, 'failed']])('maps limits status %i to %s (TC-PLT01-004-E13)', async (status, kind) => {
    expect(await new TenantsService(answer(status, {})).setLimits(ID, { requests_per_minute: 1, monthly_allowance: 1 })).toEqual({ kind });
  });

  it('never sends an id that is not an identifier (TC-PLT01-004-S10)', async () => {
    const transport = answer(200, TENANT);
    const s = new TenantsService(transport);
    expect(await s.getTenant('../x')).toEqual({ kind: 'failed' });
    expect(await s.changeStatus('../x', 'active', 'Paid')).toEqual({ kind: 'failed' });
    expect(await s.setLimits('../x', { requests_per_minute: 1, monthly_allowance: 1 })).toEqual({ kind: 'failed' });
    expect(await s.deleteTenant('../x', 'ACME')).toEqual({ kind: 'failed' });
    expect(transport).not.toHaveBeenCalled();
  });

  it('posts short-code confirmation to hard-delete a tenant (TC-PLT01-016-J10)', async () => {
    const transport = answer(200, { deleted: true, rows_deleted: 4 });
    expect(await new TenantsService(transport).deleteTenant(ID, 'ACME', 'Test cleanup')).toEqual({ kind: 'ok' });
    expect(transport).toHaveBeenCalledWith(`/admin/v1/tenants/${ID}/delete`, { method: 'POST', body: { confirm: 'ACME', reason: 'Test cleanup' } });
    await new TenantsService(transport).deleteTenant(ID, 'ACME');
    expect(transport).toHaveBeenLastCalledWith(`/admin/v1/tenants/${ID}/delete`, { method: 'POST', body: { confirm: 'ACME' } });
  });

  it.each([[400, 'invalid'], [401, 'session_ended'], [403, 'forbidden'], [404, 'not_found'], [500, 'failed']])('maps delete status %i to %s (TC-PLT01-016-E10)', async (status, kind) => {
    expect(await new TenantsService(answer(status, {})).deleteTenant(ID, 'ACME')).toEqual({ kind });
  });
});
