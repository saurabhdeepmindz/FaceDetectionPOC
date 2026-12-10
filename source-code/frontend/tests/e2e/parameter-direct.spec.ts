/**
 * @file     tests/e2e/parameter-direct.spec.ts
 * @module   Tenant parameters
 * @description
 *   Browser tests of the Change a Parameter Directly screen.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-05
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT05-005
 * @subtask  ST-PLT05-005-FE-06
 * @contract C-PLT05-05
 */
import { expect, test } from '@playwright/test';
import type { Page } from '@playwright/test';

const json = (status: number, body: unknown) => ({ status, contentType: 'application/json', body: JSON.stringify(body) });
const asRole = (page: Page, role: string) => page.route('**/admin/v1/auth/me', (route) => route.fulfill(json(200, { role })));
const URLS = { timeout: 20_000 };

const TENANT = '0b9f6d0e-3c1e-4f0a-9d0b-1f0a5c2f7a11';
const ITEM = { key: 'dashboard_default_days', name: 'Days shown by the Dashboard at first', unit: 'days', default: 7, min: 1, max: 92, safe: null, value: 7, source: 'default' };
const values = (value: number, readOnly = false) => ({ tenant_id: TENANT, tenant: 'Alpha Co', items: [{ ...ITEM, value, source: value === 7 ? 'default' : 'approved' }], read_only: readOnly });
const tenants = { items: [{ id: TENANT, display_no: 1, name: 'Alpha Co', short_code: 'ALPHA', status: 'active', delivery_type: 'cloud_hosted', region: 'ap-south-1', primary_contact: 'a@x.com', created_at: '2026-12-01T10:00:00+00:00' }], total: 1 };

test.describe('Change a parameter directly', () => {
  test('TC-PLT05-005-J30: a super administrator picks a tenant and changes a value with a reason', async ({ page }) => {
    // @tc TC-PLT05-005-J30
    await asRole(page, 'platform_super_admin');
    let now = 7;
    const sent: unknown[] = [];
    await page.route('**/admin/v1/tenants?**', (route) => route.fulfill(json(200, tenants)));
    await page.route(`**/admin/v1/platform/tenants/${TENANT}/parameters`, (route) => route.fulfill(json(200, values(now))));
    await page.route(`**/admin/v1/platform/tenants/${TENANT}/parameters/dashboard_default_days`, (route) => {
      sent.push(route.request().postDataJSON());
      now = 30;
      return route.fulfill(json(200, { id: 4, key: 'dashboard_default_days', old_value: 7, new_value: 30, reason: 'Agreed by phone', state: 'approved', origin: 'platform', requested_by: 'ab', requested_at: '2026-12-09T10:00:00+00:00', decided_by: 'ab', decided_at: '2026-12-09T10:00:00+00:00', decision_note: null }));
    });
    await page.goto('/platform/parameter-direct', { timeout: URLS.timeout });
    await expect(page.getByRole('heading', { name: 'Change a Parameter Directly', level: 1 })).toBeVisible(URLS);
    await page.getByTestId('direct-tenant').selectOption(TENANT);
    await expect(page.getByTestId('direct-row')).toContainText('7 (standard)', URLS);
    await page.getByRole('button', { name: 'Change' }).click();
    await page.getByTestId('direct-value').fill('30');
    await page.getByTestId('direct-reason').fill('Agreed by phone');
    await page.getByRole('button', { name: 'Set now' }).click();
    await expect(page.getByTestId('direct-done')).toBeVisible(URLS);
    await expect(page.getByTestId('direct-row')).toContainText('30', URLS);
    expect(sent).toEqual([{ value: 30, reason: 'Agreed by phone' }]);
    await page.screenshot({ path: 'tests/screenshots/parameter-direct-j30.png', fullPage: true });
  });

  test('TC-PLT05-005-J31: support reads the values and is told it is read only; the menu shows the item', async ({ page }) => {
    // @tc TC-PLT05-005-J31
    await asRole(page, 'platform_support');
    await page.route('**/admin/v1/tenants?**', (route) => route.fulfill(json(200, tenants)));
    await page.route(`**/admin/v1/platform/tenants/${TENANT}/parameters`, (route) => route.fulfill(json(200, values(7, true))));
    await page.goto('/platform/parameter-direct', { timeout: URLS.timeout });
    await page.getByTestId('direct-tenant').selectOption(TENANT);
    await expect(page.getByTestId('direct-readonly')).toBeVisible(URLS);
    await expect(page.getByRole('button', { name: 'Change' })).toHaveCount(0);
    await expect(page.getByRole('navigation').getByRole('link', { name: 'Change a Parameter Directly' })).toBeVisible();
  });
});
