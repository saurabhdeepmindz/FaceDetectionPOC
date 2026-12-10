/**
 * @file     tests/e2e/session-expired.spec.ts
 * @module   Sign-in
 * @description
 *   Signed-out administrator sees the Session ended page and returns to the same page.
 *   In plain words: the Session ended page and the return to the same page in a browser.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
 * @pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/tests/e2e/session-expired.spec.ts
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-021
 * @subtask  ST-LGN01-021-FE-07
 * @contract C-LGN01-02, C-LGN01-04
 *
 * Runs against the real console pages in a browser; the admin API is stood in for by `page.route`, so no back end is needed.
 */
import { expect, test } from '@playwright/test';

const ENDED = '/session-ended?idle_minutes=15&return_to=%2Fplatform%2Ftenants';

test.describe('session ended', () => {
  test('TC-LGN01-021-E01: the page says the session ended after the idle time, and Sign in again keeps the page to return to', async ({ page }) => {
    // @tc TC-LGN01-021-E01
    await page.goto(ENDED);
    await expect(page.getByRole('heading', { name: 'Your session ended' })).toBeVisible();
    await expect(page.getByText('You were signed out after 15 minutes of inactivity')).toBeVisible();
    await page.getByRole('button', { name: 'Sign in again' }).click();
    await expect(page).toHaveURL(/\/login\?return_to=%2Fplatform%2Ftenants$/);
    await page.screenshot({ path: 'tests/screenshots/session-expired-e01.png' });
  });

  test('TC-LGN01-021-E02: after the code, the return page goes with the code call and its answer is opened', async ({ page }) => {
    // @tc TC-LGN01-021-E02
    let seen: unknown;
    await page.route('**/admin/v1/auth/login', (route) => route.fulfill({ status: 200, contentType: 'application/json', body: JSON.stringify({ mfa_required: true }) }));
    await page.route('**/admin/v1/auth/code', (route) => {
      seen = route.request().postDataJSON();
      return route.fulfill({ status: 200, contentType: 'application/json', body: JSON.stringify({ role: 'platform_super_admin', redirect_to: '/platform/tenants' }) });
    });
    await page.route('**/platform/tenants', (route) => route.fulfill({ status: 200, contentType: 'text/html', body: '<html><body><h1>Tenants stand-in</h1></body></html>' }));
    await page.goto('/login?return_to=%2Fplatform%2Ftenants');
    await page.getByLabel('Username').fill('anita');
    await page.getByLabel('Password').fill('a-long-secret-1');
    await page.getByRole('button', { name: 'Continue' }).click();
    await page.getByLabel(/Six-digit code/).fill('123456');
    await page.getByRole('button', { name: 'Sign in' }).click();
    await expect(page).toHaveURL(/\/platform\/tenants$/);
    expect(seen).toEqual({ code: '123456', return_to: '/platform/tenants' });
  });

  test('TC-LGN01-021-E03: the page warns that unsaved input is lost', async ({ page }) => {
    // @tc TC-LGN01-021-E03
    await page.goto(ENDED);
    await expect(page.getByText(/not saved is lost/)).toBeVisible();
  });

  test('TC-LGN01-021-E04: a return page outside the console is ignored', async ({ page }) => {
    // @tc TC-LGN01-021-E04
    await page.goto('/session-ended?idle_minutes=15&return_to=https%3A%2F%2Fevil.example%2Fx');
    await page.getByRole('button', { name: 'Sign in again' }).click();
    await expect(page).toHaveURL(/\/login$/);
  });

  test('TC-LGN01-021-E05: signing out by choice is not the Session ended page', async ({ page }) => {
    // @tc TC-LGN01-021-E05
    await page.goto('/login');
    await expect(page.getByRole('heading', { name: 'Your session ended' })).toHaveCount(0);
    await expect(page.getByRole('heading', { name: 'Sign in' })).toBeVisible();
  });

  test.skip('TC-LGN01-021-E06: a call after the person ended the session is refused on the server', async () => {
    // @tc TC-LGN01-021-E06
    // Server-side case: the refresh and logout routes (US-LGN01-004) are not built yet; the backend test test_call_after_logout_refused is skipped until they are.
  });

  test('TC-LGN01-021-E07: UNAUTHORIZED after idle shows Session ended, with no figure when the server gives none', async ({ page }) => {
    // @tc TC-LGN01-021-E07
    await page.goto('/session-ended');
    await expect(page.getByText('You were signed out after a period of inactivity')).toBeVisible();
  });

  test('TC-LGN01-021-S01: the page to return to is a console path only', async ({ page }) => {
    // @tc TC-LGN01-021-S01
    for (const bad of ['//evil.example', '%2F%2Fevil.example', '%2Fa%20b', 'javascript%3Aalert(1)']) {
      await page.goto(`/session-ended?return_to=${bad}`);
      await page.getByRole('button', { name: 'Sign in again' }).click();
      await expect(page).toHaveURL(/\/login$/, { timeout: 20_000 });
    }
  });

  test('TC-LGN01-021-J01: the notice is the public shell with no console menu', async ({ page }) => {
    // @tc TC-LGN01-021-J01
    await page.goto(ENDED);
    await expect(page.getByTestId('public-shell')).toBeVisible();
    await expect(page.locator('nav')).toHaveCount(0);
  });
});
