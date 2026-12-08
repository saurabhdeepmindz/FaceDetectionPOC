/**
 * @file     src/features/tenants/types/tenant.types.test.ts
 * @module   Tenant administration
 * @description
 *   Tests of the tenant types.
 *   In plain words: readers accept a complete answer only.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT01-007
 * @subtask  ST-PLT01-007-FE-14
 */
import { describe, expect, it } from 'vitest';

import { isTenantStatus, readCreatedTenant, readTenantListItem, readTenantListPage } from './tenant.types';

const row = { id: 'a1', display_no: 7, name: 'Alpha', short_code: 'ALPHA', status: 'active', delivery_type: 'cloud_hosted', region: 'ap-south-1', primary_contact: 'R', created_at: '2026-12-07T10:00:00+00:00' };
const created = { ...row, limits: { requests_per_minute: 60, monthly_allowance: 300000 }, first_admin: { name: 'Asha', email: 'a***@example.com' }, invitation_sent: true };

describe('tenant types', () => {
  it('knows the three states (TC-PLT01-007-J01)', () => {
    expect(['active', 'suspended', 'offboarded'].every(isTenantStatus)).toBe(true);
    expect(isTenantStatus('deleted')).toBe(false);
    expect(isTenantStatus(1)).toBe(false);
  });

  it('reads a complete row and keeps a missing number or region as null (TC-PLT01-007-J01)', () => {
    expect(readTenantListItem(row)?.display_no).toBe(7);
    const bare = { ...row, display_no: undefined, region: undefined };
    expect(readTenantListItem(bare)).toMatchObject({ display_no: null, region: null });
  });

  it('refuses a damaged row (TC-PLT01-007-E01)', () => {
    for (const bad of [null, 'x', [], { ...row, status: 'weird' }, { ...row, name: 5 }, { ...row, id: undefined }, { ...row, delivery_type: 'cloud' }]) {
      expect(readTenantListItem(bad)).toBeNull();
    }
  });

  it('reads a page only when every row is good (TC-PLT01-007-E01)', () => {
    expect(readTenantListPage({ items: [row], total: 1 })?.items).toHaveLength(1);
    expect(readTenantListPage({ items: [row, { ...row, id: 3 }], total: 2 })).toBeNull();
    expect(readTenantListPage({ items: 'x', total: 1 })).toBeNull();
  });

  it('reads a created tenant with limits, administrator and the sent flag (TC-PLT01-010-J04)', () => {
    expect(readCreatedTenant(created)).toMatchObject({ invitation_sent: true, first_admin: { name: 'Asha' }, limits: { monthly_allowance: 300000 } });
    expect(readCreatedTenant({ ...created, invitation_sent: 'yes' })).toBeNull();
    expect(readCreatedTenant({ ...created, limits: {} })).toBeNull();
    expect(readCreatedTenant(row)).toBeNull();
  });
});
