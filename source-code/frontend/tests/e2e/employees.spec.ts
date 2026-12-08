/**
 * @file     tests/e2e/employees.spec.ts
 * @module   Employees
 * @description
 *   Browser tests of the Employee List page.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-02
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN02-005, US-TEN02-006, US-TEN02-007, US-TEN02-009
 * @subtask  ST-TEN02-005-FE-07
 *
 * Runs against the real console page in a browser; the admin API is stood in for by `page.route`, so no back end is needed.
 */
import { expect, test } from '@playwright/test';
import type { Page } from '@playwright/test';

const json = (status: number, body: unknown) => ({ status, contentType: 'application/json', body: JSON.stringify(body) });
const asRole = (page: Page, role: string) => page.route('**/admin/v1/auth/me', (route) => route.fulfill(json(200, { role })));
const ID = '11111111-1111-4111-8111-111111111111';
const ID2 = '22222222-2222-4222-8222-222222222222';
const emp = (over: Record<string, unknown> = {}) => ({ id: ID, employee_id: 'E-1001', name: 'Asha Rao', group_id: 'grp_main', group_name: 'Main gate', active: true, has_face_data: true, custom_details: 'Night shift', version: 'v1', ...over });
const GROUPS = { items: [{ site_id: 'grp_main', name: 'Main gate', state: 'active', employee_count: 2 }, { site_id: 'grp_two', name: 'Back office', state: 'active', employee_count: 0 }] };
const stubGroups = (page: Page) => page.route('**/admin/v1/sites', (route) => route.fulfill(json(200, GROUPS)));
const conflict = (hint: string) => json(409, { request_id: 'r', outcome: 'error', data: null, error: { code: 'CONFLICT', message: 'x', hint } });

