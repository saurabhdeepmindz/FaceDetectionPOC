/**
 * @file     tests/ux/employees.ux.spec.ts
 * @module   Employees
 * @description
 *   UX tests of the Employee List page: look and place.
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

test.describe('UX of the Employee List page', () => {
  test('UX-TEN-02-employees: six columns, the filters above the table, a primary Search and outline row buttons', async ({ page }) => {
    // @tc UX-TEN-02-employees
    await asRole(page, 'tenant_admin');
    await page.route('**/admin/v1/sites', (route) => route.fulfill(json(200, { items: [] })));
    await page.route('**/admin/v1/employees?*', (route) => route.fulfill(json(200, { items: [{ id: ID, employee_id: 'E-1001', name: 'Asha Rao', group_id: 'grp_main', group_name: 'Main gate', active: true, has_face_data: true, custom_details: '', version: 'v1' }], next_cursor: null })));
    await page.goto('/employees');
    await expect(page.locator('th')).toHaveText(['Employee ID', 'Name', 'Group', 'Face data', 'State', 'Action']);
    expect(await page.getByRole('button', { name: 'Search' }).evaluate((el) => getComputedStyle(el).backgroundColor)).toBe('rgb(0, 100, 107)');
    for (const name of ['Edit', 'Deactivate']) {
      expect(await page.getByRole('button', { name }).evaluate((el) => getComputedStyle(el).backgroundColor)).not.toBe('rgb(0, 100, 107)');
    }
    const filters = await page.getByTestId('employee-filters').boundingBox();
    const table = await page.locator('table').boundingBox();
    expect(filters && table && filters.y + filters.height <= table.y).toBe(true);
    expect(await page.locator('.badge').first().evaluate((el) => getComputedStyle(el).backgroundColor)).not.toBe('rgba(0, 0, 0, 0)');
    await page.screenshot({ path: 'tests/screenshots/ux-ten-02-employees.png' });
  });
});
