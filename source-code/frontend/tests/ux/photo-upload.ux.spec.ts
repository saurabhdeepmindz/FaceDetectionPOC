/**
 * @file     tests/ux/photo-upload.ux.spec.ts
 * @module   Photo upload
 * @description
 *   Look-and-place test of the Employee Photo Upload page.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-03
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN03-005
 * @subtask  ST-TEN03-005-FE-07
 *
 * Runs against the real console page in a browser; the admin API is stood in for by `page.route`, so no back end is needed.
 */
import { expect, test } from '@playwright/test';
import type { Page } from '@playwright/test';

const json = (status: number, body: unknown) => ({ status, contentType: 'application/json', body: JSON.stringify(body) });
const asRole = (page: Page, role: string) => page.route('**/admin/v1/auth/me', (route) => route.fulfill(json(200, { role })));

test.describe('UX of the Employee Photo Upload page', () => {
  test('UX-TEN-03-photo-upload: the tabs above the form, the fields in order, a primary Enrol button, and the Many employees tab with its two file choosers', async ({ page }) => {
    // @tc UX-TEN-03-photo-upload
    await asRole(page, 'tenant_admin');
    await page.route('**/admin/v1/sites', (route) => route.fulfill(json(200, { items: [{ site_id: 'grp_main', name: 'Main gate', state: 'active', employee_count: 0 }] })));
    await page.goto('/photo-upload');
    await expect(page.locator('form label')).toHaveText(['Employee ID*', 'Name*', 'Group*', 'Custom details', 'Photo (JPEG or PNG, up to 5 MB)']);
    expect(await page.getByRole('button', { name: 'Enrol employee' }).evaluate((el) => getComputedStyle(el).backgroundColor)).toBe('rgb(0, 100, 107)');
    const tabs = await page.getByTestId('tabs').boundingBox();
    const form = await page.getByTestId('enrol-form').boundingBox();
    expect(tabs && form && tabs.y + tabs.height <= form.y).toBe(true);
    await expect(page.getByRole('tab')).toHaveText(['One employee', 'Many employees']);
    await page.getByRole('tab', { name: 'Many employees' }).click();
    await expect(page.getByTestId('bulk-form').locator('label')).toHaveText(['Photos (JPEG or PNG)', 'List (CSV file)']);
    expect(await page.getByRole('button', { name: 'Start upload' }).evaluate((el) => getComputedStyle(el).backgroundColor)).toBe('rgb(0, 100, 107)');
    await page.screenshot({ path: 'tests/screenshots/ux-ten-03-photo-upload.png' });
  });
});
