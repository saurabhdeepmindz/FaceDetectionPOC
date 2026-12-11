/**
 * @file     tests/e2e/dashboard.spec.ts
 * @module   Tenant dashboard
 * @description
 *   Browser tests of the Tenant Dashboard page.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN01-008, US-TEN01-009, US-TEN01-012, US-TEN01-013, US-TEN01-014
 * @subtask  ST-TEN01-008-FE-08
 * @contract C-TEN01-03, C-TEN01-04, C-TEN01-05
 *
 * Runs against the real console page in a browser; the admin API is stood in for by `page.route`, so no back end is needed.
 */
import { expect, test } from '@playwright/test';
import type { Page } from '@playwright/test';

const json = (status: number, body: unknown) => ({ status, contentType: 'application/json', body: JSON.stringify(body) });
const asRole = (page: Page, role: string) => page.route('**/admin/v1/auth/me', (route) => route.fulfill(json(200, { role })));
const summary = (over: Record<string, unknown> = {}) => ({
  from: '2026-12-02', to: '2026-12-08', gate: null,
  tiles: { checks: 90, spoofs_blocked: 3, refused: 10, refused_percent: 10, latency_p95_ms: 180.5, latency_avg_ms: 120, target_ms: 250 },
  outcome_mix: [{ outcome: 'matched', count: 60, share_percent: 60 }, { outcome: 'not_matched', count: 30, share_percent: 30 }, { outcome: 'refused', count: 7, share_percent: 7 }, { outcome: 'spoof', count: 3, share_percent: 3 }],
  reasons: [{ reason: 'FACE_TOO_SMALL', count: 5, share_percent: 50 }, { reason: 'SPOOF_SUSPECTED', count: 3, share_percent: 30 }],
  extras: { spoof_reasons: [{ reason: 'SPOOF_SUSPECTED', count: 3 }], busiest: { at: '2026-12-08T14:31', checks: 9 }, server_errors: 2 },
  allowance: { limit: 1000, used: 850, percent: 85 }, has_data: true, tenant_status: 'active', gates: [{ id: 'grp_a', name: 'Main gate' }], data_to: '2026-12-08T10:00:00+00:00', ...over,
});
const series = (over: Record<string, unknown> = {}) => ({ step: 'hour', from: '2026-12-02', to: '2026-12-08', gate: null, target_ms: 250, points: [{ at: '2026-12-08T14:00', checks: 12, avg_ms: 110, p95_ms: 200 }, { at: '2026-12-08T15:00', checks: 8, avg_ms: 90, p95_ms: 260 }], data_to: '2026-12-08T10:00:00+00:00', ...over });
const URLS = { timeout: 20_000 };
async function serve(page: Page, over: { summary?: unknown; seriesBody?: unknown; csv?: string } = {}) {
  await page.route('**/admin/v1/kpis**', (route) => {
    const url = new URL(route.request().url());
    if (url.searchParams.get('format') === 'csv') return route.fulfill({ status: 200, contentType: 'text/csv', body: over.csv ?? 'Outcome,Count,Share %\r\nmatched,60,60\r\n' });
    return route.fulfill(json(200, url.pathname.endsWith('/series') ? (over.seriesBody ?? series()) : (over.summary ?? summary())));
  });
}

const TRAIL_ROW = { check_id: 'req-1', time: '2026-12-08T04:00:00Z', key_prefix: 'k', group: 'Main gate', call: 'identify', outcome: 'matched', reason_code: null, total_ms: 120, photos: 1, device: null, person: { id: 'E-1001', name: 'Asha Rao' }, match_percent: 93 };
const PERSON_ID = '00000000-0000-4000-8000-000000000001';
async function serveDetails(page: Page, calls: string[] = []) {
  await page.route('**/admin/v1/logs?*', (route) => {
    calls.push(route.request().url());
    return route.fulfill(json(200, { rows: [TRAIL_ROW], next_cursor: null, from: '2026-12-02', to: '2026-12-08', retention_days: 92, empty: false }));
  });
  await page.route('**/admin/v1/employees?*', (route) => route.fulfill(json(200, { items: [{ id: PERSON_ID, employee_id: 'E-1001', name: 'Asha Rao', group_id: 'grp_a', group_name: 'Main gate', active: true, has_face_data: true, custom_details: '', version: 'v1' }], next_cursor: null })));
}

