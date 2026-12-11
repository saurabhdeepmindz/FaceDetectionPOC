/**
 * @file     tests/e2e/platform-overview.spec.ts
 * @module   Platform overview
 * @description
 *   Browser tests of the Platform Overview page.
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

const T1 = '00000000-0000-4000-8000-000000000001';
const DASH = {
  from: '2026-12-05', to: '2026-12-11', tenant: null,
  tiles: { checks: 1200, verified: 1000, spoofs_blocked: 25, roaming_filtered: 40, refused: 120, refused_percent: 9, tenants_with_checks: 3, latency_p95_ms: 240, latency_avg_ms: 150, target_ms: 250 },
  outcome_mix: [{ outcome: 'matched', count: 1000, share_percent: 76 }, { outcome: 'not_matched', count: 200, share_percent: 15 }, { outcome: 'refused', count: 55, share_percent: 4 }, { outcome: 'roaming', count: 40, share_percent: 3 }, { outcome: 'spoof', count: 25, share_percent: 2 }],
  reasons: [{ reason: 'ROAMING_TOO_FAR', count: 40, share_percent: 50 }, { reason: 'USER_NOT_ENROLLED', count: 55, share_percent: 50 }],
  busiest: [{ tenant_id: T1, name: 'Alpha <b>Industries</b>', code: 'ALPHA', checks: 700, refused: 60, roaming: 25, spoof: 15, latency_p95_ms: 210 }],
  tenants: [{ id: T1, name: 'Alpha <b>Industries</b>', code: 'ALPHA' }], has_data: true, data_to: '2026-12-11T12:00:00+00:00',
};
const SERIES = { step: 'day', from: '2026-12-05', to: '2026-12-11', tenant: null, target_ms: 250, points: [1, 2, 3, 4, 5, 6, 7].map((d) => ({ at: `2026-12-0${d}T00:00`, checks: 100 + d * 20, avg_ms: 130 + d * 4, p95_ms: 200 + d * 8 })), data_to: 'x' };
const stubDashboard = (page: Page, summary: unknown = DASH) => Promise.all([
  page.route('**/admin/v1/platform/dashboard?*', (route) => route.fulfill(json(200, summary))),
  page.route('**/admin/v1/platform/dashboard', (route) => route.fulfill(json(200, summary))),
  page.route('**/admin/v1/platform/dashboard/series*', (route) => route.fulfill(json(200, SERIES))),
]);

