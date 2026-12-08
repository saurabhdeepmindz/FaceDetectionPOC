/**
 * @file     src/features/tenants/schemas/tenantSchema.test.ts
 * @module   Tenant administration
 * @description
 *   Tests of tenantSchema.
 *   In plain words: good form, each wrong field, region rule, hostile text.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT01-010
 * @subtask  ST-PLT01-010-FE-04
 */
import { describe, expect, it } from 'vitest';

import { EMPTY_FORM, parseTenantForm } from './tenantSchema';
import type { TenantFormValues } from './tenantSchema';

const good: TenantFormValues = {
  ...EMPTY_FORM, name: 'Alpha Industries', shortCode: 'ALPHA', primaryContact: 'R. Menon', adminName: 'Asha Rao', adminEmail: 'asha@example.com',
};
const errorsOf = (over: Partial<TenantFormValues>) => {
  const r = parseTenantForm({ ...good, ...over });
  return r.ok ? {} : r.errors;
};

describe('tenantSchema', () => {
  it('turns a good form into the body the server reads (TC-PLT01-010-J01)', () => {
    const r = parseTenantForm({ ...good, name: '  Alpha Industries ', requestsPerMinute: ' 60 ' });
    expect(r).toEqual({
      ok: true,
      body: { name: 'Alpha Industries', short_code: 'ALPHA', primary_contact: 'R. Menon', delivery_type: 'cloud_hosted', region: 'ap-south-1', requests_per_minute: 60, monthly_allowance: 300000, admin_name: 'Asha Rao', admin_email: 'asha@example.com' },
    });
  });

  it('names every empty field at once with the message of the high-fidelity page (TC-PLT01-010-E01)', () => {
    const e = errorsOf({ name: '', shortCode: '', primaryContact: '', adminName: '', adminEmail: '' });
    expect(e).toMatchObject({ name: 'Enter the company name.', shortCode: 'Enter a short code.', adminName: 'Enter the administrator name.', adminEmail: 'Enter a valid e-mail address.' });
    expect(Object.keys(e)).toHaveLength(5);
  });

  it('checks the short code length and characters (TC-PLT01-010-E02)', () => {
    for (const bad of ['A', 'ABCDEFGHI', 'AB CD', 'AB-CD', 'AB\u00e9']) expect(errorsOf({ shortCode: bad }).shortCode).toBeTruthy();
    for (const ok of ['AB', 'abc123', 'ABCDEFGH']) expect(errorsOf({ shortCode: ok }).shortCode).toBeUndefined();
  });

  it('checks both limits as whole numbers in range (TC-PLT01-010-E03)', () => {
    for (const bad of ['0', '6001', '1.5', '-3', 'abc', '']) expect(errorsOf({ requestsPerMinute: bad }).requestsPerMinute).toBeTruthy();
    for (const bad of ['0', '100000001', '1e5', '']) expect(errorsOf({ monthlyAllowance: bad }).monthlyAllowance).toBeTruthy();
    expect(errorsOf({ requestsPerMinute: '6000', monthlyAllowance: '100000000' })).toEqual({});
  });

  it('sends no region for an on-premise tenant and needs a known one for cloud-hosted (TC-PLT01-010-J02)', () => {
    const on = parseTenantForm({ ...good, deliveryType: 'on_premise', region: 'ap-south-1' });
    expect(on.ok && on.body.region).toBeNull();
    expect(errorsOf({ region: '' }).region).toBe('Choose a region.');
    expect(errorsOf({ region: 'mars-1' }).region).toBe('Choose a region.');
    expect(errorsOf({ deliveryType: 'hybrid' }).deliveryType).toBeTruthy();
  });

  it('refuses control characters and line breaks in the text fields and the e-mail (TC-PLT01-010-S01)', () => {
    expect(errorsOf({ name: 'Alpha\nBcc: x' }).name).toBeTruthy();
    expect(errorsOf({ adminName: 'A\u0000sha' }).adminName).toBeTruthy();
    expect(errorsOf({ adminEmail: 'a@example.com\r\nBcc: x@example.org' }).adminEmail).toBeTruthy();
    expect(errorsOf({ adminEmail: 'a@example.com, b@example.com' }).adminEmail).toBeTruthy();
  });

  it('keeps hostile markup as plain text, not rewritten (TC-PLT01-010-E03)', () => {
    const r = parseTenantForm({ ...good, name: '<script>alert(1)</script> & Co' });
    expect(r.ok && r.body.name).toBe('<script>alert(1)</script> & Co');
  });
});
