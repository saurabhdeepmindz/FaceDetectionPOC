/**
 * @file     tests/ux/dashboard.ux.spec.ts
 * @module   Tenant dashboard
 * @description
 *   Layout checks of the Tenant Dashboard page.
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

test.describe('UX of the dashboard', () => {
  test('UX-TEN-01-dashboard: four tiles in a row above the allowance and the panels, nothing scrolls sideways', async ({ page }) => {
    // @tc UX-TEN-01-dashboard
    await asRole(page, 'tenant_admin');
    await serve(page);
    await page.goto('/dashboard', { timeout: 20_000 });
    await expect(page.getByTestId('dashboard-tiles').locator('[data-testid^="tile-"]')).toHaveCount(4, { timeout: 20_000 });
    const tops = await page.getByTestId('dashboard-tiles').locator('[data-testid^="tile-"]').evaluateAll((els) => els.map((e) => Math.round(e.getBoundingClientRect().top)));
    expect(new Set(tops).size).toBe(1);
    const [tiles, allowance, panel] = [await page.getByTestId('dashboard-tiles').boundingBox(), await page.getByTestId('dashboard-allowance').boundingBox(), await page.getByTestId('panel-outcome').boundingBox()];
    expect((tiles?.y ?? 0) + (tiles?.height ?? 0) <= (allowance?.y ?? 0) + 1).toBe(true);
    expect((allowance?.y ?? 0) + (allowance?.height ?? 0) <= (panel?.y ?? 0) + 1).toBe(true);
    await expect(page.getByRole('button', { name: 'Apply', exact: true })).toHaveClass(/btn-primary/);
    expect(await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth)).toBe(true);
    await page.screenshot({ path: 'tests/screenshots/ux-ten-01-dashboard.png', fullPage: true });
  });
});
