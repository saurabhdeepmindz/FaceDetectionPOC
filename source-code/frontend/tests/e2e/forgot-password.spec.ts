/**
 * @file     tests/e2e/forgot-password.spec.ts
 * @module   Sign-in
 * @description
 *   Browser tests of the forgot-password page.
 *   In plain words: an empty username is marked and nothing is sent; a known and an unknown username see the same confirmation; the limit message; the app choice from the address; Back to sign in.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-020
 * @subtask  ST-LGN01-020-FE-06
 * @contract C-LGN01-10
 * @owasp   A07 AC-SEC-LGN-01-03
 */
/*
 * Runs against the real page in a browser; the admin API is stood in for by `page.route`, so no back end is needed.
 */
import { expect, test } from '@playwright/test';
import type { Page } from '@playwright/test';

const json = (status: number, body: unknown) => ({ status, contentType: 'application/json', body: JSON.stringify(body) });

async function open(page: Page, status = 202, query = '') {
  const sent: unknown[] = [];
  await page.route('**/admin/v1/auth/reset-requests', (route) => {
    sent.push(route.request().postDataJSON());
    return route.fulfill(json(status, status === 202 ? { accepted: true } : { code: 'RATE_LIMITED' }));
  });
  await page.goto('/forgot-password' + query);
  return sent;
}

test.describe('Forgot password', () => {
  test('TC-LGN01-020-J01: the page shows the HF wording and who approves it', async ({ page }) => {
    // @tc TC-LGN01-020-J01
    await open(page);
    await expect(page.getByRole('heading', { name: 'Forgot your password?' })).toBeVisible();
    await expect(page.getByText(/approved by an administrator/)).toBeVisible();
    await expect(page.getByTestId('forgot-who')).toContainText('Platform Super Administrator');
    await expect(page.getByText(/Demo accounts/)).toHaveCount(0);
    await page.screenshot({ path: 'tests/screenshots/forgot-password-j01.png', fullPage: true });
  });

  test('TC-LGN01-020-E01: an empty username is marked and nothing is sent', async ({ page }) => {
    // @tc TC-LGN01-020-E01
    const sent = await open(page);
    await page.getByRole('button', { name: 'Ask for a reset' }).click();
    await expect(page.getByText('Enter your username.')).toBeVisible();
    expect(sent).toHaveLength(0);
  });

  test('TC-LGN01-020-J02: the username and the choice are sent and the approver is said to be asked', async ({ page }) => {
    // @tc TC-LGN01-020-J02
    const sent = await open(page);
    await page.getByLabel(/Username/).fill('meera@abc.example');
    await page.getByLabel('What do you need to reset?').selectOption('both');
    await page.getByRole('button', { name: 'Ask for a reset' }).click();
    await expect(page.getByTestId('reset-asked')).toContainText('The approver was asked');
    expect(sent).toEqual([{ username: 'meera@abc.example', kind: 'both' }]);
    await page.screenshot({ path: 'tests/screenshots/forgot-password-j02.png', fullPage: true });
  });

  test('TC-LGN01-020-E02: a known and an unknown username see the same text', async ({ page }) => {
    // @tc TC-LGN01-020-E02
    await open(page);
    const texts: string[] = [];
    for (const name of ['known@abc.example', 'nobody@abc.example']) {
      await page.reload();
      await page.getByLabel(/Username/).fill(name);
      await page.getByRole('button', { name: 'Ask for a reset' }).click();
      texts.push((await page.getByTestId('reset-asked').textContent()) ?? '');
    }
    expect(texts[0]).toBe(texts[1]);
    expect(texts[0]).not.toMatch(/no account|not found|unknown/i);
  });

  test('TC-LGN01-020-S01: past the limit the page shows the standard limit message and nothing about the account', async ({ page }) => {
    // @tc TC-LGN01-020-S01
    await open(page, 429);
    await page.getByLabel(/Username/).fill('meera@abc.example');
    await page.getByRole('button', { name: 'Ask for a reset' }).click();
    await expect(page.getByText(/Too many tries/)).toBeVisible();
    await expect(page.getByTestId('reset-asked')).toHaveCount(0);
  });

  test('TC-LGN01-020-J03: opened from I cannot use my app it starts at the app choice', async ({ page }) => {
    // @tc TC-LGN01-020-J03
    await open(page, 202, '?kind=second_factor');
    await expect(page.getByLabel('What do you need to reset?')).toHaveValue('second_factor');
    await open(page, 202, '?kind=sms');
    await expect(page.getByLabel('What do you need to reset?')).toHaveValue('password');
  });

  test('TC-LGN01-020-J04: Back to sign in returns to the sign-in page', async ({ page }) => {
    // @tc TC-LGN01-020-J04
    await open(page);
    await page.getByRole('button', { name: 'Back to sign in' }).click();
    await expect(page).toHaveURL(/\/login/);
  });
});
