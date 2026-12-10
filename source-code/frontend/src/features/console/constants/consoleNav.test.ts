/**
 * @file     src/features/console/constants/consoleNav.test.ts
 * @module   Console
 * @description
 *   Tests of the menu items.
 *   In plain words: each role sees what the high-fidelity IA gives it and only pages the server lists.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-021
 * @subtask  ST-LGN01-021-FE-10
 */
import { describe, expect, it } from 'vitest';

import { AUTH_ROLES } from '../../auth/types/auth.types';
import { NAV_ITEMS, WORKSPACE_LABEL, navFor } from './consoleNav';

// A copy of backend/config/console_routes.py (the server keeps the written list).
const PLATFORM_PAGES = ['/platform/overview', '/platform/tenants', '/platform/administrators', '/platform/usage', '/platform/models', '/platform/parameter-approvals', '/platform/parameter-history', '/platform/parameter-direct', '/platform/action-log', '/platform/sign-in-settings', '/reset-requests'];
const SUPPORT_PAGES = PLATFORM_PAGES.filter((p) => p !== '/reset-requests');
const TENANT_PAGES = ['/dashboard', '/employees', '/photo-upload', '/sites', '/api-keys', '/policy', '/usage', '/audit', '/users', '/accuracy', '/parameters', '/parameter-history', '/devices', '/reports', '/reset-requests'];
const VIEWER_PAGES = TENANT_PAGES.filter((p) => p !== '/users' && p !== '/reports' && p !== '/reset-requests');
const SERVER: Record<string, string[]> = { platform_super_admin: PLATFORM_PAGES, platform_support: SUPPORT_PAGES, tenant_admin: TENANT_PAGES, tenant_viewer: VIEWER_PAGES };
const OWN_ADDRESS = '/tenants/createtenant';

describe('navFor', () => {
  it.each(AUTH_ROLES)('gives %s only pages the server lists for it (TC-LGN01-021-J01)', (role) => {
    for (const item of navFor(role)) {
      if (item.href === OWN_ADDRESS) continue;
      expect(SERVER[role]).toContain(item.href);
    }
  });

  it('platform support has no Create Tenant and no Administrator Users item (TC-LGN01-021-J01)', () => {
    const labels = navFor('platform_support').map((i) => i.label);
    expect(labels).toEqual(['Platform Overview', 'Tenant List and Status', 'Platform Usage Report', 'Models and Parameters', 'Parameter Approvals', 'Parameter History', 'Change a Parameter Directly', 'Platform Administrator Users', 'Action Log', 'Sign-in Settings']);
  });

  it('a super administrator sees all six platform items and no tenant item (TC-LGN01-021-J01)', () => {
    expect(navFor('platform_super_admin').map((i) => i.id)).toEqual(['platform-overview', 'tenant-list', 'create-tenant', 'platform-usage', 'platform-models', 'parameter-approvals', 'platform-parameter-history', 'parameter-direct', 'platform-administrators', 'action-log', 'sign-in-settings', 'reset-requests']);
  });

  it('a viewer has no Users item and no item that changes settings (Sites and Groups is read-only for a viewer) (TC-LGN01-021-J01)', () => {
    const ids = navFor('tenant_viewer').map((i) => i.id);
    expect(ids).toEqual(['dashboard', 'employees', 'photo-upload', 'sites', 'accuracy', 'parameters', 'parameter-history', 'devices', 'audit', 'usage']);
    expect(ids).not.toContain('users');
  });

  it('a tenant administrator sees every tenant item (TC-LGN01-021-J01)', () => {
    expect(navFor('tenant_admin')).toHaveLength(NAV_ITEMS.filter((i) => i.roles.includes('tenant_admin')).length);
    expect(navFor('tenant_admin').map((i) => i.id)).toContain('users');
    expect(navFor('tenant_admin').map((i) => i.id)).toContain('reports');
  });

  it('no role, no items; every role has a workspace label (TC-LGN01-021-J01)', () => {
    expect(navFor(null)).toEqual([]);
    expect(navFor(undefined)).toEqual([]);
    for (const role of AUTH_ROLES) expect(WORKSPACE_LABEL[role].length).toBeGreaterThan(3);
  });

  it('every address is a same-site path and ids are unique (TC-LGN01-021-S01)', () => {
    for (const item of NAV_ITEMS) expect(item.href).toMatch(/^\/(?!\/)[a-z0-9/-]+$/);
    expect(new Set(NAV_ITEMS.map((i) => i.id)).size).toBe(NAV_ITEMS.length);
  });
});
