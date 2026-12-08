/**
 * @file     tests/ux/tenant-created.ux.spec.ts
 * @module   Tenant administration
 * @description
 *   UX checks of the result page after a tenant is created, against the high-fidelity page HF-PLT-05 (state tenant-created) and its not-sent variant.
 *   In plain words: the success box above the card, the next-step dots, the warning box and Send again.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-01
 * @lld-file docs/modules/PLT/lld/EPIC-PLT-01/LLD-EPIC-PLT-01-tenant-onboarding-and-lifecycle-v0.1.md
 * @pseudo-source docs/modules/PLT/lld/EPIC-PLT-01/pseudo-code/tests/ux/tenant-created.ux.spec.ts
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT01-011
 * @subtask  ST-PLT01-011-FE-05
 *
 * Runs against the real console page in a browser; the admin API is stood in for by `page.route`, so no back end is needed.
 */
import { expect, test } from '@playwright/test';
import type { Page } from '@playwright/test';

const CREATED = {
  id: 'a1b2c3d4-0000-4000-8000-000000000008', display_no: 8, name: 'Deccan Auto', short_code: 'DECAUTO', status: 'active', delivery_type: 'cloud_hosted', region: 'ap-south-1',
  primary_contact: 'S', created_at: '2026-12-07T10:00:00+00:00', limits: { requests_per_minute: 60, monthly_allowance: 300000 }, first_admin: { name: 'S', email: 's***@deccanauto.example' }, invitation_sent: true,
};

async function created(page: Page, sent: boolean) {
  await page.route('**/admin/v1/tenants', (route) => route.fulfill({ status: 201, contentType: 'application/json', body: JSON.stringify({ ...CREATED, invitation_sent: sent }) }));
  await page.goto('/tenants/createtenant');
  await page.getByLabel(/Company name/).fill('Deccan Auto');
  await page.getByLabel(/Short code/).fill('DECAUTO');
  await page.getByLabel(/Primary contact/).fill('S');
  await page.getByLabel(/First administrator, name/).fill('S');
  await page.getByLabel(/First administrator, e-mail/).fill('s@deccanauto.example');
  await page.getByRole('button', { name: 'Create tenant' }).click();
  await expect(page.getByTestId('tenant-created')).toBeVisible();
}

test.describe('UX of the tenant created page', () => {
  test('UX-PLT-05-tenant-created: a green box above the Next steps card, the first dots done and green', async ({ page }) => {
    // @tc UX-PLT-05-tenant-created
    await created(page, true);
    const box = page.getByTestId('tenant-created-box');
    expect(await box.evaluate((el) => getComputedStyle(el).backgroundColor)).toBe('rgb(233, 247, 239)'); // --success-50
    const boxY = (await box.boundingBox())?.y ?? 0;
    const cardY = (await page.locator('[data-testid="tenant-created"] .card').boundingBox())?.y ?? 0;
    expect(boxY).toBeLessThan(cardY);
    const dots = page.locator('.tl .dot');
    await expect(dots.nth(0)).toHaveClass(/done/);
    expect(await dots.nth(0).evaluate((el) => getComputedStyle(el).backgroundColor)).toBe('rgb(26, 127, 55)'); // --success-default
    await expect(dots.nth(2)).not.toHaveClass(/done|cur/);
    await page.screenshot({ path: 'tests/screenshots/ux-plt-05-tenant-created.png', fullPage: true });
  });

  test('UX-PLT-05-tenant-created (not sent): an amber box with Send again, and the second step is current', async ({ page }) => {
    // @tc UX-PLT-05-tenant-created
    await created(page, false);
    const warning = page.getByTestId('invitation-not-sent').locator('.alert');
    await expect(warning).toBeVisible();
    expect(await warning.evaluate((el) => getComputedStyle(el).backgroundColor)).toBe('rgb(255, 246, 224)'); // --warning-50
    await expect(page.getByRole('button', { name: 'Send again' })).toBeVisible();
    await expect(page.locator('.tl .dot').nth(1)).toHaveClass(/cur/);
    await expect(page.getByTestId('tenant-created-box')).not.toContainText('An invitation was sent');
    await page.screenshot({ path: 'tests/screenshots/ux-plt-05-tenant-created-not-sent.png', fullPage: true });
  });
});
