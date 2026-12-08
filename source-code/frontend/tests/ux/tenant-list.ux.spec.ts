/**
 * @file     tests/ux/tenant-list.ux.spec.ts
 * @module   Tenant administration
 * @description
 *   UX checks of the tenant list.
 *   In plain words: the table has the four columns, the status badge is coloured and the filter row sits above the table.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT01-007
 * @subtask  ST-PLT01-007-FE-20
 *
 * Runs against the real console page in a browser; the admin API is stood in for by `page.route`, so no back end is needed.
 */
import { expect, test } from '@playwright/test';
import type { Page } from '@playwright/test';

const json = (status: number, body: unknown) => ({ status, contentType: 'application/json', body: JSON.stringify(body) });
const asRole = (page: Page, role: string) => page.route('**/admin/v1/auth/me', (route) => route.fulfill(json(200, { role })));

const ROW = { id: 'a1b2c3d4-0000-4000-8000-000000000001', display_no: 1, name: 'Alpha Industries', short_code: 'ALPHA', status: 'active', delivery_type: 'cloud_hosted', region: null, primary_contact: 'x', created_at: '2026-12-01T00:00:00Z' };

test.describe('UX of the tenant list', () => {
  test('UX-PLT-04-tenant-list: four columns, a coloured status badge and the filters above the table', async ({ page }) => {
    // @tc UX-PLT-04-tenant-list
    await asRole(page, 'platform_super_admin');
    await page.route('**/admin/v1/tenants?*', (route) => route.fulfill(json(200, { items: [ROW], total: 1, offset: 0, limit: 25 })));
    await page.goto('/platform/tenants');
    await expect(page.getByTestId('tenant-row')).toBeVisible();
    await expect(page.locator('th')).toHaveText(['Tenant', 'Code', 'Delivery', 'Status']);
    const badge = page.locator('.badge').first();
    expect(await badge.evaluate((el) => getComputedStyle(el).backgroundColor)).not.toBe('rgba(0, 0, 0, 0)');
    const [f, t] = [await page.getByLabel('Search tenants').boundingBox(), await page.locator('table').boundingBox()];
    expect((f?.y ?? 0) < (t?.y ?? 0)).toBe(true);
    await page.screenshot({ path: 'tests/screenshots/ux-plt-04-tenant-list.png' });
  });
});
