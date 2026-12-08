/**
 * @file     tests/ux/users.ux.spec.ts
 * @module   Users
 * @description
 *   UX checks of the user list.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-003
 * @subtask  ST-LGN01-003-FE-08
 *
 * Runs against the real console page in a browser; the admin API is stood in for by `page.route`, so no back end is needed.
 */
import { expect, test } from '@playwright/test';
import type { Page } from '@playwright/test';

const json = (status: number, body: unknown) => ({ status, contentType: 'application/json', body: JSON.stringify(body) });
const asRole = (page: Page, role: string) => page.route('**/admin/v1/auth/me', (route) => route.fulfill(json(200, { role })));
const ID = '11111111-1111-4111-8111-111111111111';
const row = (over: Record<string, unknown> = {}) => ({ id: ID, username: 'viewer@abc.example', role: 'tenant_viewer', status: 'active', locked: true, tenant_id: 'x', ...over });

test.describe('UX of the user list', () => {
  test('UX-LGN-01-users: four columns, a warning badge for a locked person and an outline Unlock button', async ({ page }) => {
    // @tc UX-LGN-01-users
    await asRole(page, 'tenant_admin');
    await page.route('**/admin/v1/users', (route) => route.fulfill(json(200, { items: [row()] })));
    await page.goto('/users');
    await expect(page.locator('th')).toHaveText(['Person', 'Role', 'State', 'Action']);
    expect(await page.locator('.badge').first().evaluate((el) => getComputedStyle(el).backgroundColor)).not.toBe('rgba(0, 0, 0, 0)');
    const button = page.getByRole('button', { name: 'Unlock' });
    expect(await button.evaluate((el) => getComputedStyle(el).backgroundColor)).not.toBe('rgb(0, 100, 107)');
    const disable = page.getByRole('button', { name: 'Disable' });
    await expect(disable).toBeVisible();
    expect(await disable.evaluate((el) => getComputedStyle(el).backgroundColor)).not.toBe('rgb(0, 100, 107)');
    const send = page.getByRole('button', { name: 'Send invitation' });
    await expect(send).toBeVisible();
    expect(await send.evaluate((el) => getComputedStyle(el).backgroundColor)).toBe('rgb(0, 100, 107)');
    const form = await page.getByTestId('invite-form').boundingBox();
    const table = await page.locator('table').boundingBox();
    expect(form && table && form.y + form.height <= table.y).toBe(true);
    await page.screenshot({ path: 'tests/screenshots/ux-lgn-01-users.png' });
  });
});
