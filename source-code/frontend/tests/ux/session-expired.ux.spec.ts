/**
 * @file     tests/ux/session-expired.ux.spec.ts
 * @module   Session
 * @description
 *   Signed-out administrator sees the Session ended page and returns to the same page.
 *   In plain words: the look of the Session ended page, checked against the high-fidelity tokens.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
 * @pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/tests/ux/session-expired.ux.spec.ts
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-021
 * @subtask  ST-LGN01-021-FE-08
 */
import { expect, test } from '@playwright/test';

test.describe('UX of the session ended page', () => {
  test('UX-LGN-01-session-expired: a warning box with the idle time, and one full-width primary button', async ({ page }) => {
    // @tc UX-LGN-01-session-expired
    await page.goto('/session-ended?idle_minutes=15');
    const warning = page.getByTestId('session-expired').getByRole('alert');
    await expect(warning).toContainText('You were signed out after 15 minutes of inactivity');
    expect(await warning.evaluate((el) => getComputedStyle(el).backgroundColor)).not.toBe('rgba(0, 0, 0, 0)');
    const button = page.getByRole('button', { name: 'Sign in again' });
    expect(await button.evaluate((el) => getComputedStyle(el).backgroundColor)).toBe('rgb(0, 100, 107)'); // --primary-600
    const [b, c] = [await button.boundingBox(), await page.locator('.card').boundingBox()];
    expect((b?.width ?? 0) / (c?.width ?? 1)).toBeGreaterThan(0.85);
    await expect(page.getByText(/Demo accounts/)).toHaveCount(0);
    await page.screenshot({ path: 'tests/screenshots/ux-lgn-01-session-expired.png' });
  });
});
