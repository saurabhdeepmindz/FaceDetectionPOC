/**
 * @file     tests/e2e/people.spec.ts
 * @module   Users
 * @description
 *   Browser tests of removing a platform administrator, of resetting a second factor and of the View-only Support view.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-04
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT04-013, US-PLT04-014, US-TEN09-013
 * @subtask  ST-PLT04-013-FE-02
 * @contract C-PLT04-06, C-TEN09-05
 *
 * Runs against the real console page in a browser; the admin API is stood in for by `page.route`, so no back end is needed.
 */
import { expect, test } from '@playwright/test';
import type { Page } from '@playwright/test';

const json = (status: number, body: unknown) => ({ status, contentType: 'application/json', body: JSON.stringify(body) });
const err = (status: number, code: string) => json(status, { request_id: 'r', outcome: 'error', data: null, error: { code, message: 'x', hint: null } });
const asRole = (page: Page, role: string) => page.route('**/admin/v1/auth/me', (route) => route.fulfill(json(200, { role })));
const A = '11111111-1111-4111-8111-111111111111';
const B = '22222222-2222-4222-8222-222222222222';
const person = (id: string, username: string, role: string, over: Record<string, unknown> = {}) => ({ id, username, role, status: 'active', locked: false, tenant_id: null, ...over });
const LIST = { items: [person(A, 'help@dm.example', 'platform_support'), person(B, 'root2@dm.example', 'platform_super_admin')] };
const T = { timeout: 20_000 };

async function list(page: Page, body: unknown = LIST) {
  await page.route('**/admin/v1/users', (route) => (route.request().method() === 'GET' ? route.fulfill(json(200, body)) : route.fallback()));
}