test.describe('Platform overview', () => {
  test.beforeEach(async ({ page }) => {
    await stubDashboard(page);
  });

  test('TC-PLT03-020-J30: the platform dashboard shows tiles, the donut, both graphs, reasons and the busiest tenants, and a tenant can be chosen', async ({ page }) => {
    // @tc TC-PLT03-020-J30
    await asRole(page, 'platform_super_admin');
    await page.route('**/admin/v1/overview', (route) => route.fulfill(json(200, overview())));
    await page.goto('/platform/overview');
    await expect(page.getByTestId('pd-tiles')).toBeVisible();
    await expect(page.getByTestId('pd-tile-checks')).toContainText('1,200');
    await expect(page.getByTestId('pd-tile-latency')).toContainText('240 ms');
    await expect(page.getByTestId('outcome-donut')).toBeVisible();
    await expect(page.getByTestId('donut-legend-spoof')).toContainText('Spoofs blocked: 25');
    await expect(page.getByTestId('chart-latency')).toBeVisible();
    await expect(page.getByTestId('chart-checks')).toBeVisible();
    await expect(page.getByTestId('pd-busiest')).toContainText('Alpha <b>Industries</b> (ALPHA)');
    await page.getByTestId('platform-dashboard').scrollIntoViewIfNeeded();
    await page.screenshot({ path: 'tests/screenshots/platform-overview-j33-platform-dashboard.png', fullPage: true });
    const asked = page.waitForRequest((r) => r.url().includes(`/admin/v1/platform/dashboard?`) && r.url().includes(`tenant=${T1}`));
    await page.getByLabel('Tenant').selectOption(T1);
    await page.getByRole('button', { name: 'Apply' }).click();
    await asked;
  });

  test('TC-PLT03-020-J31: with no checks in the period it says so', async ({ page }) => {
    // @tc TC-PLT03-020-J31
    await asRole(page, 'platform_super_admin');
    await page.route('**/admin/v1/overview', (route) => route.fulfill(json(200, overview())));
    await stubDashboard(page, { ...DASH, has_data: false });
    await page.goto('/platform/overview');
    await expect(page.getByTestId('pd-empty')).toBeVisible();
  });

  test('TC-PLT03-006-J30: tiles, the busiest tenants and those near their allowance, names as plain text', async ({ page }) => {
    // @tc TC-PLT03-006-J30
    await asRole(page, 'platform_super_admin');
    await page.route('**/admin/v1/overview', (route) => route.fulfill(json(200, overview())));
    await page.goto('/platform/overview');
    await expect(page.getByRole('heading', { name: 'Platform Overview', level: 1 })).toBeVisible();
    await expect(page.getByTestId('tile-checks')).toContainText('1,000');
    await expect(page.getByTestId('busiest-row')).toContainText('Alpha <b>Industries</b> (ALPHA)');
    await expect(page.getByTestId('near-row')).toContainText('850 of 1,000 (85%)');
    await page.screenshot({ path: 'tests/screenshots/platform-overview-j30-page.png', fullPage: true });
  });

  test('TC-PLT03-006-J31: the Limits button opens the tenant and the checks tile opens the usage report', async ({ page }) => {
    // @tc TC-PLT03-006-J31
    await asRole(page, 'platform_super_admin');
    await page.route('**/admin/v1/overview', (route) => route.fulfill(json(200, overview())));
    await page.route('**/admin/v1/usage', (route) => route.fulfill(json(500, {})));
    await page.goto('/platform/overview');
    await page.getByTestId('tile-checks').click();
    await expect(page).toHaveURL(/\/platform\/usage/, { timeout: 20_000 });
    await page.goBack();
    await page.getByRole('button', { name: 'Limits' }).click();
    await expect(page).toHaveURL(new RegExp(`/platform/tenants/${ONE}`), { timeout: 20_000 });
  });

  test('TC-PLT03-007-J30: no tenants yet shows the card and Create tenant opens the create page', async ({ page }) => {
    // @tc TC-PLT03-007-J30
    await asRole(page, 'platform_super_admin');
    await page.route('**/admin/v1/overview', (route) => route.fulfill(json(200, overview(NONE))));
    await page.goto('/platform/overview');
    await expect(page.getByText('No tenants yet')).toBeVisible();
    await page.getByRole('button', { name: 'Create tenant', exact: true }).click();
    await expect(page).toHaveURL(/\/tenants\/createtenant/);
  });

  test('TC-PLT03-008-J30: support reads the page, sees the read-only note and has no Create tenant button', async ({ page }) => {
    // @tc TC-PLT03-008-J30
    await asRole(page, 'platform_support');
    await page.route('**/admin/v1/overview', (route) => route.fulfill(json(200, overview(NONE))));
    await page.goto('/platform/overview');
    await expect(page.getByTestId('overview-view-only')).toContainText('View-only Support');
    await expect(page.getByRole('button', { name: 'Create tenant', exact: true })).toHaveCount(0);
  });

  test('TC-PLT03-013-J30: the checks this month on the overview equal the total of the usage report', async ({ page }) => {
    // @tc TC-PLT03-013-J30
    await asRole(page, 'platform_super_admin');
    await page.route('**/admin/v1/overview', (route) => route.fulfill(json(200, overview())));
    await page.route('**/admin/v1/usage', (route) => route.fulfill(json(200, { from: '2026-12', to: '2026-12', current_month: '2026-12', oldest_month: '2025-01', empty: false, sums_agree: true, rows: [{ tenant_id: ONE, name: 'Alpha', code: 'ALPHA', status: 'active', checks: 1000, matched: 600, not_matched: 400, refused: 0, spoof: 0, photos: 1000 }], total: { checks: 1000, matched: 600, not_matched: 400, refused: 0, spoof: 0, photos: 1000 }, tenant_options: [{ id: ONE, name: 'Alpha', code: 'ALPHA' }] })));
    await page.goto('/platform/overview');
    const shown = (await page.getByTestId('tile-checks').textContent()) ?? '';
    await page.getByTestId('tile-checks').click();
    await expect(page.getByTestId('usage-total')).toContainText('1,000');
    expect(shown).toContain('1,000');
  });

  test('TC-PLT03-006-J32: a failed read shows a retry and an ended session opens the Session ended page', async ({ page }) => {
    // @tc TC-PLT03-006-J32
    await asRole(page, 'platform_super_admin');
    let failing = true;
    await page.route('**/admin/v1/overview', (route) => route.fulfill(failing ? json(500, {}) : json(200, overview())));
    await page.goto('/platform/overview');
    await expect(page.getByTestId('overview-failed')).toBeVisible();
    failing = false;
    await page.getByRole('button', { name: 'Try again' }).click();
    await expect(page.getByTestId('overview-tiles')).toBeVisible();
    await page.route('**/admin/v1/overview', (route) => route.fulfill(json(401, {})));
    await page.reload();
    await expect(page).toHaveURL(/session-ended/);
  });
});
