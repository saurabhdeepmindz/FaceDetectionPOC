/**
 * @file     tests/ux/sign-in.ux.spec.ts
 * @module   Sign-in
 * @description
 *   Administrator enters username and password on the sign-in page.
 *   In plain words: the look of the two states of the page, checked against the high-fidelity tokens.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
 * @pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/tests/ux/sign-in.ux.spec.ts
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-015
 * @subtask  ST-LGN01-015-FE-24
 * @contract C-LGN01-01
 *
 * Runs against the real console page in a browser; the admin API is stood in for by `page.route`, so no back end is needed.
 */
import { expect, test } from '@playwright/test';

test.describe('UX of the sign-in page', () => {
  test('UX-LGN-01-main: card, heading, steps and the primary button follow the HF look', async ({ page }) => {
    // @tc UX-LGN-01-main
    await page.goto('/login');
    const card = page.locator('.card');
    await expect(card).toBeVisible();
    const box = await card.boundingBox();
    expect(box?.width).toBeLessThanOrEqual(440);
    const h1 = await page.getByRole('heading', { name: 'Sign in' }).evaluate((el) => getComputedStyle(el).fontWeight);
    expect(Number(h1)).toBeGreaterThanOrEqual(600);
    await expect(page.locator('.steps span.on')).toHaveText('1 \u00b7 Username and password');
    const full = await page.getByRole('button', { name: 'Continue' }).evaluate((el) => el.getBoundingClientRect().width);
    expect(full).toBeGreaterThan(300);
    await page.screenshot({ path: 'tests/screenshots/ux-lgn-01-main.png' });
  });

  test('UX-LGN-01-sign-in-error: the refusal is a danger box above the fields', async ({ page }) => {
    // @tc UX-LGN-01-sign-in-error
    await page.route('**/admin/v1/auth/login', (route) =>
      route.fulfill({ status: 401, contentType: 'application/json', body: JSON.stringify({ code: 'INVALID_CREDENTIALS', attempts_left: 3 }) }),
    );
    await page.goto('/login');
    await page.getByLabel('Username').fill('meera');
    await page.getByLabel('Password').fill('wrong-password-1');
    await page.getByRole('button', { name: 'Continue' }).click();
    const alert = page.getByTestId('sign-in-error');
    await expect(alert).toBeVisible();
    expect(await alert.evaluate((el) => getComputedStyle(el).backgroundColor)).toBe('rgb(253, 236, 236)'); // --danger-50
    const alertBottom = (await alert.boundingBox())?.y ?? 0;
    const fieldTop = (await page.getByLabel('Username').boundingBox())?.y ?? 0;
    expect(alertBottom).toBeLessThan(fieldTop);
    await page.screenshot({ path: 'tests/screenshots/ux-lgn-01-sign-in-error.png' });
  });
});
