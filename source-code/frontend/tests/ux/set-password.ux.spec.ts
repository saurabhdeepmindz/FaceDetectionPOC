/**
 * @file     tests/ux/set-password.ux.spec.ts
 * @module   Sign-in
 * @description
 *   UX tests of the set-password page against the high-fidelity page.
 *   In plain words: the heading, the two password fields, the rule line and the full-width primary button look as in the HF page; the invalid-link notice is a warning box without a form.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
 * @pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/tests/ux/set-password.ux.spec.ts
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-018
 * @subtask  ST-LGN01-018-FE-10
 * @contract C-LGN01-06
 * @owasp   A07 AC-SEC-LGN-01-06
 */
import { expect, test } from '@playwright/test';

const TOKEN = 'Zx9_-'.repeat(9);
const json = (status: number, body: unknown) => ({ status, contentType: 'application/json', body: JSON.stringify(body) });

test.describe('UX of the set-password page', () => {
  test('UX-LGN-01-set-password: card, two new-password fields, rule line and one full-width primary button', async ({ page }) => {
    // @tc UX-LGN-01-set-password
    await page.route('**/admin/v1/auth/link/check', (route) => route.fulfill(json(200, { purpose: 'invitation', next_step: 'set_password' })));
    await page.goto(`/set-password?token=${TOKEN}`);
    await expect(page.getByRole('heading', { name: 'Set your password' })).toBeVisible();
    const fields = page.locator('input[type="password"]');
    await expect(fields).toHaveCount(2);
    for (const field of await fields.all()) await expect(field).toHaveAttribute('autocomplete', 'new-password');
    const button = page.getByRole('button', { name: 'Set password and continue' });
    expect(await button.evaluate((el) => getComputedStyle(el).backgroundColor)).toBe('rgb(0, 100, 107)'); // --primary-600
    const [b, c] = [await button.boundingBox(), await page.locator('.card-body').boundingBox()];
    expect((b?.width ?? 0) / (c?.width ?? 1)).toBeGreaterThan(0.85); // the full width of the card body, whatever its padding
    await expect(page.getByText('At least 12 characters with a letter and a digit.')).toBeVisible();
    await expect(page.getByText(/Demo accounts/)).toHaveCount(0);
    await page.screenshot({ path: 'tests/screenshots/ux-lgn-01-set-password.png' });
  });

  test('UX-LGN-01-set-password-invalid: a warning box with the one text and no form', async ({ page }) => {
    // @tc UX-LGN-01-set-password-invalid
    await page.route('**/admin/v1/auth/link/check', (route) => route.fulfill(json(410, { request_id: 'r', outcome: 'error', data: null, error: { code: 'LINK_INVALID', message: 'x', hint: null } })));
    await page.goto(`/set-password?token=${TOKEN}`);
    const warning = page.getByTestId('link-invalid');
    await expect(warning).toContainText('This link is no longer valid');
    expect(await warning.evaluate((el) => getComputedStyle(el).backgroundColor)).not.toBe('rgba(0, 0, 0, 0)');
    await expect(page.locator('input')).toHaveCount(0);
    await page.screenshot({ path: 'tests/screenshots/ux-lgn-01-set-password-invalid.png' });
  });
});
