/**
 * @file     tests/ux/sites.ux.spec.ts
 * @module   Sites
 * @description
 *   UX tests of the Sites and Groups page: look and place.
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

test.describe('UX of the Sites and Groups page', () => {
  test('UX-TEN-04-sites: five columns, the add form above the table, a primary Add and outline row buttons', async ({ page }) => {
    // @tc UX-TEN-04-sites
    await asRole(page, 'tenant_admin');
    await page.route('**/admin/v1/sites', (route) => route.fulfill(json(200, { items: [{ site_id: ID, name: 'Main gate', state: 'active', employee_count: 3 }] })));
    await page.goto('/sites');
    await expect(page.locator('th')).toHaveText(['Name', 'Group ID', 'Employees', 'State', 'Action']);
    const add = page.getByRole('button', { name: 'Add', exact: true });
    expect(await add.evaluate((el) => getComputedStyle(el).backgroundColor)).toBe('rgb(0, 100, 107)');
    for (const name of ['Rename', 'Deactivate']) {
      expect(await page.getByRole('button', { name }).evaluate((el) => getComputedStyle(el).backgroundColor)).not.toBe('rgb(0, 100, 107)');
    }
    const form = await page.getByTestId('site-form').boundingBox();
    const table = await page.locator('table').boundingBox();
    expect(form && table && form.y + form.height <= table.y).toBe(true);
    expect(await page.locator('.badge').first().evaluate((el) => getComputedStyle(el).backgroundColor)).not.toBe('rgba(0, 0, 0, 0)');
    await page.screenshot({ path: 'tests/screenshots/ux-ten-04-sites.png' });
  });
});
