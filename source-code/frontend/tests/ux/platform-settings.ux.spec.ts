/**
 * @file     tests/ux/platform-settings.ux.spec.ts
 * @module   Sign-in settings
 * @description
 *   UX checks of the Sign-in Settings and Change a Parameter Directly pages.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-005
 * @subtask  ST-LGN01-005-FE-09
 * @contract C-LGN01-05
 */
import { expect, test } from '@playwright/test';
import type { Page } from '@playwright/test';

const json = (status: number, body: unknown) => ({ status, contentType: 'application/json', body: JSON.stringify(body) });
const asRole = (page: Page, role: string) => page.route('**/admin/v1/auth/me', (route) => route.fulfill(json(200, { role })));
const URLS = { timeout: 20_000 };

const TENANT = '0b9f6d0e-3c1e-4f0a-9d0b-1f0a5c2f7a11';

test.describe('UX of the platform settings pages', () => {
  test('UX-LGN-01-settings: the save button is primary and nothing scrolls sideways on a phone', async ({ page }) => {
    // @tc UX-LGN-01-settings
    await page.setViewportSize({ width: 390, height: 800 });
    await asRole(page, 'platform_super_admin');
    await page.route('**/admin/v1/platform/auth-settings', (route) => route.fulfill(json(200, { items: [{ name: 'lock_limit', label: 'Wrong tries before an account is locked', value: 5, default: 5, min: 3, max: 20 }], read_only: false, changed: [] })));
    await page.goto('/platform/sign-in-settings', { timeout: URLS.timeout });
    await expect(page.getByRole('button', { name: 'Save' })).toHaveClass(/btn-primary/, URLS);
    expect(await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth)).toBe(true);
    await page.screenshot({ path: 'tests/screenshots/ux-lgn-01-settings.png', fullPage: true });
  });

  test('UX-PLT-05-direct: the change button is an outline button and nothing scrolls sideways on a phone', async ({ page }) => {
    // @tc UX-PLT-05-direct
    await page.setViewportSize({ width: 390, height: 800 });
    await asRole(page, 'platform_super_admin');
    await page.route('**/admin/v1/tenants?**', (route) => route.fulfill(json(200, { items: [{ id: TENANT, display_no: 1, name: 'Alpha Co', short_code: 'ALPHA', status: 'active', delivery_type: 'cloud_hosted', region: null, primary_contact: 'a@x.com', created_at: '2026-12-01T10:00:00+00:00' }], total: 1 })));
    await page.route(`**/admin/v1/platform/tenants/${TENANT}/parameters`, (route) => route.fulfill(json(200, { tenant_id: TENANT, tenant: 'Alpha Co', items: [{ key: 'dashboard_default_days', name: 'Days', unit: 'days', default: 7, min: 1, max: 92, safe: null, value: 7, source: 'default' }], read_only: false })));
    await page.goto('/platform/parameter-direct', { timeout: URLS.timeout });
    await page.getByTestId('direct-tenant').selectOption(TENANT);
    await expect(page.getByRole('button', { name: 'Change' })).toHaveClass(/btn-outline/, URLS);
    expect(await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth)).toBe(true);
    await page.screenshot({ path: 'tests/screenshots/ux-plt-05-direct.png', fullPage: true });
  });
});
