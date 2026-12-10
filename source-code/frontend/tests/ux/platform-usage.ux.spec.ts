/**
 * @file     tests/ux/platform-usage.ux.spec.ts
 * @module   Platform usage
 * @description
 *   UX checks of the Platform Usage Report page.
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

test.describe('UX of the platform usage report', () => {
  test('UX-PLT-03-platform-usage: the table is above the how-counted box, the total row is shown and nothing scrolls sideways', async ({ page }) => {
    // @tc UX-PLT-03-platform-usage
    await asRole(page, 'platform_super_admin');
    await page.route('**/admin/v1/usage', (route) => route.fulfill(json(200, report({ sums_agree: false }))));
    await page.goto('/platform/usage');
    await expect(page.locator('.card')).toHaveCount(2);
    const [table, how] = [await page.getByTestId('usage-table').boundingBox(), await page.getByTestId('usage-how').boundingBox()];
    expect((table?.y ?? 0) + (table?.height ?? 0) <= (how?.y ?? 0) + 1).toBe(true);
    expect(await page.getByTestId('usage-not-agree').evaluate((el) => getComputedStyle(el).backgroundColor)).not.toBe('rgba(0, 0, 0, 0)');
    await expect(page.getByTestId('usage-total')).toBeVisible();
    expect(await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth)).toBe(true);
    await page.screenshot({ path: 'tests/screenshots/ux-plt-03-platform-usage.png', fullPage: true });
  });
});