test.describe('People', () => {
  test('TC-PLT04-013-J30: Remove asks first, then the row goes and the page says who was removed', async ({ page }) => {
    // @tc TC-PLT04-013-J30
    await asRole(page, 'platform_super_admin');
    await list(page);
    const sent: string[] = [];
    await page.route(`**/admin/v1/users/${A}`, (route) => {
      sent.push(`${route.request().method()} ${route.request().headers()['x-fdapi-console']}`);
      return route.fulfill({ status: 204 });
    });
    await page.goto('/platform/administrators', T);
    await expect(page.getByTestId('user-row')).toHaveCount(2, T);
    await page.getByTestId('user-row').first().getByRole('button', { name: 'Remove' }).click();
    await expect(page.getByTestId('confirm')).toContainText('Remove help@dm.example?');
    expect(sent).toEqual([]);
    await page.screenshot({ path: 'tests/screenshots/people-j30-confirm.png', fullPage: true });
    await page.getByRole('button', { name: 'Yes, remove' }).click();
    await expect(page.getByTestId('removed-notice')).toHaveText('help@dm.example was removed. They can no longer sign in.');
    await expect(page.getByTestId('user-row')).toHaveCount(1);
    expect(sent).toEqual(['DELETE 1']);
    await page.screenshot({ path: 'tests/screenshots/people-j30-removed.png', fullPage: true });
  });

  test('TC-PLT04-013-J31: Cancel in the question sends nothing', async ({ page }) => {
    // @tc TC-PLT04-013-J31
    await asRole(page, 'platform_super_admin');
    await list(page);
    let calls = 0;
    await page.route(`**/admin/v1/users/${A}`, (route) => {
      calls += 1;
      return route.fulfill({ status: 204 });
    });
    await page.goto('/platform/administrators', T);
    await page.getByTestId('user-row').first().getByRole('button', { name: 'Remove' }).click();
    await page.getByRole('button', { name: 'Cancel' }).click();
    await expect(page.getByTestId('confirm')).toHaveCount(0);
    await expect(page.getByTestId('user-row')).toHaveCount(2);
    expect(calls).toBe(0);
  });

  test('TC-PLT04-013-J32: the last Super Administrator is refused in words and the row stays', async ({ page }) => {
    // @tc TC-PLT04-013-J32
    await asRole(page, 'platform_super_admin');
    await list(page);
    await page.route(`**/admin/v1/users/${B}`, (route) => route.fulfill(err(409, 'LAST_SUPER_ADMIN')));
    await page.goto('/platform/administrators', T);
    await page.getByTestId('user-row').nth(1).getByRole('button', { name: 'Remove' }).click();
    await page.getByRole('button', { name: 'Yes, remove' }).click();
    await expect(page.getByTestId('change-last_super_admin')).toContainText('Make another administrator a Super Administrator first');
    await expect(page.getByTestId('user-row')).toHaveCount(2);
  });

  test('TC-PLT04-017-J30: the platform removes a tenant Administrator; the last one of a tenant is refused in words', async ({ page }) => {
    // @tc TC-PLT04-017-J30
    await asRole(page, 'platform_super_admin');
    await list(page, { items: [person(A, 'boss@abc.example', 'tenant_admin', { tenant_id: '11111111-1111-4111-8111-111111111111' }), person(B, 'boss2@abc.example', 'tenant_admin', { tenant_id: '11111111-1111-4111-8111-111111111111' })] });
    await page.route(`**/admin/v1/users/${A}`, (route) => route.fulfill({ status: 204 }));
    await page.route(`**/admin/v1/users/${B}`, (route) => route.fulfill(err(409, 'LAST_TENANT_ADMIN')));
    await page.goto('/platform/administrators', T);
    await page.getByTestId('user-row').first().getByRole('button', { name: 'Remove' }).click();
    await page.getByRole('button', { name: 'Yes, remove' }).click();
    await expect(page.getByTestId('removed-notice')).toHaveText('boss@abc.example was removed. They can no longer sign in.');
    await page.getByTestId('user-row').first().getByRole('button', { name: 'Remove' }).click();
    await page.getByRole('button', { name: 'Yes, remove' }).click();
    await expect(page.getByTestId('change-last_tenant_admin')).toContainText('Invite another Administrator for this tenant first');
    await page.screenshot({ path: 'tests/screenshots/people-j34-last-tenant-admin.png', fullPage: true });
  });

  test('TC-TEN09-013-J30: a tenant administrator resets the second factor of a viewer after a question', async ({ page }) => {
    // @tc TC-TEN09-013-J30
    await asRole(page, 'tenant_admin');
    await list(page, { items: [person(A, 'v1@abc.example', 'tenant_viewer')] });
    const sent: string[] = [];
    await page.route(`**/admin/v1/users/${A}/reset-mfa`, (route) => {
      sent.push(route.request().method());
      return route.fulfill(json(200, { sent: true }));
    });
    await page.goto('/users', T);
    await page.getByRole('button', { name: 'Reset second factor' }).click(T);
    await expect(page.getByTestId('confirm')).toContainText('sent an e-mail link');
    await page.getByRole('button', { name: 'Yes, reset' }).click();
    await expect(page.getByTestId('change-factor_reset')).toContainText('Second factor reset');
    expect(sent).toEqual(['POST']);
  });

  test('TC-TEN09-013-J31: mail that did not go and nothing to reset are said in words', async ({ page }) => {
    // @tc TC-TEN09-013-J31
    await asRole(page, 'tenant_admin');
    await list(page, { items: [person(A, 'v1@abc.example', 'tenant_viewer')] });
    let status = 503;
    await page.route(`**/admin/v1/users/${A}/reset-mfa`, (route) => route.fulfill(err(status, 'X')));
    await page.goto('/users', T);
    await page.getByRole('button', { name: 'Reset second factor' }).click(T);
    await page.getByRole('button', { name: 'Yes, reset' }).click();
    await expect(page.getByTestId('change-factor_mail_failed')).toContainText('nothing was changed');
    status = 409;
    await page.getByRole('button', { name: 'Reset second factor' }).click();
    await page.getByRole('button', { name: 'Yes, reset' }).click();
    await expect(page.getByTestId('change-nothing_to_reset')).toBeVisible();
  });

  test('TC-PLT04-014-J30: View-only Support sees the list and the note and no action', async ({ page }) => {
    // @tc TC-PLT04-014-J30
    await asRole(page, 'platform_support');
    await list(page, { items: LIST.items, read_only: true });
    await page.goto('/platform/administrators', T);
    await expect(page.getByTestId('read-only-note')).toContainText('View-only Support', T);
    await expect(page.getByTestId('user-row')).toHaveCount(2);
    await expect(page.getByTestId('user-row').getByRole('button')).toHaveCount(0);
    await expect(page.getByTestId('user-row').getByRole('combobox')).toHaveCount(0);
    await expect(page.getByTestId('invite-form')).toHaveCount(0);
    await page.screenshot({ path: 'tests/screenshots/people-j30-support.png', fullPage: true });
  });

  test('TC-PLT04-013-J33: a 401 on a removal opens Session ended with this page to return to', async ({ page }) => {
    // @tc TC-PLT04-013-J33
    await asRole(page, 'platform_super_admin');
    await list(page);
    await page.route(`**/admin/v1/users/${A}`, (route) => route.fulfill(json(401, {})));
    await page.goto('/platform/administrators', T);
    await page.getByTestId('user-row').first().getByRole('button', { name: 'Remove' }).click();
    await page.getByRole('button', { name: 'Yes, remove' }).click();
    await expect(page).toHaveURL(/session-ended\?return_to=%2Fplatform%2Fadministrators/, T);
  });
});
