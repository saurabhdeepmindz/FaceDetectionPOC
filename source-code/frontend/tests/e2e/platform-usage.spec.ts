/**
 * @file     tests/e2e/platform-usage.spec.ts
 * @module   Platform usage
 * @description
 *   Browser tests of the Platform Usage Report page.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-03
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT03-009, US-PLT03-010, US-PLT03-011
 * @subtask  ST-PLT03-009-FE-13
 * @contract C-PLT03-01, C-PLT03-02
 *
 * Runs against the real console page in a browser; the admin API is stood in for by `page.route`, so no back end is needed.
 */
import { expect, test } from '@playwright/test';
import type { Page } from '@playwright/test';

const json = (status: number, body: unknown) => ({ status, contentType: 'application/json', body: JSON.stringify(body) });
const asRole = (page: Page, role: string) => page.route('**/admin/v1/auth/me', (route) => route.fulfill(json(200, { role })));
const ONE = 'a1b2c3d4-0000-4000-8000-000000000001';
const row = (id: string, name: string, code: string, over: Record<string, unknown> = {}) => ({ tenant_id: id, name, code, status: 'active', checks: 10, matched: 6, not_matched: 4, refused: 2, spoof: 1, photos: 12, ...over });
const report = (over: Record<string, unknown> = {}) => ({ from: '2026-12', to: '2026-12', current_month: '2026-12', oldest_month: '2025-01', empty: false, sums_agree: true, rows: [row(ONE, 'Alpha Industries', 'ALPHA'), row('a1b2c3d4-0000-4000-8000-000000000002', '<b>Beta</b>', 'BETA', { checks: 0, matched: 0, not_matched: 0, refused: 0, spoof: 0, photos: 0, status: 'suspended' })], total: { checks: 10, matched: 6, not_matched: 4, refused: 2, spoof: 1, photos: 12 }, tenant_options: [{ id: ONE, name: 'Alpha Industries', code: 'ALPHA' }, { id: 'a1b2c3d4-0000-4000-8000-000000000002', name: '<b>Beta</b>', code: 'BETA' }], ...over });

test.describe('Platform usage report', () => {
  test('TC-PLT03-009-J30: a row for each tenant, a total, the how-counted box and names as plain text', async ({ page }) => {
    // @tc TC-PLT03-009-J30
    await asRole(page, 'platform_super_admin');
    await page.route('**/admin/v1/usage', (route) => route.fulfill(json(200, report())));
    await page.goto('/platform/usage');
    await expect(page.getByRole('heading', { name: 'Platform Usage Report', level: 1 })).toBeVisible();
    await expect(page.getByTestId('usage-row')).toHaveCount(2);
    await expect(page.getByTestId('usage-row').nth(1)).toContainText('<b>Beta</b> (BETA) (suspended)');
    await expect(page.getByTestId('usage-total')).toContainText('All tenants');
    await expect(page.getByTestId('usage-how')).toContainText('does not price or invoice');
    await page.screenshot({ path: 'tests/screenshots/platform-usage-j30-page.png', fullPage: true });
  });

  test('TC-PLT03-009-J31: choosing a period and a tenant asks again and shows them in the address', async ({ page }) => {
    // @tc TC-PLT03-009-J31
    await asRole(page, 'platform_support');
    const asked: string[] = [];
    await page.route('**/admin/v1/usage**', (route) => {
      const url = new URL(route.request().url());
      asked.push(url.search);
      return route.fulfill(json(200, report({ from: url.searchParams.get('from') ?? '2026-12', to: url.searchParams.get('to') ?? '2026-12' })));
    });
    await page.goto('/platform/usage');
    await page.getByLabel('From month', { exact: true }).selectOption('2026-10');
    await page.getByLabel('Tenant', { exact: true }).selectOption(ONE);
    await expect(page).toHaveURL(new RegExp(`from=2026-10&to=2026-12&tenant=${ONE}`));
    expect(asked.at(-1)).toBe(`?from=2026-10&to=2026-12&tenant=${ONE}`);
  });

  test('TC-PLT03-009-J32: the period in the address is read when the page opens', async ({ page }) => {
    // @tc TC-PLT03-009-J32
    await asRole(page, 'platform_super_admin');
    const asked: string[] = [];
    await page.route('**/admin/v1/usage**', (route) => {
      asked.push(new URL(route.request().url()).search);
      return route.fulfill(json(200, report({ from: '2026-11', to: '2026-12' })));
    });
    await page.goto('/platform/usage?from=2026-11&to=2026-12&tenant=bad%20id');
    await expect(page.getByTestId('usage-table')).toBeVisible();
    expect(asked[0]).toBe('?from=2026-11&to=2026-12');
  });

  test('TC-PLT03-010-J30: a period with no checks shows No checks in this period and keeps the export', async ({ page }) => {
    // @tc TC-PLT03-010-J30
    await asRole(page, 'platform_super_admin');
    await page.route('**/admin/v1/usage', (route) => route.fulfill(json(200, report({ empty: true, total: { checks: 0, matched: 0, not_matched: 0, refused: 0, spoof: 0, photos: 0 } }))));
    await page.goto('/platform/usage');
    await expect(page.getByText('No checks in this period')).toBeVisible();
    await expect(page.getByRole('button', { name: 'Export CSV', exact: true })).toBeVisible();
  });

  test('TC-PLT03-011-J30: Export CSV downloads a file named for the period', async ({ page }) => {
    // @tc TC-PLT03-011-J30
    await asRole(page, 'platform_support');
    await page.route('**/admin/v1/usage**', (route) => {
      const q = new URL(route.request().url()).searchParams;
      return q.get('format') === 'csv' ? route.fulfill({ status: 200, contentType: 'text/csv', body: 'Tenant,Code,Status,Checks,Matched\r\nAlpha,ALPHA,active,10,6\r\n' }) : route.fulfill(json(200, report()));
    });
    await page.goto('/platform/usage');
    const download = page.waitForEvent('download');
    await page.getByRole('button', { name: 'Export CSV', exact: true }).click();
    expect((await download).suggestedFilename()).toBe('platform-usage-2026-12.csv');
    await expect(page.getByTestId('usage-note')).toHaveText('The CSV was downloaded.');
  });

  test('TC-PLT03-011-J31: too many exports is said in words', async ({ page }) => {
    // @tc TC-PLT03-011-J31
    await asRole(page, 'platform_super_admin');
    await page.route('**/admin/v1/usage**', (route) => (new URL(route.request().url()).searchParams.get('format') === 'csv' ? route.fulfill(json(429, {})) : route.fulfill(json(200, report()))));
    await page.goto('/platform/usage');
    await page.getByRole('button', { name: 'Export CSV', exact: true }).click();
    await expect(page.getByTestId('usage-note')).toContainText('Too many exports');
  });

  test('TC-PLT03-009-J33: a failed read shows a retry and an ended session opens the Session ended page', async ({ page }) => {
    // @tc TC-PLT03-009-J33
    await asRole(page, 'platform_super_admin');
    let failing = true;
    await page.route('**/admin/v1/usage', (route) => route.fulfill(failing ? json(500, {}) : json(200, report())));
    await page.goto('/platform/usage');
    await expect(page.getByTestId('usage-failed')).toBeVisible();
    failing = false;
    await page.getByRole('button', { name: 'Try again' }).click();
    await expect(page.getByTestId('usage-table')).toBeVisible();
    await page.route('**/admin/v1/usage', (route) => route.fulfill(json(401, {})));
    await page.reload();
    await expect(page).toHaveURL(/session-ended/);
  });
});
