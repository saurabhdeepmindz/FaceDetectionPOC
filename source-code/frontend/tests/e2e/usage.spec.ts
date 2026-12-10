/**
 * @file     tests/e2e/usage.spec.ts
 * @module   Tenant usage
 * @description
 *   Browser tests of the Tenant Usage page.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-08
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN08-001, US-TEN08-002
 * @subtask  ST-TEN08-001-FE-08
 * @contract C-TEN08-01, C-TEN08-02
 *
 * Runs against the real console page in a browser; the admin API is stood in for by `page.route`, so no back end is needed.
 */
import { expect, test } from '@playwright/test';
import type { Page } from '@playwright/test';

const json = (status: number, body: unknown) => ({ status, contentType: 'application/json', body: JSON.stringify(body) });
const asRole = (page: Page, role: string) => page.route('**/admin/v1/auth/me', (route) => route.fulfill(json(200, { role })));
const report = (over: Record<string, unknown> = {}) => ({ month: '2026-12', allowance: 300000, checks_used: 186400, photos: 190000, share_percent: 62, limit_reached: false, warning_80: false, empty: false, oldest_month: '2026-10', days: [{ day: '2026-12-08', checks: 500, photos: 520 }, { day: '2026-12-07', checks: 0, photos: 0 }], ...over });

test.describe('Tenant usage', () => {
  test('TC-TEN08-001-J30: an administrator sees the meter and the days newest first', async ({ page }) => {
    // @tc TC-TEN08-001-J30
    await asRole(page, 'tenant_admin');
    await page.route('**/admin/v1/usage', (route) => route.fulfill(json(200, report())));
    await page.goto('/usage');
    await expect(page.getByRole('heading', { name: 'Tenant Usage', level: 1 })).toBeVisible();
    await expect(page.getByTestId('usage-used')).toHaveText('186,400 of 300,000 (62%)');
    await expect(page.getByTestId('usage-day').first()).toContainText('2026-12-08');
    await expect(page.getByTestId('usage-viewer')).toHaveCount(0);
    await page.screenshot({ path: 'tests/screenshots/usage-j30-page.png', fullPage: true });
  });

  test('TC-TEN08-001-J31: a viewer sees the read-only line, the 80% warning and can choose another month', async ({ page }) => {
    // @tc TC-TEN08-001-J31
    await asRole(page, 'tenant_viewer');
    const asked: string[] = [];
    await page.route('**/admin/v1/usage**', (route) => {
      const url = new URL(route.request().url());
      asked.push(url.searchParams.get('month') ?? '');
      return route.fulfill(json(200, url.searchParams.get('month') === '2026-11' ? report({ month: '2026-11', checks_used: 12, share_percent: 0, days: [{ day: '2026-11-30', checks: 12, photos: 12 }] }) : report({ warning_80: true })));
    });
    await page.goto('/usage');
    await expect(page.getByTestId('usage-viewer')).toContainText('You are signed in as a Viewer');
    await expect(page.getByTestId('usage-warning')).toBeVisible();
    await page.getByLabel('Month', { exact: true }).selectOption('2026-11');
    await expect(page.getByTestId('usage-day')).toHaveCount(1);
    expect(asked.filter((m) => m === '2026-11')).toHaveLength(1);
  });

  test('TC-TEN08-001-J32: nothing counted yet shows No usage yet', async ({ page }) => {
    // @tc TC-TEN08-001-J32
    await asRole(page, 'tenant_admin');
    await page.route('**/admin/v1/usage', (route) => route.fulfill(json(200, report({ empty: true, checks_used: 0, photos: 0, share_percent: 0, days: [{ day: '2026-12-08', checks: 0, photos: 0 }] }))));
    await page.goto('/usage');
    await expect(page.getByText('No usage yet')).toBeVisible();
  });

  test('TC-TEN08-002-J30: Export CSV downloads a file named for the period', async ({ page }) => {
    // @tc TC-TEN08-002-J30
    await asRole(page, 'tenant_admin');
    await page.route('**/admin/v1/usage', (route) => route.fulfill(json(200, report())));
    await page.route('**/admin/v1/usage/export**', (route) => route.fulfill({ status: 200, contentType: 'text/csv', body: 'day,checks,photos\r\n2026-12-08,500,520\r\n2026-12-07,0,0\r\n' }));
    await page.goto('/usage');
    const download = page.waitForEvent('download');
    await page.getByRole('button', { name: 'Export CSV', exact: true }).click();
    expect((await download).suggestedFilename()).toBe('usage-2026-12-07-2026-12-08.csv');
    await expect(page.getByTestId('usage-note')).toHaveText('The CSV was downloaded.');
  });

  test('TC-TEN08-002-J31: too many exports and a failed read are said in words', async ({ page }) => {
    // @tc TC-TEN08-002-J31
    await asRole(page, 'tenant_admin');
    await page.route('**/admin/v1/usage', (route) => route.fulfill(json(200, report())));
    await page.route('**/admin/v1/usage/export**', (route) => route.fulfill(json(429, { error: { code: 'RATE_LIMITED' } })));
    await page.goto('/usage');
    await page.getByRole('button', { name: 'Export CSV', exact: true }).click();
    await expect(page.getByTestId('usage-note')).toContainText('Too many exports');
  });

  test('TC-TEN08-001-J33: a failed read shows a retry that reads again', async ({ page }) => {
    // @tc TC-TEN08-001-J33
    await asRole(page, 'tenant_admin');
    let failing = true;
    await page.route('**/admin/v1/usage', (route) => route.fulfill(failing ? json(500, {}) : json(200, report())));
    await page.goto('/usage');
    await expect(page.getByTestId('usage-failed')).toBeVisible();
    failing = false;
    await page.getByRole('button', { name: 'Try again' }).click();
    await expect(page.getByTestId('usage-used')).toBeVisible();
  });

  test('TC-TEN08-001-J34: an ended session opens the Session ended page', async ({ page }) => {
    // @tc TC-TEN08-001-J34
    await asRole(page, 'tenant_admin');
    await page.route('**/admin/v1/usage', (route) => route.fulfill(json(401, {})));
    await page.goto('/usage');
    await expect(page).toHaveURL(/session-ended/);
  });
});
