/**
 * @file     tests/ux/api-keys.ux.spec.ts
 * @module   ApiKeys
 * @description
 *   UX tests of the API keys page: look and place.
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

test.describe('UX of the API keys page', () => {
  test('UX-TEN-05-keys: seven columns, the make form above the table, the key panel above both, a primary Make key and an outline Revoke', async ({ page }) => {
    // @tc UX-TEN-05-keys
    await asRole(page, 'tenant_admin');
    let made = false;
    await page.route('**/admin/v1/keys', (route) => {
      if (route.request().method() === 'POST') {
        made = true;
        return route.fulfill(json(201, { key_id: ID, key: `${ID}.s3cretvalue`, label: 'Gate', scopes: ['enroll'] }));
      }
      return route.fulfill(json(200, { items: [{ key_id: ID, label: 'Gate', scopes: ['enroll'], status: 'active', created_at: '2026-12-08T10:00:00Z', last_used_at: null, revoked_at: null }] }));
    });
    await page.goto('/api-keys');
    await expect(page.locator('th')).toHaveText(['Label', 'Key ID', 'Allowed', 'State', 'Made', 'Last used', 'Action']);
    const make = page.getByRole('button', { name: 'Make key' });
    expect(await make.evaluate((el) => getComputedStyle(el).backgroundColor)).toBe('rgb(0, 100, 107)');
    const revoke = page.getByRole('button', { name: 'Revoke' });
    expect(await revoke.evaluate((el) => getComputedStyle(el).backgroundColor)).not.toBe('rgb(0, 100, 107)');
    const form = await page.getByTestId('key-form').boundingBox();
    const table = await page.locator('table').boundingBox();
    expect(form && table && form.y + form.height <= table.y).toBe(true);
    await page.getByLabel(/^Label/).fill('Gate');
    await make.click();
    expect(made).toBe(true);
    const panel = await page.getByTestId('key-secret').boundingBox();
    const form2 = await page.getByTestId('key-form').boundingBox();
    expect(panel && form2 && panel.y + panel.height <= form2.y).toBe(true);
    const text = await page.getByTestId('new-key').boundingBox();
    expect(text && text.x + text.width <= 1280).toBe(true);
    await page.screenshot({ path: 'tests/screenshots/ux-ten-05-keys.png' });
  });
});
