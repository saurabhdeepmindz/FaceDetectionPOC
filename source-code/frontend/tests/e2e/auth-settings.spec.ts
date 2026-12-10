/**
 * @file     tests/e2e/auth-settings.spec.ts
 * @module   Sign-in settings
 * @description
 *   Browser tests of the Sign-in Settings screen.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-005
 * @subtask  ST-LGN01-005-FE-08
 * @contract C-LGN01-05
 */
import { expect, test } from '@playwright/test';
import type { Page } from '@playwright/test';

const json = (status: number, body: unknown) => ({ status, contentType: 'application/json', body: JSON.stringify(body) });
const asRole = (page: Page, role: string) => page.route('**/admin/v1/auth/me', (route) => route.fulfill(json(200, { role })));
const URLS = { timeout: 20_000 };

const item = (name: string, label: string, value: number, min: number, max: number, def: number) => ({ name, label, value, default: def, min, max });
const answer = (lock: number, readOnly = false, changed: string[] = []) => ({ items: [item('lock_limit', 'Wrong tries before an account is locked', lock, 3, 20, 5), item('idle_minutes', 'Idle minutes before a session ends', 15, 5, 60, 15)], read_only: readOnly, changed });

test.describe('Sign-in settings', () => {
  test('TC-LGN01-005-J30: a super administrator changes the lock limit', async ({ page }) => {
    // @tc TC-LGN01-005-J30
    await asRole(page, 'platform_super_admin');
    let lock = 5;
    const sent: unknown[] = [];
    await page.route('**/admin/v1/platform/auth-settings', (route) => {
      if (route.request().method() === 'PUT') {
        const body = route.request().postDataJSON() as { lock_limit: number };
        sent.push(body);
        lock = body.lock_limit;
        return route.fulfill(json(200, answer(lock, false, ['lock_limit'])));
      }
      return route.fulfill(json(200, answer(lock)));
    });
    await page.goto('/platform/sign-in-settings', { timeout: URLS.timeout });
    await expect(page.getByRole('heading', { name: 'Sign-in Settings', level: 1 })).toBeVisible(URLS);
    await expect(page.getByTestId('auth-setting-lock_limit')).toHaveValue('5', URLS);
    await page.getByTestId('auth-setting-lock_limit').fill('2');
    await page.getByRole('button', { name: 'Save' }).click();
    await expect(page.getByText('Enter a whole number from 3 to 20.')).toBeVisible(URLS);
    await page.getByTestId('auth-setting-lock_limit').fill('8');
    await page.getByRole('button', { name: 'Save' }).click();
    await expect(page.getByTestId('auth-settings-saved')).toBeVisible(URLS);
    await expect(page.getByTestId('auth-setting-lock_limit')).toHaveValue('8');
    expect(sent).toEqual([{ lock_limit: 8 }]);
    await page.screenshot({ path: 'tests/screenshots/auth-settings-j30.png', fullPage: true });
  });

  test('TC-LGN01-005-J31: support reads the settings; the menu shows the item', async ({ page }) => {
    // @tc TC-LGN01-005-J31
    await asRole(page, 'platform_support');
    await page.route('**/admin/v1/platform/auth-settings', (route) => route.fulfill(json(200, answer(5, true))));
    await page.goto('/platform/sign-in-settings', { timeout: URLS.timeout });
    await expect(page.getByTestId('auth-settings-readonly')).toBeVisible(URLS);
    await expect(page.getByRole('button', { name: 'Save' })).toHaveCount(0);
    await expect(page.getByRole('navigation').getByRole('link', { name: 'Sign-in Settings' })).toBeVisible();
  });

  test('TC-LGN01-005-J32: a 401 opens the Session ended page with this page to return to', async ({ page }) => {
    // @tc TC-LGN01-005-J32
    await asRole(page, 'platform_super_admin');
    await page.route('**/admin/v1/platform/auth-settings', (route) => route.fulfill(json(401, {})));
    await page.goto('/platform/sign-in-settings', { timeout: URLS.timeout });
    await expect(page).toHaveURL(/session-ended\?return_to=%2Fplatform%2Fsign-in-settings/, URLS);
  });
});
