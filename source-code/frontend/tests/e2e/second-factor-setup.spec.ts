/**
 * @file     tests/e2e/second-factor-setup.spec.ts
 * @module   Sign-in
 * @description
 *   Browser tests of the second-factor set-up page.
 *   In plain words: the page asks for the key once, shows it, takes the first code and opens the page the server names; a refused code keeps the page; a ran-out step shows the one notice.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
 * @pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/tests/e2e/second-factor-setup.spec.ts
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-019
 * @subtask  ST-LGN01-019-FE-07
 * @contract C-LGN01-08
 * @owasp   A07 AC-SEC-LGN-01-08
 */
/*
 * Runs against the real page in a browser; the admin API is stood in for by `page.route`, so no back end is needed.
 */
import { expect, test } from '@playwright/test';
import type { Page } from '@playwright/test';

const SEED = 'JBSWY3DPEHPK3PXPJBSWY3DPEHPK3PXP';
const READY = { status: 200, contentType: 'application/json', body: JSON.stringify({ secret: SEED, otpauth_uri: `otpauth://totp/FaceDetectAPI:meera?secret=${SEED}&issuer=FaceDetectAPI` }) };
const json = (status: number, body: unknown) => ({ status, contentType: 'application/json', body: JSON.stringify(body) });
const stub = (name: string) => ({ status: 200, contentType: 'text/html', body: `<html><body><h1>${name} stand-in</h1></body></html>` });

async function open(page: Page, setup: object = READY) {
  const seen = { setup: 0, register: [] as string[] };
  await page.route('**/admin/v1/auth/mfa/setup', (route) => {
    seen.setup += 1;
    return route.fulfill(setup as Parameters<typeof route.fulfill>[0]);
  });
  await page.goto('/set-up-app');
  return seen;
}

async function enter(page: Page, code: string) {
  await page.getByLabel(/Six-digit code/).fill(code);
  await page.getByRole('button', { name: 'Confirm and sign in' }).click();
}

test.describe('Second-factor set-up', () => {
  test('TC-LGN01-019-E01: the page asks for the key once and shows it in groups of four', async ({ page }) => {
    // @tc TC-LGN01-019-E01
    const seen = await open(page);
    await expect(page.getByRole('heading', { name: 'Set up your second factor' })).toBeVisible();
    await expect(page.getByTestId('setup-key')).toHaveText('JBSW Y3DP EHPK 3PXP JBSW Y3DP EHPK 3PXP');
    await expect(page.getByText('Enter the first code to finish set-up.')).toBeVisible();
    const picture = page.getByRole('img', { name: 'Set-up code for your authenticator app' });
    await expect(picture).toBeVisible();
    expect(await picture.evaluate((el) => el.outerHTML)).not.toContain(SEED.slice(0, 8));
    expect(seen.setup).toBeGreaterThanOrEqual(1);
    await page.screenshot({ path: 'tests/screenshots/second-factor-setup-e01.png', fullPage: true });
  });

  test('TC-LGN01-019-E02: a right first code opens the page the server named', async ({ page }) => {
    // @tc TC-LGN01-019-E02
    await page.route('**/platform/overview', (route) => route.fulfill(stub('Overview')));
    await page.route('**/admin/v1/auth/mfa/register', (route) => route.fulfill(json(200, { role: 'platform_super_admin', redirect_to: '/platform/overview' })));
    await open(page);
    await enter(page, '123456');
    await expect(page).toHaveURL(/\/platform\/overview$/);
  });

  test('TC-LGN01-019-E03: a wrong code says so, keeps the page and the key, and lets the person try again', async ({ page }) => {
    // @tc TC-LGN01-019-E03
    let calls = 0;
    await page.route('**/platform/overview', (route) => route.fulfill(stub('Overview')));
    await page.route('**/admin/v1/auth/mfa/register', (route) => {
      calls += 1;
      return route.fulfill(calls === 1 ? json(401, { request_id: 'r', outcome: 'error', data: null, error: { code: 'INVALID_CODE', message: 'x', hint: null } }) : json(200, { role: 'platform_super_admin', redirect_to: '/platform/overview' }));
    });
    await open(page);
    await enter(page, '000000');
    await expect(page.getByTestId('setup-code-error')).toContainText('That code is not right');
    await expect(page.getByTestId('setup-key')).toBeVisible();
    await enter(page, '123456');
    await expect(page).toHaveURL(/\/platform\/overview$/);
    expect(calls).toBe(2);
  });

  test('TC-LGN01-019-E04: a step that ran out shows the one invalid-link notice and no form', async ({ page }) => {
    // @tc TC-LGN01-019-E04
    await open(page, json(410, { request_id: 'r', outcome: 'error', data: null, error: { code: 'LINK_INVALID', message: 'x', hint: null } }));
    await expect(page.getByTestId('link-invalid')).toContainText('This link is no longer valid');
    await expect(page.getByTestId('setup-form')).toHaveCount(0);
  });

  test('TC-LGN01-019-E05: a server that cannot be reached shows the message, no form and no key', async ({ page }) => {
    // @tc TC-LGN01-019-E05
    await open(page, json(503, { request_id: 'r', outcome: 'error', data: null, error: { code: 'SERVICE_UNAVAILABLE', message: 'x', hint: null } }));
    await expect(page.getByText(/could not be reached/)).toBeVisible();
    await expect(page.getByTestId('setup-form')).toHaveCount(0);
    await expect(page.getByTestId('setup-key')).toHaveCount(0);
  });

  test('TC-LGN01-019-E06: letters and short values are refused on the page without asking the server', async ({ page }) => {
    // @tc TC-LGN01-019-E06
    let register = 0;
    await page.route('**/admin/v1/auth/mfa/register', (route) => {
      register += 1;
      return route.fulfill(json(200, {}));
    });
    await open(page);
    await enter(page, 'abc12');
    await expect(page.getByText('Enter the six digits of the code.')).toBeVisible();
    expect(register).toBe(0);
  });

  test('TC-LGN01-019-S01: the key is kept in no storage and no address, and a page outside this site is not followed', async ({ page }) => {
    // @tc TC-LGN01-019-S01
    await page.route('**/admin/v1/auth/mfa/register', (route) => route.fulfill(json(200, { role: 'platform_super_admin', redirect_to: 'https://evil.example/' })));
    await open(page);
    await expect(page.getByTestId('setup-key')).toBeVisible();
    expect(page.url()).not.toContain(SEED);
    expect(await page.evaluate(() => JSON.stringify([localStorage, sessionStorage, document.cookie]))).not.toContain(SEED);
    await enter(page, '123456');
    await expect(page.getByText(/could not be reached/)).toBeVisible();
    expect(page.url()).toContain('/set-up-app');
  });
});
