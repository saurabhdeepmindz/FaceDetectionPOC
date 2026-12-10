/**
 * @file     tests/ux/tenant-detail.ux.spec.ts
 * @module   Tenant administration
 * @description
 *   UX checks of the tenant detail page.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT01-004
 * @subtask  ST-PLT01-004-FE-08
 *
 * Runs against the real console page in a browser; the admin API is stood in for by `page.route`, so no back end is needed.
 */
import { expect, test } from '@playwright/test';
import type { Page } from '@playwright/test';

const json = (status: number, body: unknown) => ({ status, contentType: 'application/json', body: JSON.stringify(body) });
const asRole = (page: Page, role: string) => page.route('**/admin/v1/auth/me', (route) => route.fulfill(json(200, { role })));

const ID = 'a1b2c3d4-0000-4000-8000-000000000001';

test.describe('UX of the tenant detail', () => {
  test('UX-PLT-04-tenant-detail: two cards, a coloured status badge, the danger button and the confirm box', async ({ page }) => {
    // @tc UX-PLT-04-tenant-detail
    await asRole(page, 'platform_super_admin');
    await page.route(`**/admin/v1/tenants/${ID}`, (route) => route.fulfill(json(200, { id: ID, display_no: 1, name: 'Alpha Industries', short_code: 'ALPHA', status: 'active', delivery_type: 'cloud_hosted', region: 'ap-south-1', primary_contact: 'R. Menon', created_at: '2026-12-01T00:00:00Z', limits: { requests_per_minute: 60, monthly_allowance: 300000 } })));
    await page.goto(`/platform/tenants/${ID}`);
    await expect(page.locator('.card')).toHaveCount(4); // state, limits, the invitation and the keep period
    expect(await page.getByTestId('status-badge').evaluate((el) => getComputedStyle(el).backgroundColor)).not.toBe('rgba(0, 0, 0, 0)');
    const [state, limits] = [await page.getByTestId('state-card').boundingBox(), await page.getByTestId('limits-card').boundingBox()];
    expect((state?.y ?? 0) < (limits?.y ?? 0)).toBe(true);
    await page.getByRole('button', { name: 'Offboard', exact: true }).click();
    await expect(page.getByTestId('status-dialog')).toBeVisible();
    const save = page.getByRole('button', { name: 'Save limits' });
    expect(await save.evaluate((el) => getComputedStyle(el).backgroundColor)).toBe('rgb(0, 100, 107)');
    await page.screenshot({ path: 'tests/screenshots/ux-plt-04-tenant-detail.png', fullPage: true });
  });

  test('UX-PLT-05-tenant-capabilities: four cards one under the other, the warning is coloured and the save button has the brand colour', async ({ page }) => {
    // @tc UX-PLT-05-tenant-capabilities
    await asRole(page, 'platform_super_admin');
    await page.route(`**/admin/v1/tenants/${ID}`, (route) => route.fulfill(json(200, { id: ID, display_no: 1, name: 'Alpha Industries', short_code: 'ALPHA', status: 'active', delivery_type: 'cloud_hosted', region: 'ap-south-1', primary_contact: 'R. Menon', created_at: '2026-12-01T00:00:00Z', limits: { requests_per_minute: 60, monthly_allowance: 1000 } })));
    await page.route(`**/admin/v1/tenants/${ID}/allowance`, (route) => route.fulfill(json(200, { month: '2026-12-01', monthly_allowance: 1000, used: 850, percent: 85, warned: true })));
    await page.route(`**/admin/v1/tenants/${ID}/features`, (route) => route.fulfill(json(200, { features: { infrared: false, standalone_liveness: false } })));
    await page.goto(`/platform/tenants/${ID}`);
    await expect(page.locator('.card')).toHaveCount(6); // the four cards, the invitation and the keep period under them
    const boxes = [];
    for (const id of ['state-card', 'limits-card', 'allowance-card', 'capabilities-card']) boxes.push(await page.getByTestId(id).boundingBox());
    for (let i = 1; i < boxes.length; i++) expect((boxes[i]?.y ?? 0) >= (boxes[i - 1]?.y ?? 0) + (boxes[i - 1]?.height ?? 0) - 1).toBe(true);
    expect(await page.getByTestId('allowance-warning').evaluate((el) => getComputedStyle(el).backgroundColor)).not.toBe('rgba(0, 0, 0, 0)');
    await page.getByLabel('Infrared check').check();
    expect(await page.getByRole('button', { name: 'Save capabilities' }).evaluate((el) => getComputedStyle(el).backgroundColor)).toBe('rgb(0, 100, 107)');
    await page.screenshot({ path: 'tests/screenshots/ux-plt-05-tenant-capabilities.png', fullPage: true });
  });
});
