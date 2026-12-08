/**
 * @file     tests/ux/second-factor-setup.ux.spec.ts
 * @module   Sign-in
 * @description
 *   UX tests of the second-factor set-up page against the high-fidelity page.
 *   In plain words: the heading, the key box, the six-digit field and the full-width primary button look as in the HF page.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
 * @pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/tests/ux/second-factor-setup.ux.spec.ts
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-019
 * @subtask  ST-LGN01-019-FE-08
 * @contract C-LGN01-08
 */
import { expect, test } from '@playwright/test';

const SEED = 'JBSWY3DPEHPK3PXP';

test.describe('UX of the second-factor set-up page', () => {
  test('UX-LGN-01-second-factor-setup: card, key box, one numeric field and one full-width primary button', async ({ page }) => {
    // @tc UX-LGN-01-second-factor-setup
    await page.route('**/admin/v1/auth/mfa/setup', (route) =>
      route.fulfill({ status: 200, contentType: 'application/json', body: JSON.stringify({ secret: SEED, otpauth_uri: `otpauth://totp/FaceDetectAPI:m?secret=${SEED}` }) }),
    );
    await page.goto('/set-up-app');
    await expect(page.getByRole('heading', { name: 'Set up your second factor' })).toBeVisible();
    const picture = page.getByTestId('qr-image');
    await expect(picture).toBeVisible();
    const box = await picture.boundingBox();
    expect(box?.width).toBe(176);
    expect(await picture.evaluate((el) => getComputedStyle(el).backgroundColor)).toBe('rgb(255, 255, 255)');
    const key = page.getByTestId('setup-key');
    await expect(key).toHaveText('JBSW Y3DP EHPK 3PXP');
    expect(await key.evaluate((el) => getComputedStyle(el).textAlign)).toBe('center');
    expect(await key.evaluate((el) => getComputedStyle(el).backgroundColor)).not.toBe('rgba(0, 0, 0, 0)');
    const field = page.getByLabel(/Six-digit code/);
    await expect(field).toHaveAttribute('inputmode', 'numeric');
    await expect(field).toHaveAttribute('autocomplete', 'one-time-code');
    const button = page.getByRole('button', { name: 'Confirm and sign in' });
    expect(await button.evaluate((el) => getComputedStyle(el).backgroundColor)).toBe('rgb(0, 100, 107)'); // --primary-600
    const [b, c] = [await button.boundingBox(), await page.locator('.card-body').boundingBox()];
    expect((b?.width ?? 0) / (c?.width ?? 1)).toBeGreaterThan(0.85);
    await expect(page.getByText(/Demo accounts/)).toHaveCount(0);
    await page.screenshot({ path: 'tests/screenshots/ux-lgn-01-second-factor-setup.png' });
  });
});