test.describe('Employee list', () => {
  test('TC-TEN02-005-J30: a tenant administrator sees the people with the change buttons and no face data', async ({ page }) => {
    // @tc TC-TEN02-005-J30
    await asRole(page, 'tenant_admin');
    await stubGroups(page);
    await page.route('**/admin/v1/employees?*', (route) => route.fulfill(json(200, { items: [emp(), emp({ id: ID2, employee_id: 'E-1002', name: 'Bilal Khan', active: false, has_face_data: false, custom_details: '' })], next_cursor: null })));
    await page.goto('/employees');
    await expect(page.getByRole('heading', { name: 'Employee List', level: 1 })).toBeVisible();
    await expect(page.getByTestId('employee-row')).toHaveCount(2);
    await expect(page.getByTestId('employee-row').first()).toContainText('Main gate');
    await expect(page.getByRole('button', { name: 'Deactivate' })).toHaveCount(1);
    await expect(page.getByRole('button', { name: 'Activate', exact: true })).toHaveCount(1);
    await page.screenshot({ path: 'tests/screenshots/employees-j30-list.png' });
  });

  test('TC-TEN02-009-J31: a viewer reads and searches but has no change button', async ({ page }) => {
    // @tc TC-TEN02-009-J31
    await asRole(page, 'tenant_viewer');
    await stubGroups(page);
    await page.route('**/admin/v1/employees?*', (route) => route.fulfill(json(200, { items: [emp()], next_cursor: null })));
    await page.goto('/employees');
    await expect(page.getByTestId('employee-row')).toHaveCount(1);
    await expect(page.getByRole('button', { name: 'Edit' })).toHaveCount(0);
    await expect(page.getByRole('button', { name: 'Search' })).toBeVisible();
    await expect(page.locator('th')).toHaveText(['Employee ID', 'Name', 'Group', 'Face data', 'State']);
    await page.screenshot({ path: 'tests/screenshots/employees-j31-viewer.png' });
  });

  test('TC-TEN02-005-J32: search and filters go to the server together and the list is replaced', async ({ page }) => {
    // @tc TC-TEN02-005-J32
    await asRole(page, 'tenant_admin');
    await stubGroups(page);
    const urls: string[] = [];
    await page.route('**/admin/v1/employees?*', (route) => {
      urls.push(route.request().url());
      const q = new URL(route.request().url()).searchParams.get('q');
      return route.fulfill(json(200, { items: q ? [emp({ name: 'Match' })] : [emp(), emp({ id: ID2, employee_id: 'E-1002', name: 'Bilal Khan' })], next_cursor: null }));
    });
    await page.goto('/employees');
    await expect(page.getByTestId('employee-row')).toHaveCount(2);
    await page.getByLabel(/^Search/).fill('mat');
    await page.getByLabel('State').selectOption('active');
    await page.getByLabel('Group').selectOption('grp_two');
    await page.getByLabel('Sort').selectOption('name:desc');
    await page.getByRole('button', { name: 'Search' }).click();
    await expect(page.getByTestId('employee-row')).toHaveCount(1);
    const last = new URL(urls[urls.length - 1]).searchParams;
    expect([last.get('q'), last.get('state'), last.get('group_id'), last.get('sort'), last.get('order'), last.get('cursor')]).toEqual(['mat', 'active', 'grp_two', 'name', 'desc', null]);
    await page.screenshot({ path: 'tests/screenshots/employees-j32-search.png' });
  });

  test('TC-TEN02-005-J33: Show more adds the next page after the first', async ({ page }) => {
    // @tc TC-TEN02-005-J33
    await asRole(page, 'tenant_admin');
    await stubGroups(page);
    await page.route('**/admin/v1/employees?*', (route) => {
      const cursor = new URL(route.request().url()).searchParams.get('cursor');
      return route.fulfill(json(200, cursor ? { items: [emp({ id: ID2, employee_id: 'E-1002', name: 'Bilal Khan' })], next_cursor: null } : { items: [emp()], next_cursor: 'CUR1' }));
    });
    await page.goto('/employees');
    await expect(page.getByTestId('employee-row')).toHaveCount(1);
    await page.getByRole('button', { name: 'Show more' }).click();
    await expect(page.getByTestId('employee-row')).toHaveCount(2);
    await expect(page.getByRole('button', { name: 'Show more' })).toHaveCount(0);
  });

  test('TC-TEN02-006-J34: edit sends the new values with the version and shows the saved row', async ({ page }) => {
    // @tc TC-TEN02-006-J34
    await asRole(page, 'tenant_admin');
    await stubGroups(page);
    await page.route('**/admin/v1/employees?*', (route) => route.fulfill(json(200, { items: [emp()], next_cursor: null })));
    const bodies: unknown[] = [];
    await page.route(`**/admin/v1/employees/${ID}`, (route) => {
      bodies.push(route.request().postDataJSON());
      return route.fulfill(json(200, emp({ name: 'Asha R. Rao', group_id: 'grp_two', group_name: 'Back office', version: 'v2' })));
    });
    await page.goto('/employees');
    await page.getByRole('button', { name: 'Edit' }).click();
    await page.getByLabel(/^Name/).fill('Asha R. Rao');
    await page.locator(`#g-${ID}`).selectOption('grp_two');
    await page.getByRole('button', { name: 'Save' }).click();
    await expect(page.getByTestId('employee-change-edited')).toContainText('face data was not touched');
    await expect(page.getByTestId('employee-row')).toContainText('Back office');
    expect(bodies).toEqual([{ name: 'Asha R. Rao', group_id: 'grp_two', custom_details: 'Night shift', version: 'v1' }]);
    await page.screenshot({ path: 'tests/screenshots/employees-j34-edited.png' });
  });

  test('TC-TEN02-006-E30: a person changed by someone else shows the reload message', async ({ page }) => {
    // @tc TC-TEN02-006-E30
    await asRole(page, 'tenant_admin');
    await stubGroups(page);
    await page.route('**/admin/v1/employees?*', (route) => route.fulfill(json(200, { items: [emp()], next_cursor: null })));
    await page.route(`**/admin/v1/employees/${ID}`, (route) => route.fulfill(conflict('changed')));
    await page.goto('/employees');
    await page.getByRole('button', { name: 'Edit' }).click();
    await page.getByRole('button', { name: 'Save' }).click();
    await expect(page.getByTestId('employee-change-changed')).toContainText('changed by someone else');
    await expect(page.getByTestId('employee-row')).toContainText('Asha Rao');
  });

  test('TC-TEN02-007-J35: deactivate then activate keep the row and say the face data is kept', async ({ page }) => {
    // @tc TC-TEN02-007-J35
    await asRole(page, 'tenant_admin');
    await stubGroups(page);
    await page.route('**/admin/v1/employees?*', (route) => route.fulfill(json(200, { items: [emp()], next_cursor: null })));
    const bodies: unknown[] = [];
    await page.route(`**/admin/v1/employees/${ID}`, (route) => {
      const body = route.request().postDataJSON() as { state: string };
      bodies.push(body);
      return route.fulfill(json(200, emp({ active: body.state === 'active' })));
    });
    await page.goto('/employees');
    await page.getByRole('button', { name: 'Deactivate' }).click();
    await expect(page.getByTestId('employee-change-deactivated')).toContainText('face data is kept');
    await expect(page.getByTestId('employee-row')).toContainText('Deactivated');
    await expect(page.getByTestId('employee-row')).toContainText('Yes');
    await page.screenshot({ path: 'tests/screenshots/employees-j35-deactivated.png' });
    await page.getByRole('button', { name: 'Activate', exact: true }).click();
    await expect(page.getByTestId('employee-change-activated')).toBeVisible();
    expect(bodies).toEqual([{ state: 'deactivated' }, { state: 'active' }]);
  });

  test('TC-TEN02-005-E31: an ended session opens the Session ended page', async ({ page }) => {
    // @tc TC-TEN02-005-E31
    await asRole(page, 'tenant_admin');
    await stubGroups(page);
    await page.route('**/admin/v1/employees?*', (route) => route.fulfill(json(401, { request_id: 'r', outcome: 'error', data: null, error: { code: 'unauthorized', message: 'x', hint: null } })));
    await page.goto('/employees');
    await expect(page).toHaveURL(/session-ended\?return_to=%2Femployees/);
  });
});
