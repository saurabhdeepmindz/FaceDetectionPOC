/**
 * @file     tests/e2e/sites.spec.ts
 * @module   Sites
 * @description
 *   Browser tests of the Sites and Groups page.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-04
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN04-006, US-TEN04-007, US-TEN04-008, US-TEN04-009, US-TEN04-010
 * @subtask  ST-TEN04-006-FE-07
 *
 * Runs against the real console page in a browser; the admin API is stood in for by `page.route`, so no back end is needed.
 */
import { expect, test } from '@playwright/test';
import type { Page } from '@playwright/test';

const json = (status: number, body: unknown) => ({ status, contentType: 'application/json', body: JSON.stringify(body) });
const asRole = (page: Page, role: string) => page.route('**/admin/v1/auth/me', (route) => route.fulfill(json(200, { role })));
const ID = 'grp_0123456789abcdef0123';
const ID2 = 'grp_aaaaaaaaaaaaaaaaaaaa';
const site = (over: Record<string, unknown> = {}) => ({ site_id: ID, name: 'Main gate', state: 'active', employee_count: 212, ...over });
const conflict = (hint: string) => json(409, { request_id: 'r', outcome: 'error', data: null, error: { code: 'CONFLICT', message: 'x', hint } });

test.describe('Sites and groups', () => {
  test('TC-TEN04-006-J30: a tenant administrator sees the entries with their counts and the change buttons', async ({ page }) => {
    // @tc TC-TEN04-006-J30
    await asRole(page, 'tenant_admin');
    await page.route('**/admin/v1/sites', (route) => route.fulfill(json(200, { items: [site(), site({ site_id: ID2, name: 'Annex', state: 'deactivated', employee_count: 4 })] })));
    await page.goto('/sites');
    await expect(page.getByRole('heading', { name: 'Sites and Groups', level: 1 })).toBeVisible();
    await expect(page.getByTestId('site-row')).toHaveCount(2);
    await expect(page.getByTestId('site-row').first()).toContainText('212');
    await expect(page.getByRole('button', { name: 'Deactivate' })).toHaveCount(1);
    await expect(page.getByRole('button', { name: 'Activate', exact: true })).toHaveCount(1);
    await page.screenshot({ path: 'tests/screenshots/sites-j30-list.png' });
  });

  test('TC-TEN04-010-J31: a viewer reads the list and has no form and no change buttons', async ({ page }) => {
    // @tc TC-TEN04-010-J31
    await asRole(page, 'tenant_viewer');
    await page.route('**/admin/v1/sites', (route) => route.fulfill(json(200, { items: [site()] })));
    await page.goto('/sites');
    await expect(page.getByTestId('site-row')).toHaveCount(1);
    await expect(page.getByTestId('site-form')).toHaveCount(0);
    await expect(page.getByRole('button', { name: 'Rename' })).toHaveCount(0);
    await expect(page.locator('th')).toHaveText(['Name', 'Group ID', 'Employees', 'State']);
    await page.screenshot({ path: 'tests/screenshots/sites-j31-viewer.png' });
  });

  test('TC-TEN04-007-J32: adding sends the name with an Idempotency-Key and the list shows the new entry', async ({ page }) => {
    // @tc TC-TEN04-007-J32
    await asRole(page, 'tenant_admin');
    let made = false;
    const seen: { body: unknown; key: string; console: string }[] = [];
    await page.route('**/admin/v1/sites', async (route) => {
      if (route.request().method() === 'POST') {
        made = true;
        const h = route.request().headers();
        seen.push({ body: route.request().postDataJSON(), key: h['idempotency-key'], console: h['x-fdapi-console'] });
        return route.fulfill(json(201, site({ employee_count: 0 })));
      }
      return route.fulfill(json(200, { items: made ? [site({ employee_count: 0 })] : [] }));
    });
    await page.goto('/sites');
    await expect(page.getByTestId('empty')).toBeVisible();
    await page.getByLabel(/^Name/).fill('Main gate');
    await page.getByRole('button', { name: 'Add', exact: true }).click();
    await expect(page.getByTestId('site-added')).toBeVisible();
    await expect(page.getByTestId('site-row')).toHaveCount(1);
    expect(seen).toHaveLength(1);
    expect(seen[0].body).toEqual({ name: 'Main gate' });
    expect(seen[0].key).toMatch(/^site-/);
    expect(seen[0].console).toBe('1');
    await page.screenshot({ path: 'tests/screenshots/sites-j32-added.png' });
  });

  test('TC-TEN04-007-E30: a duplicate name shows its own note', async ({ page }) => {
    // @tc TC-TEN04-007-E30
    await asRole(page, 'tenant_admin');
    await page.route('**/admin/v1/sites', (route) => (route.request().method() === 'POST' ? route.fulfill(conflict('duplicate_name')) : route.fulfill(json(200, { items: [site()] }))));
    await page.goto('/sites');
    await page.getByLabel(/^Name/).fill('main GATE');
    await page.getByRole('button', { name: 'Add', exact: true }).click();
    await expect(page.getByTestId('site-duplicate')).toBeVisible();
  });

  test('TC-TEN04-008-J33: rename sends only the name and says the group id did not change', async ({ page }) => {
    // @tc TC-TEN04-008-J33
    await asRole(page, 'tenant_admin');
    let name = 'Main gate';
    const bodies: unknown[] = [];
    await page.route('**/admin/v1/sites', (route) => route.fulfill(json(200, { items: [site({ name })] })));
    await page.route(`**/admin/v1/sites/${ID}`, (route) => {
      bodies.push(route.request().postDataJSON());
      name = 'North gate';
      return route.fulfill(json(200, site({ name })));
    });
    await page.goto('/sites');
    await page.getByRole('button', { name: 'Rename' }).click();
    await page.getByLabel(/^New name of/).fill('North gate');
    await page.getByRole('button', { name: 'Save' }).click();
    await expect(page.getByTestId('site-change-renamed')).toContainText('group ID did not change');
    await expect(page.getByTestId('site-row')).toContainText('North gate');
    expect(bodies).toEqual([{ name: 'North gate' }]);
  });

  test('TC-TEN04-009-J34: deactivate then activate, with the last-active warning', async ({ page }) => {
    // @tc TC-TEN04-009-J34
    await asRole(page, 'tenant_admin');
    let state = 'active';
    const bodies: unknown[] = [];
    await page.route('**/admin/v1/sites', (route) => route.fulfill(json(200, { items: [site({ state })] })));
    await page.route(`**/admin/v1/sites/${ID}`, (route) => {
      const body = route.request().postDataJSON() as { state: string };
      bodies.push(body);
      state = body.state;
      return route.fulfill(json(200, site({ state })));
    });
    await page.goto('/sites');
    await expect(page.getByText('This is your last active group.')).toBeVisible();
    await page.getByRole('button', { name: 'Deactivate' }).click();
    await expect(page.getByTestId('site-change-deactivated')).toBeVisible();
    await expect(page.getByTestId('site-row')).toContainText('Deactivated');
    await expect(page.getByTestId('site-row')).toContainText('212');
    await page.screenshot({ path: 'tests/screenshots/sites-j34-deactivated.png' });
    await page.getByRole('button', { name: 'Activate', exact: true }).click();
    await expect(page.getByTestId('site-change-activated')).toBeVisible();
    expect(bodies).toEqual([{ state: 'deactivated' }, { state: 'active' }]);
  });

  test('TC-TEN04-006-E31: an ended session opens the Session ended page', async ({ page }) => {
    // @tc TC-TEN04-006-E31
    await asRole(page, 'tenant_admin');
    await page.route('**/admin/v1/sites', (route) => route.fulfill(json(401, { request_id: 'r', outcome: 'error', data: null, error: { code: 'unauthorized', message: 'x', hint: null } })));
    await page.goto('/sites');
    await expect(page).toHaveURL(/session-ended\?return_to=%2Fsites/);
  });
});
