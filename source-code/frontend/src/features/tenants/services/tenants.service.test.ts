/**
 * @file     src/features/tenants/services/tenants.service.test.ts
 * @module   Tenant administration
 * @description
 *   Tests of tenantsService.
 *   In plain words: list, create and resend, with a fake transport.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT01-010
 * @subtask  ST-PLT01-010-FE-07
 */
import { describe, expect, it, vi } from 'vitest';

import { TenantsService } from './tenants.service';
import type { TenantTransport } from './tenants.service';
import { parseTenantForm, EMPTY_FORM } from '../schemas/tenantSchema';

const row = { id: 'a1b2c3d4-0000-4000-8000-000000000001', display_no: null, name: 'Alpha', short_code: 'ALPHA', status: 'active', delivery_type: 'cloud_hosted', region: 'ap-south-1', primary_contact: 'R', created_at: '2026-12-07T10:00:00+00:00' };
const created = { ...row, limits: { requests_per_minute: 60, monthly_allowance: 300000 }, first_admin: { name: 'Asha', email: 'a***@example.com' }, invitation_sent: true };
const parsed = parseTenantForm({ ...EMPTY_FORM, name: 'Alpha', shortCode: 'ALPHA', primaryContact: 'R', adminName: 'Asha', adminEmail: 'asha@example.com' });
if (!parsed.ok) throw new Error('the test form must be good');
const BODY = parsed.body;
const answer = (status: number, body?: unknown): TenantTransport => vi.fn(async () => ({ status, body }));
const err = (code: string, extra: Record<string, unknown> = {}) => ({ error: { code, message: 'x', hint: null, ...extra } });

describe('tenantsService.createTenant', () => {
  it('posts the body once with the key and reads a 201 (TC-PLT01-010-J04)', async () => {
    const t = answer(201, created);
    const r = await new TenantsService(t).createTenant(BODY, 'key-0001-abcdef');
    expect(r).toMatchObject({ kind: 'created', tenant: { short_code: 'ALPHA', invitation_sent: true } });
    expect(t).toHaveBeenCalledTimes(1);
    expect(t).toHaveBeenCalledWith('/admin/v1/tenants', { method: 'POST', body: BODY, idempotencyKey: 'key-0001-abcdef' });
  });

  it('turns a 400 into the form words for every field the server names (TC-PLT01-010-E04)', async () => {
    const body = err('INVALID_REQUEST', { fields: [{ field: 'short_code', rule: 'format' }, { field: 'admin_email', rule: 'format' }, { field: 'surprise', rule: 'x' }] });
    const r = await new TenantsService(answer(400, body)).createTenant(BODY, 'k');
    expect(r).toEqual({ kind: 'invalid', fields: { shortCode: 'Use 2 to 8 letters or digits.', adminEmail: 'Enter a valid e-mail address.' } });
  });

  it('shows the other tenant on a short code in use, and a plain failure on any other 409 (TC-PLT01-010-E05)', async () => {
    expect(await new TenantsService(answer(409, err('SHORT_CODE_IN_USE', { hint: 'Used by Alpha Industries.' }))).createTenant(BODY, 'k')).toEqual({ kind: 'duplicate', otherName: 'Alpha Industries' });
    expect(await new TenantsService(answer(409, err('SHORT_CODE_IN_USE', { hint: null }))).createTenant(BODY, 'k')).toEqual({ kind: 'duplicate', otherName: null });
    expect(await new TenantsService(answer(409, err('CONFLICT'))).createTenant(BODY, 'k')).toEqual({ kind: 'failed' });
  });

  it('maps 401, 403 and every other answer (TC-PLT01-010-E04)', async () => {
    expect(await new TenantsService(answer(401)).createTenant(BODY, 'k')).toEqual({ kind: 'session_ended' });
    expect(await new TenantsService(answer(403)).createTenant(BODY, 'k')).toEqual({ kind: 'forbidden' });
    for (const s of [0, 429, 500, 503, 418]) expect(await new TenantsService(answer(s)).createTenant(BODY, 'k')).toEqual({ kind: 'failed' });
    expect(await new TenantsService(answer(201, { id: 1 })).createTenant(BODY, 'k')).toEqual({ kind: 'failed' });
  });
});

