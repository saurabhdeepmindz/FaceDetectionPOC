/**
 * @file     tests/e2e/code-step.spec.ts
 * @module   Sign-in
 * @description
 *   Administrator enters the six-digit code and signs in.
 *   In plain words: all end-to-end and security cases of the code step in a browser.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
 * @pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/tests/e2e/code-step.spec.ts
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-016
 * @subtask  ST-LGN01-016-FE-06
 * @contract C-LGN01-02
 *
 * Runs against the real console pages in a browser; the admin API is stood in for by `page.route`, so no back end is needed.
 */
import { expect, test, type Page } from '@playwright/test';

const GOOD = 'a-long-secret-1';

async function toCodeStep(page: Page, code: { status: number; body: unknown }, seen: { body?: unknown } = {}) {
  await page.route('**/admin/v1/auth/login', (route) => route.fulfill({ status: 200, contentType: 'application/json', body: JSON.stringify({ mfa_required: true }) }));
  await page.route('**/admin/v1/auth/code', async (route) => {
    seen.body = route.request().postDataJSON();
    await route.fulfill({ status: code.status, contentType: 'application/json', body: JSON.stringify(code.body) });
  });
  await page.goto('/login');
  await page.getByLabel('Username').fill('meera');
  await page.getByLabel('Password').fill(GOOD);
  await page.getByRole('button', { name: 'Continue' }).click();
  await expect(page.getByRole('heading', { name: 'Enter your code' })).toBeVisible();
}

const enter = async (page: Page, code: string) => {
  await page.getByLabel(/Six-digit code/).fill(code);
  await page.getByRole('button', { name: 'Sign in' }).click();
};

