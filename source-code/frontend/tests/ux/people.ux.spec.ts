/**
 * @file     tests/ux/people.ux.spec.ts
 * @module   Users
 * @description
 *   Layout check of the question that comes before a removal or a reset.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-04
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT04-013, US-TEN09-013
 * @subtask  ST-PLT04-013-FE-02
 * @contract C-PLT04-06
 *
 * Runs against the real console page in a browser; the admin API is stood in for by `page.route`, so no back end is needed.
 */
import { expect, test } from '@playwright/test';

const json = (status: number, body: unknown) => ({ status, contentType: 'application/json', body: JSON.stringify(body) });

test('UX-PLT-04-confirm: the question sits in the action cell, the first button is the main one, nothing scrolls sideways', async ({ page }) => {
  // @tc UX-PLT-04-confirm
  await page.route('**/admin/v1/auth/me', (route) => route.fulfill(json(200, { role: 'platform_super_admin' })));
  await page.route('**/admin/v1/users', (route) => route.fulfill(json(200, { items: [{ id: '11111111-1111-4111-8111-111111111111', username: 'help@dm.example', role: 'platform_support', status: 'active', locked: false, tenant_id: null }] })));
  await page.goto('/platform/administrators', { timeout: 20_000 });
  await page.getByRole('button', { name: 'Remove' }).click({ timeout: 20_000 });
  const confirm = page.getByTestId('confirm');
  await expect(confirm).toBeVisible();
  const [cell, box, yes, no] = [await page.locator('td').last().boundingBox(), await confirm.boundingBox(), await page.getByRole('button', { name: 'Yes, remove' }).boundingBox(), await page.getByRole('button', { name: 'Cancel' }).boundingBox()];
  expect((box?.x ?? 0) >= (cell?.x ?? 0) - 1 && (box?.x ?? 0) + (box?.width ?? 0) <= (cell?.x ?? 0) + (cell?.width ?? 0) + 1).toBe(true);
  expect((yes?.x ?? 0) < (no?.x ?? 0)).toBe(true);
  await expect(page.getByRole('button', { name: 'Yes, remove' })).toHaveClass(/btn-primary/);
  expect(await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth)).toBe(true);
  await page.screenshot({ path: 'tests/screenshots/ux-plt-04-confirm.png', fullPage: true });
});