describe('tenantsService.listTenants', () => {
  it('asks with the search and status and reads the page (TC-PLT01-007-J01)', async () => {
    const t = answer(200, { items: [row], total: 1 });
    const r = await new TenantsService(t).listTenants({ q: 'alp ha', status: 'active', offset: 0, limit: 25 });
    expect(r).toMatchObject({ kind: 'ok', page: { total: 1 } });
    expect(t).toHaveBeenCalledWith('/admin/v1/tenants?q=alp+ha&status=active&offset=0&limit=25', { method: 'GET' });
  });

  it('is one failed result for a damaged or refused answer (TC-PLT01-007-E01)', async () => {
    expect(await new TenantsService(answer(200, { items: [{}], total: 1 })).listTenants()).toEqual({ kind: 'failed' });
    expect(await new TenantsService(answer(403)).listTenants()).toEqual({ kind: 'forbidden' });
    expect(await new TenantsService(answer(401)).listTenants()).toEqual({ kind: 'session_ended' });
    expect(await new TenantsService(answer(500)).listTenants()).toEqual({ kind: 'failed' });
  });
});

describe('tenantsService.resendInvitation', () => {
  it('reads sent and not sent (TC-PLT01-011-J02)', async () => {
    expect(await new TenantsService(answer(200, { invitation_sent: true })).resendInvitation(row.id)).toEqual({ kind: 'sent' });
    expect(await new TenantsService(answer(200, { invitation_sent: false })).resendInvitation(row.id)).toEqual({ kind: 'not_sent' });
    expect(await new TenantsService(answer(200, { invitation_sent: 'yes' })).resendInvitation(row.id)).toEqual({ kind: 'failed' });
  });

  it('reads ALREADY_ACCEPTED and the refusals (TC-PLT01-011-E02)', async () => {
    expect(await new TenantsService(answer(409, err('ALREADY_ACCEPTED'))).resendInvitation(row.id)).toEqual({ kind: 'already_accepted' });
    expect(await new TenantsService(answer(409, err('CONFLICT'))).resendInvitation(row.id)).toEqual({ kind: 'failed' });
    expect(await new TenantsService(answer(403)).resendInvitation(row.id)).toEqual({ kind: 'forbidden' });
    expect(await new TenantsService(answer(401)).resendInvitation(row.id)).toEqual({ kind: 'session_ended' });
  });

  it('never builds a path from an identifier that is not one (TC-PLT01-011-S01)', async () => {
    const t = answer(200, { invitation_sent: true });
    for (const bad of ['', '../x', 'a/b', 'x?y=1', 'short', 'a'.repeat(65)]) expect(await new TenantsService(t).resendInvitation(bad)).toEqual({ kind: 'failed' });
    expect(t).not.toHaveBeenCalled();
  });
});

describe('tenantsService.newInvitationLink', () => {
  it('reads a made link and refuses a link that is not a web address (TC-PLT01-015-J02)', async () => {
    expect(await new TenantsService(answer(200, { link: 'https://c.example.org/set-password?token=t', valid_days: 7 })).newInvitationLink(row.id)).toEqual({ kind: 'made', link: 'https://c.example.org/set-password?token=t' });
    for (const bad of ['javascript:alert(1)', 'ftp://x/y', 'https://a b', '', 5, null]) expect(await new TenantsService(answer(200, { link: bad })).newInvitationLink(row.id)).toEqual({ kind: 'failed' });
  });

  it('reads ALREADY_ACCEPTED and the refusals (TC-PLT01-015-E02)', async () => {
    expect(await new TenantsService(answer(409, err('ALREADY_ACCEPTED'))).newInvitationLink(row.id)).toEqual({ kind: 'already_accepted' });
    expect(await new TenantsService(answer(403)).newInvitationLink(row.id)).toEqual({ kind: 'forbidden' });
    expect(await new TenantsService(answer(401)).newInvitationLink(row.id)).toEqual({ kind: 'session_ended' });
    expect(await new TenantsService(answer(404)).newInvitationLink(row.id)).toEqual({ kind: 'failed' });
  });

  it('never builds a path from an identifier that is not one (TC-PLT01-015-S01)', async () => {
    const t = answer(200, { link: 'https://c.example.org/x' });
    for (const bad of ['', '../x', 'a/b']) expect(await new TenantsService(t).newInvitationLink(bad)).toEqual({ kind: 'failed' });
    expect(t).not.toHaveBeenCalled();
  });
});