test.describe('Tenant dashboard', () => {
  test.beforeEach(async ({ page }) => {
    await serveDetails(page);
  });

  test('TC-TEN01-008-J30: an administrator sees the tiles, the allowance and the panels', async ({ page }) => {
    // @tc TC-TEN01-008-J30
    await asRole(page, 'tenant_admin');
    await serve(page);
    await page.goto('/dashboard', { timeout: URLS.timeout });
    await expect(page.getByRole('heading', { name: 'Dashboard', level: 1 })).toBeVisible(URLS);
    await expect(page.getByTestId('tile-checks')).toContainText('90');
    await expect(page.getByTestId('tile-latency')).toContainText('180.5 ms');
    await expect(page.getByTestId('allowance-used')).toHaveText('850 of 1,000 checks (85%)');
    await expect(page.getByTestId('allowance-warning')).toBeVisible();
    await expect(page.getByTestId('panel-outcome')).toContainText('Verified');
    await expect(page.getByTestId('chart-latency')).toBeVisible();
    await expect(page.getByTestId('dashboard-viewer')).toHaveCount(0);
    await page.screenshot({ path: 'tests/screenshots/dashboard-j30-page.png', fullPage: true });
  });

  test('TC-TEN01-003-J32: the automatic refresh reads again on the chosen interval and can be switched off', async ({ page }) => {
    // @tc TC-TEN01-003-J32
    await asRole(page, 'tenant_admin');
    await page.clock.install();
    await page.clock.resume();
    let calls = 0;
    await page.route('**/admin/v1/kpis**', (route) => {
      const url = new URL(route.request().url());
      const isSeries = url.pathname.endsWith('/series');
      if (!isSeries) calls += 1;
      return route.fulfill(json(200, isSeries ? series() : summary()));
    });
    await page.goto('/dashboard', { timeout: URLS.timeout });
    await expect(page.getByTestId('tile-checks')).toContainText('90');
    const before = calls;
    await page.getByTestId('dashboard-auto').selectOption('30');
    await page.clock.fastForward(31_000);
    await expect.poll(() => calls).toBeGreaterThan(before);
    await expect(page.getByTestId('dashboard-loading')).toHaveCount(0);
    await page.getByTestId('dashboard-auto').selectOption('0');
    const after = calls;
    await page.clock.fastForward(120_000);
    expect(calls).toBe(after);
  });

  test('TC-TEN01-008-J31: a viewer sees the read-only line; the filters are sent', async ({ page }) => {
    // @tc TC-TEN01-008-J31
    await asRole(page, 'tenant_viewer');
    const asked: string[] = [];
    await page.route('**/admin/v1/kpis**', (route) => {
      const url = new URL(route.request().url());
      asked.push(url.search);
      return route.fulfill(json(200, url.pathname.endsWith('/series') ? series() : summary()));
    });
    await page.goto('/dashboard', { timeout: URLS.timeout });
    await expect(page.getByTestId('dashboard-viewer')).toContainText('You are signed in as a Viewer', URLS);
    await page.getByLabel('Gate', { exact: true }).selectOption('grp_a');
    await page.getByRole('button', { name: 'Apply', exact: true }).click();
    await expect.poll(() => asked.some((q) => q.includes('gate=grp_a'))).toBe(true);
  });

  test('TC-TEN01-012-J30: a panel switches between graph and table without a new call', async ({ page }) => {
    // @tc TC-TEN01-012-J30
    await asRole(page, 'tenant_admin');
    let calls = 0;
    await page.route('**/admin/v1/kpis**', (route) => {
      calls += 1;
      const url = new URL(route.request().url());
      return route.fulfill(json(200, url.pathname.endsWith('/series') ? series() : summary()));
    });
    await page.goto('/dashboard', { timeout: URLS.timeout });
    const panel = page.getByTestId('panel-latency');
    await expect(panel).toBeVisible(URLS);
    const before = calls;
    await panel.getByRole('button', { name: 'Table' }).click();
    await expect(panel.getByRole('columnheader', { name: 'p95 ms' })).toBeVisible();
    await expect(panel.getByTestId('table-row')).toHaveCount(2);
    await panel.getByRole('button', { name: 'Graph' }).click();
    await expect(page.getByTestId('chart-latency')).toBeVisible();
    expect(calls).toBe(before);
  });

  test('TC-TEN01-013-J30: Export CSV of a panel downloads a file named for the panel', async ({ page }) => {
    // @tc TC-TEN01-013-J30
    await asRole(page, 'tenant_admin');
    await serve(page);
    await page.goto('/dashboard', { timeout: URLS.timeout });
    await expect(page.getByTestId('panel-outcome')).toBeVisible(URLS);
    const download = page.waitForEvent('download');
    await page.getByRole('button', { name: 'Export CSV: Outcome mix' }).click();
    expect((await download).suggestedFilename()).toBe('dashboard-outcome-last-7-days.csv');
    await expect(page.getByTestId('panel-note-outcome')).toHaveText('The CSV was downloaded.');
  });

  test('TC-TEN01-013-J31: too many exports is said in words on that panel', async ({ page }) => {
    // @tc TC-TEN01-013-J31
    await asRole(page, 'tenant_admin');
    await page.route('**/admin/v1/kpis**', (route) => {
      const url = new URL(route.request().url());
      if (url.searchParams.get('format') === 'csv') return route.fulfill(json(429, { code: 'RATE_LIMITED' }));
      return route.fulfill(json(200, url.pathname.endsWith('/series') ? series() : summary()));
    });
    await page.goto('/dashboard', { timeout: URLS.timeout });
    await expect(page.getByTestId('panel-reason')).toBeVisible(URLS);
    await page.getByRole('button', { name: 'Export CSV: Refusals by reason' }).click();
    await expect(page.getByTestId('panel-note-reason')).toHaveText('Too many exports in a minute. Wait a moment and try again.');
  });

  test('TC-TEN01-003-J30: the dashboard shows spoofs by reason, the busiest minute and the server errors', async ({ page }) => {
    // @tc TC-TEN01-003-J30
    await asRole(page, 'tenant_admin');
    await serve(page);
    await page.goto('/dashboard', { timeout: URLS.timeout });
    await expect(page.getByTestId('extras-spoof-row')).toContainText('SPOOF_SUSPECTED: 3', URLS);
    await expect(page.getByTestId('extras-busiest')).toContainText('2026-12-08 14:31 (IST) with 9 checks');
    await expect(page.getByTestId('extras-errors')).toContainText('2 calls ended in a server error.');
  });

  test('TC-TEN01-014-J30: nothing checked yet shows No checks yet and Go to API Keys opens the keys page', async ({ page }) => {
    // @tc TC-TEN01-014-J30
    await asRole(page, 'tenant_admin');
    await serve(page, { summary: summary({ has_data: false }) });
    await page.route('**/admin/v1/keys**', (route) => route.fulfill(json(200, { items: [] })));
    await page.goto('/dashboard', { timeout: URLS.timeout });
    await expect(page.getByText('No checks yet')).toBeVisible(URLS);
    await page.getByRole('button', { name: 'Go to API Keys' }).click();
    await expect(page).toHaveURL(/\/api-keys/, URLS);
  });

  test('TC-TEN01-015-J30: a suspended tenant shows the banner', async ({ page }) => {
    // @tc TC-TEN01-015-J30
    await asRole(page, 'tenant_admin');
    await serve(page, { summary: summary({ tenant_status: 'suspended' }) });
    await page.goto('/dashboard', { timeout: URLS.timeout });
    await expect(page.getByTestId('dashboard-suspended')).toBeVisible(URLS);
  });

  test('TC-TEN01-008-J32: a failed read shows a retry and Try again loads the page', async ({ page }) => {
    // @tc TC-TEN01-008-J32
    await asRole(page, 'tenant_admin');
    let failing = true;
    await page.route('**/admin/v1/kpis**', (route) => {
      const url = new URL(route.request().url());
      return route.fulfill(failing ? json(500, {}) : json(200, url.pathname.endsWith('/series') ? series() : summary()));
    });
    await page.goto('/dashboard', { timeout: URLS.timeout });
    await expect(page.getByTestId('dashboard-failed')).toBeVisible(URLS);
    failing = false;
    await page.getByRole('button', { name: 'Try again' }).click();
    await expect(page.getByTestId('dashboard-tiles')).toBeVisible(URLS);
  });

  test('TC-TEN01-008-J33: a 401 opens the Session ended page with this page to return to', async ({ page }) => {
    // @tc TC-TEN01-008-J33
    await asRole(page, 'tenant_admin');
    await page.route('**/admin/v1/kpis**', (route) => route.fulfill(json(401, {})));
    await page.goto('/dashboard', { timeout: URLS.timeout });
    await expect(page).toHaveURL(/session-ended\?return_to=%2Fdashboard/, URLS);
  });

  test('TC-TEN01-030-J40: the new tiles, the decision mix, the recent checks with the person and the registered directory', async ({ page }) => {
    // @tc TC-TEN01-030-J40
    const calls: string[] = [];
    await serveDetails(page, calls);
    await asRole(page, 'tenant_admin');
    await serve(page, { summary: summary({ tiles: { checks: 90, spoofs_blocked: 3, refused: 10, refused_percent: 10, latency_p95_ms: 180.5, latency_avg_ms: 120, target_ms: 250, roaming_filtered: 4, enrolled_profiles: 42 }, decision_mix: [{ outcome: 'matched', count: 60, share_percent: 60 }, { outcome: 'not_matched', count: 30, share_percent: 30 }, { outcome: 'refused', count: 3, share_percent: 3 }, { outcome: 'roaming', count: 4, share_percent: 4 }, { outcome: 'spoof', count: 3, share_percent: 3 }] }) });
    await page.goto('/dashboard', { timeout: URLS.timeout });
    await expect(page.getByTestId('tile-enrolled')).toContainText('42', URLS);
    await expect(page.getByTestId('tile-roaming')).toContainText('4');
    await expect(page.getByTestId('dashboard-decisions')).toContainText('Roaming filtered');
    await expect(page.getByTestId('trail-row')).toContainText('Asha Rao', URLS);
    await expect(page.getByTestId('trail-row')).toContainText('93% match');
    await page.getByRole('button', { name: 'Spoof' }).click();
    await expect.poll(() => calls.some((u) => u.includes('kind=spoof'))).toBe(true);
    await expect(page.getByTestId('directory-row')).toContainText('E-1001');
    await page.getByRole('button', { name: 'Delete Asha Rao' }).click();
    await expect(page.getByTestId('directory-confirm')).toBeVisible();
    await page.screenshot({ path: 'tests/screenshots/dashboard-j40-tenant.png', fullPage: true });
  });

  test('TC-TEN01-032-S41: a Viewer reads the directory but has no Add or Delete', async ({ page }) => {
    // @tc TC-TEN01-032-S41
    await asRole(page, 'tenant_viewer');
    await serve(page);
    await page.goto('/dashboard', { timeout: URLS.timeout });
    await expect(page.getByTestId('directory-row')).toContainText('Asha Rao', URLS);
    await expect(page.getByRole('button', { name: 'Add person' })).toHaveCount(0);
    await expect(page.getByRole('button', { name: 'Delete Asha Rao' })).toHaveCount(0);
  });
});
