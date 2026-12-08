/**
 * @file     tests/e2e/api-keys.spec.ts
 * @module   ApiKeys
 * @description
 *   Browser tests of the API keys page.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-05
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN05-001, US-TEN05-002, US-TEN05-003
 * @subtask  ST-TEN05-001-FE-07
 *
 * Runs against the real console page in a browser; the admin API is stood in for by `page.route`, so no back end is needed.
 */
import { expect, test } from '@playwright/test';
import type { Page } from '@playwright/test';

const json = (status: number, body: unknown) => ({ status, contentType: 'application/json', body: JSON.stringify(body) });
const asRole = (page: Page, role: string) => page.route('**/admin/v1/auth/me', (route) => route.fulfill(json(200, { role })));
const ID = 'fdk_abcdefgh1234';
const key = (over: Record<string, unknown> = {}) => ({ key_id: ID, label: 'Gate terminal', scopes: ['enroll', 'recognize'], status: 'active', created_at: '2026-12-08T10:00:00Z', last_used_at: null, revoked_at: null, ...over });

test.describe('API keys', () => {
  test('TC-TEN05-001-J30: a tenant administrator sees the keys, with no secret in the list', async ({ page }) => {
    // @tc TC-TEN05-001-J30
    await asRole(page, 'tenant_admin');
    await page.route('**/admin/v1/keys', (route) => route.fulfill(json(200, { items: [key(), key({ key_id: 'fdk_zzzzzzzz9999', label: 'Old', status: 'revoked', revoked_at: '2026-12-07T10:00:00Z' })] })));
    await page.goto('/api-keys');
    await expect(page.getByRole('heading', { name: 'API Keys', level: 1 })).toBeVisible();
    await expect(page.getByTestId('key-row')).toHaveCount(2);
    await expect(page.getByRole('button', { name: 'Revoke' })).toHaveCount(1);
    await expect(page.getByTestId('key-row').first()).toContainText('Enrolment, Recognition');
    await page.screenshot({ path: 'tests/screenshots/api-keys-j30-list.png' });
  });

  test('TC-TEN05-002-J31: making a key shows the whole key once and the list then holds only its id', async ({ page }) => {
    // @tc TC-TEN05-002-J31
    await asRole(page, 'tenant_admin');
    let made = false;
    const sent: unknown[] = [];
    const headers: string[] = [];
    await page.route('**/admin/v1/keys', async (route) => {
      if (route.request().method() === 'POST') {
        made = true;
        sent.push(route.request().postDataJSON());
        headers.push(route.request().headers()['x-fdapi-console']);
        return route.fulfill(json(201, { key_id: ID, key: `${ID}.s3cretvalue`, label: 'Gate terminal', scopes: ['enroll'] }));
      }
      return route.fulfill(json(200, { items: made ? [key({ scopes: ['enroll'] })] : [] }));
    });
    await page.goto('/api-keys');
    await expect(page.getByTestId('empty')).toBeVisible();
    await page.getByLabel(/^Label/).fill('Gate terminal');
    await page.getByLabel('Recognition').uncheck();
    await page.getByRole('button', { name: 'Make key' }).click();
    await expect(page.getByTestId('new-key')).toHaveText(`${ID}.s3cretvalue`);
    await expect(page.getByTestId('key-secret-warning')).toContainText('only once');
    await expect(page.getByTestId('key-row')).toHaveCount(1);
    expect(sent).toEqual([{ label: 'Gate terminal', scopes: ['enroll'] }]);
    expect(headers).toEqual(['1']);
    await page.screenshot({ path: 'tests/screenshots/api-keys-j31-secret.png' });
    await page.getByRole('button', { name: 'I have saved it' }).click();
    await expect(page.getByTestId('key-secret')).toHaveCount(0);
    await expect(page.locator('body')).not.toContainText('s3cretvalue');
    await page.reload();
    await expect(page.locator('body')).not.toContainText('s3cretvalue');
  });

  test('TC-TEN05-003-J32: revoke asks first, then the key shows as revoked', async ({ page }) => {
    // @tc TC-TEN05-003-J32
    await asRole(page, 'tenant_admin');
    let revoked = false;
    await page.route('**/admin/v1/keys', (route) => route.fulfill(json(200, { items: [key(revoked ? { status: 'revoked', revoked_at: '2026-12-08T11:00:00Z' } : {})] })));
    await page.route(`**/admin/v1/keys/${ID}/revoke`, (route) => {
      revoked = true;
      return route.fulfill(json(200, { revoked: true }));
    });
    await page.goto('/api-keys');
    await page.getByRole('button', { name: 'Revoke' }).click();
    await expect(page.getByText('Anything that uses it stops working.')).toBeVisible();
    await page.screenshot({ path: 'tests/screenshots/api-keys-j32-confirm.png' });
    await page.getByRole('button', { name: 'Keep it' }).click();
    expect(revoked).toBe(false);
    await page.getByRole('button', { name: 'Revoke' }).click();
    await page.getByRole('button', { name: 'Yes, revoke' }).click();
    await expect(page.getByTestId('revoke-revoked')).toBeVisible();
    await expect(page.getByRole('button', { name: 'Revoke' })).toHaveCount(0);
    await expect(page.getByTestId('key-row')).toContainText('Revoked');
  });

  test('TC-TEN05-002-E30: a refused make shows its own note and no key', async ({ page }) => {
    // @tc TC-TEN05-002-E30
    await asRole(page, 'tenant_admin');
    await page.route('**/admin/v1/keys', (route) => (route.request().method() === 'POST' ? route.fulfill(json(400, { request_id: 'r', outcome: 'error', data: null, error: { code: 'bad', message: 'x', hint: null } })) : route.fulfill(json(200, { items: [] }))));
    await page.goto('/api-keys');
    await page.getByLabel(/^Label/).fill('Gate');
    await page.getByRole('button', { name: 'Make key' }).click();
    await expect(page.getByTestId('key-invalid')).toBeVisible();
    await expect(page.getByTestId('key-secret')).toHaveCount(0);
  });

  test('TC-TEN05-001-E31: an ended session opens the Session ended page', async ({ page }) => {
    // @tc TC-TEN05-001-E31
    await asRole(page, 'tenant_admin');
    await page.route('**/admin/v1/keys', (route) => route.fulfill(json(401, { request_id: 'r', outcome: 'error', data: null, error: { code: 'unauthorized', message: 'x', hint: null } })));
    await page.goto('/api-keys');
    await expect(page).toHaveURL(/session-ended\?return_to=%2Fapi-keys/);
  });
});
