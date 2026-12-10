/**
 * @file     tests/ux/usage.ux.spec.ts
 * @module   Tenant usage
 * @description
 *   UX checks of the Tenant Usage page.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-08
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN08-001, US-TEN08-002
 * @subtask  ST-TEN08-001-FE-09
 * @contract C-TEN08-01, C-TEN08-02
 *
 * Runs against the real console page in a browser; the admin API is stood in for by `page.route`, so no back end is needed.
 */
import { expect, test } from '@playwright/test';
import type { Page } from '@playwright/test';

const json = (status: number, body: unknown) => ({ status, contentType: 'application/json', body: JSON.stringify(body) });
const asRole = (page: Page, role: string) => page.route('**/admin/v1/auth/me', (route) => route.fulfill(json(200, { role })));
const report = (over: Record<string, unknown> = {}) => ({ month: '2026-12', allowance: 300000, checks_used: 186400, photos: 190000, share_percent: 62, limit_reached: false, warning_80: false, empty: false, oldest_month: '2026-10', days: [{ day: '2026-12-08', checks: 500, photos: 520 }, { day: '2026-12-07', checks: 0, photos: 0 }], ...over });

test.describe('UX of the tenant usage page', () => {
  test('UX-TEN-08-usage: the meter card is above the days card, the warning is coloured and the table has a total row', async ({ page }) => {
    // @tc UX-TEN-08-usage
    await asRole(page, 'tenant_admin');
    await page.route('**/admin/v1/usage', (route) => route.fulfill(json(200, report({ warning_80: true }))));
    await page.goto('/usage');
    await expect(page.locator('.card')).toHaveCount(2);
    const [meter, days] = [await page.getByTestId('usage-meter').boundingBox(), await page.getByTestId('usage-days').boundingBox()];
    expect((meter?.y ?? 0) + (meter?.height ?? 0) <= (days?.y ?? 0) + 1).toBe(true);
    expect(await page.getByTestId('usage-warning').evaluate((el) => getComputedStyle(el).backgroundColor)).not.toBe('rgba(0, 0, 0, 0)');
    await expect(page.getByTestId('usage-total')).toBeVisible();
    expect(await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth)).toBe(true);
    await page.screenshot({ path: 'tests/screenshots/ux-ten-08-usage.png', fullPage: true });
  });
});
