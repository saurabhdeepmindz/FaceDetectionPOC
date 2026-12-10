/**
 * @file     tests/e2e/action-log.spec.ts
 * @module   Platform action log
 * @description
 *   Browser tests of the Action Log screen.
 *   In plain words: a Super Administrator and a Support person read the log; a filter and more rows work.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-04
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT04-007
 * @subtask  ST-PLT04-007-FE-07
 * @contract C-PLT04-07
 */
import { expect, test } from '@playwright/test';
import type { Page } from '@playwright/test';

const json = (status: number, body: unknown) => ({ status, contentType: 'application/json', body: JSON.stringify(body) });
const asRole = (page: Page, role: string) => page.route('**/admin/v1/auth/me', (route) => route.fulfill(json(200, { role })));
const ROW = { id: 9, at: '2026-12-08T10:00:00+00:00', by: 'ab***@x.com', action: 'role_changed', target: 'cd***@y.com', result: 'success' };
const URLS = { timeout: 20_000 };

test.describe('Action log', () => {
  test('TC-PLT04-007-J30: a super administrator reads the log, filters it and sees more rows', async ({ page }) => {
    // @tc TC-PLT04-007-J30
    await asRole(page, 'platform_super_admin');
    const asked: string[] = [];
    await page.route('**/admin/v1/platform-audit**', (route) => {
      asked.push(new URL(route.request().url()).search);
      const before = new URL(route.request().url()).searchParams.get('before');
      return route.fulfill(json(200, before ? { items: [{ ...ROW, id: 8, action: 'user_added' }], next_before: null } : { items: [ROW], next_before: 9 }));
    });
    await page.goto('/platform/action-log', { timeout: URLS.timeout });
    await expect(page.getByRole('heading', { name: 'Action Log', level: 1 })).toBeVisible(URLS);
    await expect(page.getByTestId('action-log-row')).toContainText('2026-12-08 15:30 (IST)', URLS);
    await page.getByRole('button', { name: 'Show more' }).click();
    await expect(page.getByTestId('action-log-row')).toHaveCount(2, URLS);
    await page.getByTestId('al-from').fill('2026-12-01');
    await page.getByRole('button', { name: 'Show' }).click();
    await expect.poll(() => asked.some((s) => s.includes('from=2026-12-01'))).toBe(true);
    await page.screenshot({ path: 'tests/screenshots/action-log-j30.png', fullPage: true });
  });

  test('TC-PLT04-007-J31: support reads the log and is told it is read only; the menu shows the item', async ({ page }) => {
    // @tc TC-PLT04-007-J31
    await asRole(page, 'platform_support');
    await page.route('**/admin/v1/platform-audit**', (route) => route.fulfill(json(200, { items: [ROW], next_before: null })));
    await page.goto('/platform/action-log', { timeout: URLS.timeout });
    await expect(page.getByTestId('action-log-readonly')).toBeVisible(URLS);
    await expect(page.getByRole('navigation').getByRole('link', { name: 'Action Log' })).toBeVisible();
    await expect(page.getByRole('navigation').getByRole('link', { name: 'Platform Administrator Users' })).toBeVisible();
  });

  test('TC-PLT04-007-J32: a 401 opens the Session ended page with this page to return to', async ({ page }) => {
    // @tc TC-PLT04-007-J32
    await asRole(page, 'platform_super_admin');
    await page.route('**/admin/v1/platform-audit**', (route) => route.fulfill(json(401, {})));
    await page.goto('/platform/action-log', { timeout: URLS.timeout });
    await expect(page).toHaveURL(/session-ended\?return_to=%2Fplatform%2Faction-log/, URLS);
  });
});
