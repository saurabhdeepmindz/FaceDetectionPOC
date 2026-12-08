/**
 * @file     tests/e2e/set-password.spec.ts
 * @module   Sign-in
 * @description
 *   Browser tests of the set-password page.
 *   In plain words: the link in the mail opens the page; the value leaves the address; an open link shows the form, a refused one the single notice; the way on follows the purpose.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
 * @pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/tests/e2e/set-password.spec.ts
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-018
 * @subtask  ST-LGN01-018-FE-09
 * @contract C-LGN01-06, C-LGN01-07
 * @owasp   A07 AC-SEC-LGN-01-06
 */
/*
 * Runs against the real page in a browser; the admin API is stood in for by `page.route`, so no back end is needed.
 */
import { expect, test } from '@playwright/test';
import type { Page } from '@playwright/test';

const TOKEN = 'Zx9_-'.repeat(9);
const GOOD = 'a-long-new-pass-phrase-7';
const json = (status: number, body: unknown) => ({ status, contentType: 'application/json', body: JSON.stringify(body) });
const error = (status: number, code: string, fields?: object[]) => json(status, { request_id: 'r', outcome: 'error', data: null, error: { code, message: 'x', hint: null, ...(fields ? { fields } : {}) } });

async function open(page: Page, check: object, token: string | null = TOKEN) {
  const calls: { check: number; set: string[] } = { check: 0, set: [] };
  await page.route('**/admin/v1/auth/link/check', (route) => {
    calls.check += 1;
    return route.fulfill(check as Parameters<typeof route.fulfill>[0]);
  });
  await page.goto(token === null ? '/set-password' : `/set-password?token=${token}`);
  return calls;
}

async function type(page: Page, password = GOOD, repeat = password) {
  await page.getByLabel(/New password/).fill(password);
  await page.getByLabel(/Repeat the new password/).fill(repeat);
  await page.getByRole('button', { name: 'Set password and continue' }).click();
}

const OPEN_INVITATION = json(200, { purpose: 'invitation', next_step: 'set_password' });
const OPEN_RESET = json(200, { purpose: 'reset', next_step: 'set_password' });

test.describe('Set password', () => {
  test('TC-LGN01-018-J01: an open invitation link shows the form and the value leaves the address bar', async ({ page }) => {
    // @tc TC-LGN01-018-J01
    const calls = await open(page, OPEN_INVITATION);
    await expect(page.getByRole('heading', { name: 'Set your password' })).toBeVisible();
    await expect(page.getByText('At least 12 characters with a letter and a digit.')).toBeVisible();
    await expect(page).toHaveURL(/\/set-password$/);
    expect(page.url()).not.toContain(TOKEN);
    expect(calls.check).toBeGreaterThanOrEqual(1);
    await page.screenshot({ path: 'tests/screenshots/set-password-j01.png', fullPage: true });
  });

  test('TC-LGN01-018-E01: after the password the invitation goes on to the app step', async ({ page }) => {
    // @tc TC-LGN01-018-E01
    await page.route('**/set-up-app', (route) => route.fulfill({ status: 200, contentType: 'text/html', body: '<html><body><h1>App step stand-in</h1></body></html>' }));
    await page.route('**/admin/v1/auth/password/set', (route) => route.fulfill(json(200, { next_step: 'set_up_app' })));
    await open(page, OPEN_INVITATION);
    await type(page);
    await expect(page).toHaveURL(/\/set-up-app$/);
  });

  test('TC-LGN01-018-J02: a used or expired link shows the one notice, no form, and nothing is sent', async ({ page }) => {
    // @tc TC-LGN01-018-J02
    let sets = 0;
    await page.route('**/admin/v1/auth/password/set', (route) => {
      sets += 1;
      return route.fulfill(json(200, {}));
    });
    await open(page, error(410, 'LINK_INVALID'));
    const notice = page.getByTestId('link-invalid');
    await expect(notice).toContainText('This link is no longer valid');
    await expect(notice).toContainText('Ask an administrator to send it again.');
    await expect(page.getByTestId('set-password-form')).toHaveCount(0);
    expect(sets).toBe(0);
    await page.screenshot({ path: 'tests/screenshots/set-password-j02.png', fullPage: true });
  });

  test('TC-LGN01-018-E02: an address with no value, or an odd one, shows the same notice without asking the server', async ({ page }) => {
    // @tc TC-LGN01-018-E02
    for (const token of [null, 'short', '%3Cscript%3E']) {
      const calls = await open(page, OPEN_INVITATION, token);
      await expect(page.getByTestId('link-invalid')).toContainText('This link is no longer valid');
      expect(calls.check).toBe(0);
      await page.unroute('**/admin/v1/auth/link/check');
    }
  });

  test('TC-LGN01-018-J03: a password reset goes on to sign-in and uses the reset wording', async ({ page }) => {
    // @tc TC-LGN01-018-J03
    await page.route('**/admin/v1/auth/password/set', (route) => route.fulfill(json(200, { next_step: 'sign_in' })));
    await open(page, OPEN_RESET);
    await expect(page.getByText(/new password/i).first()).toBeVisible();
    await type(page);
    await expect(page).toHaveURL(/\/login$/);
  });

  test('TC-LGN01-018-E03: a combined reset (password and app) goes on to the app step', async ({ page }) => {
    // @tc TC-LGN01-018-E03
    await page.route('**/set-up-app', (route) => route.fulfill({ status: 200, contentType: 'text/html', body: '<html><body><h1>App step stand-in</h1></body></html>' }));
    await page.route('**/admin/v1/auth/password/set', (route) => route.fulfill(json(200, { next_step: 'set_up_app' })));
    await open(page, json(200, { purpose: 'both', next_step: 'set_password' }));
    await type(page);
    await expect(page).toHaveURL(/\/set-up-app$/);
  });

  test('TC-LGN01-018-S01: a refused password shows the rule, keeps the page and sends the value only to the set call', async ({ page }) => {
    // @tc TC-LGN01-018-S01
    const bodies: string[] = [];
    await page.route('**/admin/v1/auth/password/set', (route) => {
      bodies.push(route.request().postData() ?? '');
      return route.fulfill(error(422, 'PASSWORD_REJECTED', [{ field: 'new_password', rule: 'common_password' }]));
    });
    await open(page, OPEN_RESET);
    await type(page, 'password-1234-abc');
    await expect(page.getByTestId('set-password-refused')).toBeVisible();
    await expect(page.getByTestId('set-password-form')).toBeVisible();
    expect(bodies).toHaveLength(1);
    expect(page.url()).not.toContain(TOKEN);
    expect(await page.evaluate(() => JSON.stringify([localStorage, sessionStorage]))).not.toContain(TOKEN);
  });
});