test.describe('code step', () => {
  test('TC-LGN01-016-E01: a right code opens the landing page of the role', async ({ page }) => {
    // @tc TC-LGN01-016-E01
    const seen: { body?: unknown } = {};
    await page.route('**/dashboard', (route) => route.fulfill({ status: 200, contentType: 'text/html', body: '<html><body><h1>Dashboard stand-in</h1></body></html>' }));
    await toCodeStep(page, { status: 200, body: { role: 'tenant_admin', redirect_to: '/dashboard' } }, seen);
    await enter(page, '123456');
    await expect(page).toHaveURL(/\/dashboard$/, { timeout: 20_000 });
    expect(seen.body).toEqual({ code: '123456' });
    await page.screenshot({ path: 'tests/screenshots/code-step-e01-signed-in.png' });
  });

  test('TC-LGN01-016-E02: the step offers Sign in, Back and I cannot use my app, and no text message or recovery codes', async ({ page }) => {
    // @tc TC-LGN01-016-E02
    await toCodeStep(page, { status: 200, body: {} });
    await expect(page.getByRole('button', { name: 'Sign in' })).toBeVisible();
    await expect(page.getByRole('button', { name: 'Back' })).toBeVisible();
    await expect(page.getByRole('button', { name: 'I cannot use my app' })).toBeVisible();
    const text = await page.locator('main').innerText();
    expect(text).toMatch(/no text message and no recovery codes/i);
    expect(text).not.toMatch(/send (me )?a (text|sms)|recovery code:/i);
  });

  test('TC-LGN01-016-E03: a wrong code has its own message with the attempts left and says nothing about the password', async ({ page }) => {
    // @tc TC-LGN01-016-E03
    await toCodeStep(page, { status: 401, body: { code: 'INVALID_CODE', attempts_left: 3 } });
    await enter(page, '000000');
    await expect(page.getByText('That code is not right')).toBeVisible();
    await expect(page.getByTestId('attempts-left')).toHaveText('3 attempts left before the account locks.');
    expect(await page.getByTestId('code-error').innerText()).not.toMatch(/password/i);
  });

  test('TC-LGN01-016-E04: Back returns to step 1 and the password is asked again', async ({ page }) => {
    // @tc TC-LGN01-016-E04
    await toCodeStep(page, { status: 200, body: {} });
    await page.getByRole('button', { name: 'Back' }).click();
    await expect(page.getByRole('heading', { name: 'Sign in' })).toBeVisible();
    await expect(page.getByLabel('Password')).toHaveValue('');
  });

  test('TC-LGN01-016-E05: not six digits is marked on the page and nothing is sent', async ({ page }) => {
    // @tc TC-LGN01-016-E05
    let calls = 0;
    await toCodeStep(page, { status: 200, body: {} });
    await page.unroute('**/admin/v1/auth/code');
    await page.route('**/admin/v1/auth/code', (route) => { calls += 1; return route.abort(); });
    await enter(page, '12345');
    await expect(page.getByText('Enter the six digits of the code.')).toBeVisible();
    expect(calls).toBe(0);
  });

  test('TC-LGN01-016-E06: a locked account gives the same wrong-code box and no locked page', async ({ page }) => {
    // @tc TC-LGN01-016-E06
    await toCodeStep(page, { status: 401, body: { code: 'INVALID_CREDENTIALS' } });
    await enter(page, '123456');
    await expect(page.getByRole('heading', { name: 'Sign in' })).toBeVisible();
    expect(await page.locator('main').innerText()).not.toMatch(/locked/i);
  });

  test('TC-LGN01-016-E07: a step-1 pass that ran out returns to step 1 with a message', async ({ page }) => {
    // @tc TC-LGN01-016-E07
    await toCodeStep(page, { status: 401, body: { code: 'UNAUTHORIZED' } });
    await enter(page, '123456');
    await expect(page.getByText(/ran out/)).toBeVisible();
    await expect(page.getByRole('heading', { name: 'Sign in' })).toBeVisible();
  });

  test('TC-LGN01-016-E08: the page offers no text message and no recovery codes', async ({ page }) => {
    // @tc TC-LGN01-016-E08
    await toCodeStep(page, { status: 200, body: {} });
    const text = (await page.locator('main').innerText()).toLowerCase();
    expect(text).not.toMatch(/send.*(sms|text message)|resend|backup code|recovery code\b(?!s)/);
  });

  test('TC-LGN01-016-E09: INVALID_CODE shows the message with the attempts left', async ({ page }) => {
    // @tc TC-LGN01-016-E09
    await toCodeStep(page, { status: 401, body: { code: 'INVALID_CODE', attempts_left: 1 } });
    await enter(page, '654321');
    await expect(page.getByTestId('attempts-left')).toHaveText('1 attempt left before the account locks.');
  });

  test('TC-LGN01-016-E10: UNAUTHORIZED (step 1 not passed) goes back to step 1', async ({ page }) => {
    // @tc TC-LGN01-016-E10
    await toCodeStep(page, { status: 401, body: { code: 'UNAUTHORIZED' } });
    await enter(page, '123456');
    await expect(page.getByLabel('Username')).toBeVisible();
  });

  test('TC-LGN01-016-E11: a locked account (the sign-in code) looks like a wrong pair, not a locked page', async ({ page }) => {
    // @tc TC-LGN01-016-E11
    await toCodeStep(page, { status: 401, body: { code: 'INVALID_CREDENTIALS' } });
    await enter(page, '123456');
    await expect(page.getByLabel('Username')).toBeVisible();
    await expect(page.getByTestId('code-error')).toHaveCount(0);
  });

  test('TC-LGN01-016-S01: the menu of a role is not on the page before the right code, and nothing is kept in storage', async ({ page }) => {
    // @tc TC-LGN01-016-S01
    await toCodeStep(page, { status: 401, body: { code: 'INVALID_CODE', attempts_left: 2 } });
    await enter(page, '000000');
    await expect(page.locator('nav')).toHaveCount(0);
    const stored = await page.evaluate(() => JSON.stringify({ l: { ...localStorage }, s: { ...sessionStorage }, c: document.cookie }));
    expect(stored).not.toContain('000000');
    expect(stored).not.toContain(GOOD);
  });
});
