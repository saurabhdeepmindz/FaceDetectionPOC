/**
 * @file     tests/e2e/sign-in.spec.ts
 * @module   Sign-in
 * @description
 *   Administrator enters username and password on the sign-in page.
 *   In plain words: all cases of the story in a browser.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
 * @pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/tests/e2e/sign-in.spec.ts
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-015
 * @subtask  ST-LGN01-015-FE-23
 * @contract C-LGN01-01
 *
 * Runs against the real console page in a browser; the admin API is stood in for by `page.route`, so no back end is needed.
 */
import { expect, test, type Page } from '@playwright/test';

const GOOD = 'a-long-secret-1';

async function open(page: Page, answer: { status: number; body: unknown }, seen: { body?: unknown; headers?: Record<string, string> } = {}) {
  await page.route('**/admin/v1/auth/login', async (route) => {
    seen.body = route.request().postDataJSON();
    seen.headers = route.request().headers();
    await route.fulfill({ status: answer.status, contentType: 'application/json', body: JSON.stringify(answer.body) });
  });
  await page.goto('/login');
}

async function fill(page: Page, user = 'meera', pass = GOOD) {
  await page.getByLabel('Username').fill(user);
  await page.getByLabel('Password').fill(pass);
  await page.getByRole('button', { name: 'Continue' }).click();
}

test.describe('sign-in page, step 1', () => {
  test('TC-LGN01-015-J01: a right pair moves to the code step', async ({ page }) => {
    // @tc TC-LGN01-015-J01
    const seen: { body?: unknown; headers?: Record<string, string> } = {};
    await open(page, { status: 200, body: { mfa_required: true } }, seen);
    await fill(page);
    await expect(page.getByRole('heading', { name: 'Enter your code' })).toBeVisible();
    expect(seen.body).toEqual({ username: 'meera', password: GOOD });
    expect(seen.headers?.['x-fdapi-console']).toBe('1');
    await page.screenshot({ path: 'tests/screenshots/sign-in-j01-code-step.png' });
  });

  test('TC-LGN01-015-E01: a wrong pair stays on step 1 with one refusal', async ({ page }) => {
    // @tc TC-LGN01-015-E01
    await open(page, { status: 401, body: { code: 'INVALID_CREDENTIALS', message: 'x', attempts_left: 3 } });
    await fill(page, 'meera', 'wrong-password');
    await expect(page.getByText('The username or password is not right')).toBeVisible();
    await expect(page.getByRole('heading', { name: 'Sign in' })).toBeVisible();
    await expect(page.getByLabel('Username')).toHaveValue('meera');
    await page.screenshot({ path: 'tests/screenshots/sign-in-e01-refused.png' });
  });

  test('TC-LGN01-015-J02: the attempts left are shown', async ({ page }) => {
    // @tc TC-LGN01-015-J02
    await open(page, { status: 401, body: { code: 'INVALID_CREDENTIALS', attempts_left: 3 } });
    await fill(page);
    await expect(page.getByTestId('attempts-left')).toHaveText('3 attempts left before the account locks.');
  });

  test('TC-LGN01-015-E02: an unknown user and a wrong password look the same', async ({ page }) => {
    // @tc TC-LGN01-015-E02
    await open(page, { status: 401, body: { code: 'INVALID_CREDENTIALS' } });
    await fill(page, 'nobody', 'wrong-password');
    await expect(page.getByTestId('sign-in-error')).toContainText('We do not say which one was wrong.');
    await expect(page.getByTestId('attempts-left')).toHaveCount(0);
    const text = await page.getByTestId('sign-in-error').innerText();
    expect(text).not.toMatch(/locked|unknown|no such|password was|username was/i);
  });

  test('TC-LGN01-015-J03: the page is the high-fidelity sign-in page, in the shared styles', async ({ page }) => {
    // @tc TC-LGN01-015-J03
    await open(page, { status: 200, body: { mfa_required: true } });
    await expect(page.getByTestId('public-shell')).toHaveClass('lg');
    const colour = await page.getByRole('button', { name: 'Continue' }).evaluate((el) => getComputedStyle(el).backgroundColor);
    expect(colour).toBe('rgb(0, 100, 107)'); // --primary-600
    await expect(page.getByText('Platform and tenant administrators sign in here.')).toBeVisible();
  });

  test('TC-LGN01-015-E03: no menu, no demo account, console pages not stored', async ({ page, request }) => {
    // @tc TC-LGN01-015-E03
    await open(page, { status: 200, body: {} });
    await expect(page.locator('nav')).toHaveCount(0);
    expect(await page.locator('body').innerText()).not.toMatch(/demo|123456|Anita Rao|Vikram/i);
    const console = await request.get('/dashboard', { failOnStatusCode: false });
    expect(console.headers()['cache-control']).toBe('no-store');
    expect(console.headers()['x-frame-options']).toBe('DENY');
  });

  test('TC-LGN01-015-S01: a refusal never says which field or whether the account is locked', async ({ page }) => {
    // @tc TC-LGN01-015-S01
    await open(page, { status: 401, body: { code: 'INVALID_CREDENTIALS' } });
    await fill(page);
    const text = await page.locator('main').innerText();
    expect(text).not.toMatch(/locked|too many|disabled|does not exist|unknown user/i);
    await expect(page.getByLabel('Password')).toHaveAttribute('type', 'password');
  });

  test('TC-LGN01-015-S02: the password goes only in one POST body, never in the address or in storage', async ({ page }) => {
    // @tc TC-LGN01-015-S02
    const urls: string[] = [];
    page.on('request', (r) => urls.push(r.url()));
    const seen: { body?: unknown } = {};
    await open(page, { status: 200, body: { mfa_required: true } }, seen);
    await fill(page);
    await expect(page.getByRole('heading', { name: 'Enter your code' })).toBeVisible();
    expect(urls.some((u) => u.includes(GOOD))).toBe(false);
    expect(page.url()).not.toContain(GOOD);
    const stored = await page.evaluate(() => JSON.stringify({ l: { ...localStorage }, s: { ...sessionStorage }, c: document.cookie }));
    expect(stored).not.toContain(GOOD);
    expect(await page.content()).not.toContain(GOOD);
  });
});
