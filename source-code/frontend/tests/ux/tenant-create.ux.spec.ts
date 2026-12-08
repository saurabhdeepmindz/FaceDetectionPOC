/**
 * @file     tests/ux/tenant-create.ux.spec.ts
 * @module   Tenant administration
 * @description
 *   UX checks of the Create Tenant screen against the high-fidelity page HF-PLT-05.
 *   In plain words: four section cards, the heading and intro, the primary button, the danger banners.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-01
 * @lld-file docs/modules/PLT/lld/EPIC-PLT-01/LLD-EPIC-PLT-01-tenant-onboarding-and-lifecycle-v0.1.md
 * @pseudo-source docs/modules/PLT/lld/EPIC-PLT-01/pseudo-code/tests/ux/tenant-create.ux.spec.ts
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT01-010
 * @subtask  ST-PLT01-010-FE-09
 *
 * Runs against the real console page in a browser; the admin API is stood in for by `page.route`, so no back end is needed.
 */
import { expect, test } from '@playwright/test';

const PAGE = '/tenants/createtenant';

test.describe('UX of the Create Tenant page', () => {
  test('UX-PLT-05-main: heading, intro, four section cards and a primary button', async ({ page }) => {
    // @tc UX-PLT-05-main
    await page.goto(PAGE);
    await expect(page.getByRole('heading', { name: 'Create Tenant', level: 1 })).toBeVisible();
    await expect(page.getByText('The first administrator receives a one-time invitation.')).toBeVisible();
    await expect(page.locator('form .card')).toHaveCount(4);
    const sections = await page.locator('form .card h2').allTextContents();
    expect(sections).toEqual(['Company', 'Delivery', 'Starting limits', 'First administrator']);
    const primary = page.getByRole('button', { name: 'Create tenant' });
    expect(await primary.evaluate((el) => el.className)).toContain('btn-primary');
    expect(Number(await page.getByRole('heading', { name: 'Create Tenant' }).evaluate((el) => getComputedStyle(el).fontWeight))).toBeGreaterThanOrEqual(600);
    await expect(page.getByLabel(/Requests per minute/)).toHaveValue('60');
    await expect(page.getByLabel(/Monthly check allowance/)).toHaveValue('300000');
    await page.screenshot({ path: 'tests/screenshots/ux-plt-05-main.png', fullPage: true });
  });

  test('UX-PLT-05-validation-errors: a danger banner above the form and red messages under the fields', async ({ page }) => {
    // @tc UX-PLT-05-validation-errors
    await page.goto(PAGE);
    await page.getByRole('button', { name: 'Create tenant' }).click();
    const banner = page.getByTestId('create-tenant-banner');
    await expect(banner).toBeVisible();
    expect(await banner.evaluate((el) => getComputedStyle(el).backgroundColor)).toBe('rgb(253, 236, 236)'); // --danger-50
    const bannerY = (await banner.boundingBox())?.y ?? 0;
    const formY = (await page.locator('form').boundingBox())?.y ?? 0;
    expect(bannerY).toBeLessThan(formY);
    await expect(page.locator('.field.invalid')).toHaveCount(5);
    await page.screenshot({ path: 'tests/screenshots/ux-plt-05-validation-errors.png', fullPage: true });
  });

  test('UX-PLT-05-duplicate-short-code: the banner and a message under Short code', async ({ page }) => {
    // @tc UX-PLT-05-duplicate-short-code
    await page.route('**/admin/v1/tenants', (route) =>
      route.fulfill({ status: 409, contentType: 'application/json', body: JSON.stringify({ request_id: 'r1', outcome: 'error', data: null, error: { code: 'SHORT_CODE_IN_USE', message: 'x', hint: 'Used by ABC Industries.' } }) }),
    );
    await page.goto(PAGE);
    await page.getByLabel(/Company name/).fill('Beta');
    await page.getByLabel(/Short code/).fill('ABCIND');
    await page.getByLabel(/Primary contact/).fill('R');
    await page.getByLabel(/First administrator, name/).fill('Asha');
    await page.getByLabel(/First administrator, e-mail/).fill('asha@example.com');
    await page.getByRole('button', { name: 'Create tenant' }).click();
    await expect(page.getByTestId('create-tenant-banner')).toContainText('Short code already in use');
    await expect(page.locator('.field.invalid')).toHaveCount(1);
    await expect(page.locator('.field.invalid .err')).toContainText('already used by ABC Industries');
    await page.screenshot({ path: 'tests/screenshots/ux-plt-05-duplicate-short-code.png', fullPage: true });
  });
});
