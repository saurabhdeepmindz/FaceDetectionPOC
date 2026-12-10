/**
 * @file     tests/ux/platform-overview.ux.spec.ts
 * @module   Platform overview
 * @description
 *   UX checks of the Platform Overview page.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-03
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT03-006, US-PLT03-007, US-PLT03-008, US-PLT03-013
 * @subtask  ST-PLT03-006-FE-14
 * @contract C-PLT03-03
 *
 * Runs against the real console page in a browser; the admin API is stood in for by `page.route`, so no back end is needed.
 */
import { expect, test } from '@playwright/test';
import type { Page } from '@playwright/test';

const json = (status: number, body: unknown) => ({ status, contentType: 'application/json', body: JSON.stringify(body) });
const asRole = (page: Page, role: string) => page.route('**/admin/v1/auth/me', (route) => route.fulfill(json(200, { role })));
const ONE = 'a1b2c3d4-0000-4000-8000-000000000001';
const overview = (over: Record<string, unknown> = {}) => ({ month: '2026-12', counts: { active: 3, suspended: 1, offboarded: 1 }, total_tenants: 5, checks_this_month: 1000, empty: false, busiest: [{ tenant_id: ONE, name: 'Alpha <b>Industries</b>', code: 'ALPHA', checks: 600, share_percent: 60 }], near_allowance: [{ tenant_id: ONE, name: 'Alpha <b>Industries</b>', code: 'ALPHA', used: 850, allowance: 1000, percent: 85 }], ...over });
const NONE = { counts: { active: 0, suspended: 0, offboarded: 0 }, total_tenants: 0, checks_this_month: 0, empty: true, busiest: [], near_allowance: [] };

test.describe('UX of the platform overview', () => {
  test('UX-PLT-02-platform-overview: four tiles, the busiest card above the near-allowance card, nothing scrolls sideways', async ({ page }) => {
    // @tc UX-PLT-02-platform-overview
    await asRole(page, 'platform_super_admin');
    await page.route('**/admin/v1/overview', (route) => route.fulfill(json(200, overview())));
    await page.goto('/platform/overview');
    await expect(page.getByTestId('overview-tiles').locator('button')).toHaveCount(4);
    const [busiest, near] = [await page.getByTestId('busiest-card').boundingBox(), await page.getByTestId('near-card').boundingBox()];
    expect((busiest?.y ?? 0) + (busiest?.height ?? 0) <= (near?.y ?? 0) + 1).toBe(true);
    expect(await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth)).toBe(true);
    await page.screenshot({ path: 'tests/screenshots/ux-plt-02-platform-overview.png', fullPage: true });
  });
});
