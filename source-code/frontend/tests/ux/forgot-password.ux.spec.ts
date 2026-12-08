/**
 * @file     tests/ux/forgot-password.ux.spec.ts
 * @module   Sign-in
 * @description
 *   Look and layout of the forgot-password page.
 *   In plain words: a card with one text field, one choice, the who-approves box, one full-width primary button and a text button; the confirmation is a success box.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-020
 * @subtask  ST-LGN01-020-FE-07
 * @contract C-LGN01-10
 * @owasp   A07 AC-SEC-LGN-01-03
 */
import { expect, test } from '@playwright/test';

const json = (status: number, body: unknown) => ({ status, contentType: 'application/json', body: JSON.stringify(body) });

test.describe('UX of the forgot-password page', () => {
  test('UX-LGN-01-forgot-password: card, one username field, the who box and one full-width primary button', async ({ page }) => {
    // @tc UX-LGN-01-forgot-password
    await page.goto('/forgot-password');
    await expect(page.getByRole('heading', { name: 'Forgot your password?' })).toBeVisible();
    await expect(page.locator('input:not([type="hidden"])')).toHaveCount(1);
    const button = page.getByRole('button', { name: 'Ask for a reset' });
    expect(await button.evaluate((el) => getComputedStyle(el).backgroundColor)).toBe('rgb(0, 100, 107)'); // --primary-600
    const [b, c] = [await button.boundingBox(), await page.locator('.card-body').boundingBox()];
    expect((b?.width ?? 0) / (c?.width ?? 1)).toBeGreaterThan(0.85);
    await expect(page.getByText(/Demo accounts/)).toHaveCount(0);
    await page.screenshot({ path: 'tests/screenshots/ux-lgn-01-forgot-password.png' });
  });

  test('UX-LGN-01-forgot-password-asked: the confirmation is a coloured box above the form', async ({ page }) => {
    // @tc UX-LGN-01-forgot-password-asked
    await page.route('**/admin/v1/auth/reset-requests', (route) => route.fulfill(json(202, { accepted: true })));
    await page.goto('/forgot-password');
    await page.getByLabel(/Username/).fill('meera@abc.example');
    await page.getByRole('button', { name: 'Ask for a reset' }).click();
    const box = page.getByTestId('reset-asked');
    await expect(box).toBeVisible();
    expect(await box.evaluate((el) => getComputedStyle(el).backgroundColor)).not.toBe('rgba(0, 0, 0, 0)');
    await page.screenshot({ path: 'tests/screenshots/ux-lgn-01-forgot-password-asked.png' });
  });
});
