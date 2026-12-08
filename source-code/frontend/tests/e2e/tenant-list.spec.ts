/**
 * @file     tests/e2e/tenant-list.spec.ts
 * @module   Tenant administration
 * @description
 *   Browser tests of the Tenant List and Status screen.
 *   In plain words: the list, the search and status filter sent to the server, the empty card with Clear filter, Create tenant for a super administrator only, a refused role and a failed load.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT01-007
 * @subtask  ST-PLT01-007-FE-19
 *
 * Runs against the real console page in a browser; the admin API is stood in for by `page.route`, so no back end is needed.
 */
import { expect, test } from '@playwright/test';
import type { Page } from '@playwright/test';

const json = (status: number, body: unknown) => ({ status, contentType: 'application/json', body: JSON.stringify(body) });
const asRole = (page: Page, role: string) => page.route('**/admin/v1/auth/me', (route) => route.fulfill(json(200, { role })));

const PAGE = '/platform/tenants';
const ROW = (n: number, name: string, status = 'active') => ({ id: `a1b2c3d4-0000-4000-8000-00000000000${n}`, display_no: n, name, short_code: `T${n}`, status, delivery_type: n % 2 ? 'cloud_hosted' : 'on_premise', region: null, primary_contact: 'x', created_at: '2026-12-01T00:00:00Z' });

test.describe('Tenant List and Status', () => {
  test('TC-PLT01-007-J20: the list shows name, code, delivery and status', async ({ page }) => {
    // @tc TC-PLT01-007-J20
    await asRole(page, 'platform_super_admin');
    await page.route('**/admin/v1/tenants?*', (route) => route.fulfill(json(200, { items: [ROW(1, 'Alpha Industries'), ROW(2, 'Beta Works', 'suspended')], total: 2, offset: 0, limit: 25 })));
    await page.goto(PAGE);
    await expect(page.getByRole('heading', { name: 'Tenant List and Status', level: 1 })).toBeVisible();
    await expect(page.getByTestId('tenant-row')).toHaveCount(2);
    await expect(page.getByTestId('tenant-row').first()).toContainText('TEN-001');
    await expect(page.getByTestId('tenant-row').nth(1)).toContainText('Suspended');
    await expect(page.getByTestId('total')).toHaveText('2 tenants');
    await page.screenshot({ path: 'tests/screenshots/tenant-list-j20-list.png' });
  });

  test('TC-PLT01-007-J21: the search and the status go to the server and an empty answer offers Clear filter', async ({ page }) => {
    // @tc TC-PLT01-007-J21
    await asRole(page, 'platform_super_admin');
    const seen: string[] = [];
    await page.route('**/admin/v1/tenants?*', (route) => {
      const url = new URL(route.request().url());
      seen.push(url.search);
      const empty = url.searchParams.get('q') === 'zzz';
      return route.fulfill(json(200, { items: empty ? [] : [ROW(1, 'Alpha Industries')], total: empty ? 0 : 1, offset: 0, limit: 25 }));
    });
    await page.goto(PAGE);
    await expect(page.getByTestId('tenant-row')).toHaveCount(1);
    await page.getByLabel('Search tenants').fill('zzz');
    await expect(page.getByTestId('empty')).toContainText('No tenants found');
    await page.screenshot({ path: 'tests/screenshots/tenant-list-j21-empty.png' });
    expect(seen.some((s) => s.includes('q=zzz'))).toBe(true);
    await page.getByRole('button', { name: 'Clear filter' }).click();
    await expect(page.getByTestId('tenant-row')).toHaveCount(1);
    await page.getByLabel('Status').selectOption('suspended');
    await expect.poll(() => seen.some((s) => s.includes('status=suspended'))).toBe(true);
  });

  test('TC-PLT01-007-J22: Create tenant shows for a super administrator and opens the create page', async ({ page }) => {
    // @tc TC-PLT01-007-J22
    await asRole(page, 'platform_super_admin');
    await page.route('**/admin/v1/tenants?*', (route) => route.fulfill(json(200, { items: [], total: 0, offset: 0, limit: 25 })));
    await page.goto(PAGE);
    await page.getByTestId('create-tenant').click();
    await expect(page).toHaveURL(/\/tenants\/createtenant$/);
  });

  test('TC-PLT01-007-J23: support sees the list with the view-only note and no Create tenant', async ({ page }) => {
    // @tc TC-PLT01-007-J23
    await asRole(page, 'platform_support');
    await page.route('**/admin/v1/tenants?*', (route) => route.fulfill(json(200, { items: [ROW(1, 'Alpha Industries')], total: 1, offset: 0, limit: 25 })));
    await page.goto(PAGE);
    await expect(page.getByTestId('view-only')).toBeVisible();
    await expect(page.getByTestId('create-tenant')).toHaveCount(0);
  });

  test('TC-PLT01-007-E20: a refused role and a failed load each show their own message', async ({ page }) => {
    // @tc TC-PLT01-007-E20
    await asRole(page, 'tenant_admin');
    await page.route('**/admin/v1/tenants?*', (route) => route.fulfill(json(403, { request_id: 'r', outcome: 'error', data: null, error: { code: 'FORBIDDEN', message: 'x', hint: null } })));
    await page.goto(PAGE);
    await expect(page.getByTestId('forbidden')).toBeVisible();
    await page.unroute('**/admin/v1/tenants?*');
    await page.route('**/admin/v1/tenants?*', (route) => route.fulfill(json(500, { error: 'x' })));
    await page.reload();
    await expect(page.getByTestId('load-failed')).toBeVisible();
  });
});
