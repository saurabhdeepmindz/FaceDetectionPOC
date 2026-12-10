/**
 * @file     tests/e2e/account-locked.spec.ts
 * @module   Sign-in
 * @description
 *   The page of the mailed recovery notice names who unlocks the account.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-017
 * @subtask  ST-LGN01-017-FE-03
 */
import { expect, test } from '@playwright/test';

const URLS = { timeout: 20_000 };

test.describe('Recovery notice page', () => {
  test('TC-LGN01-017-E03: the notice opens with no session and names who unlocks a tenant Administrator', async ({ page }) => {
    // @tc TC-LGN01-017-E03
    await page.goto('/account-locked?who=tenant_admin', { timeout: URLS.timeout });
    await expect(page.getByRole('heading', { name: 'This account is locked after too many wrong attempts' })).toBeVisible(URLS);
    await expect(page.getByText('unlocked by a Platform Super Administrator').first()).toBeVisible(URLS);
    await page.getByRole('button', { name: 'Back to sign in' }).click();
    await expect(page).toHaveURL(/\/login/, URLS);
  });

  test('TC-LGN01-017-E04: an unknown kind in the link shows the general rule and nothing else', async ({ page }) => {
    // @tc TC-LGN01-017-E04
    await page.goto('/account-locked?who=%3Cscript%3E', { timeout: URLS.timeout });
    await expect(page.getByText(/A tenant user is reset by an Administrator/).first()).toBeVisible(URLS);
    await expect(page.getByTestId('account-locked-rule')).toHaveCount(0);
  });
});
