/**
 * @file     tests/ux/code-step.ux.spec.ts
 * @module   Sign-in
 * @description
 *   Administrator enters the six-digit code and signs in.
 *   In plain words: the look of the code step and of its wrong-code state, checked against the high-fidelity tokens.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
 * @pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/tests/ux/code-step.ux.spec.ts
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-016
 * @subtask  ST-LGN01-016-FE-07
 */
import { expect, test, type Page } from '@playwright/test';

async function toCodeStep(page: Page, wrong = false) {
  await page.route('**/admin/v1/auth/login', (route) => route.fulfill({ status: 200, contentType: 'application/json', body: JSON.stringify({ mfa_required: true }) }));
  await page.route('**/admin/v1/auth/code', (route) =>
    route.fulfill({ status: 401, contentType: 'application/json', body: JSON.stringify({ code: 'INVALID_CODE', attempts_left: 3 }) }),
  );
  await page.goto('/login');
  await page.getByLabel('Username').fill('meera');
  await page.getByLabel('Password').fill('a-long-secret-1');
  await page.getByRole('button', { name: 'Continue' }).click();
  await expect(page.getByRole('heading', { name: 'Enter your code' })).toBeVisible();
  if (wrong) {
    await page.getByLabel(/Six-digit code/).fill('000000');
    await page.getByRole('button', { name: 'Sign in' }).click();
  }
}

test.describe('UX of the code step', () => {
  test('UX-LGN-01-code-step: step 2 is marked, the field is full width and the links are text buttons', async ({ page }) => {
    // @tc UX-LGN-01-code-step
    await toCodeStep(page);
    await expect(page.locator('.steps span.on')).toHaveText('2 · Code');
    const field = await page.getByLabel(/Six-digit code/).boundingBox();
    const card = await page.locator('.card').boundingBox();
    expect((field?.width ?? 0) / (card?.width ?? 1)).toBeGreaterThan(0.8);
    const back = page.getByRole('button', { name: 'Back' });
    expect(await back.evaluate((el) => el.className)).toContain('btn-text');
    await page.screenshot({ path: 'tests/screenshots/ux-lgn-01-code-step.png' });
  });

  test('UX-LGN-01-code-step-error: the wrong-code box is a danger box above the field, with the attempts left under it', async ({ page }) => {
    // @tc UX-LGN-01-code-step-error
    await toCodeStep(page, true);
    const box = page.getByTestId('code-error');
    await expect(box).toBeVisible();
    expect(await box.evaluate((el) => getComputedStyle(el).backgroundColor)).toBe('rgb(253, 236, 236)');
    const boxY = (await box.boundingBox())?.y ?? 0;
    const fieldY = (await page.getByLabel(/Six-digit code/).boundingBox())?.y ?? 0;
    const attemptsY = (await page.getByTestId('attempts-left').boundingBox())?.y ?? 0;
    expect(boxY).toBeLessThan(attemptsY);
    expect(attemptsY).toBeLessThan(fieldY);
    await page.screenshot({ path: 'tests/screenshots/ux-lgn-01-code-step-error.png' });
  });
});
