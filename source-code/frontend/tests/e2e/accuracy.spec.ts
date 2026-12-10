/**
 * @file     tests/e2e/accuracy.spec.ts
 * @module   Accuracy and speed dashboard
 * @description
 *   Browser tests of the Accuracy and Speed Dashboard page.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-10
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN10-009, US-TEN10-010, US-TEN10-011, US-TEN10-012, US-TEN10-013, US-TEN10-014
 * @subtask  ST-TEN10-009-FE-09
 * @contract C-TEN10-01, C-TEN10-02, C-TEN10-03, C-TEN10-04
 *
 * Runs against the real console page in a browser; the admin API is stood in for by `page.route`, so no back end is needed.
 */
import { expect, test } from '@playwright/test';
import type { Page } from '@playwright/test';

const json = (status: number, body: unknown) => ({ status, contentType: 'application/json', body: JSON.stringify(body) });
const asRole = (page: Page, role: string) => page.route('**/admin/v1/auth/me', (route) => route.fulfill(json(200, { role })));
const SOURCE = { run_id: 1, run_date: '2026-11-10', dataset: '200 labelled pictures supplied by ABC', model_version: 'm1', genuine_trials: 200, impostor_trials: 800, attack_trials: 100, bona_fide_trials: 200 };
const row = (key: string, name: string, value: number | null, unit: string, target: string, status: string, source = 'measured') => ({ key, name, value, unit, target, status, source });
const PARAMS = {
  source_line: SOURCE,
  parameters: [
    row('far', 'FAR (false accept rate)', 0.05, '%', 'below 0.1%', 'met'),
    row('frr', 'FRR (false reject rate)', 2.5, '%', 'below 3%', 'close_to_limit'),
    row('apcer', 'APCER (spoof accepted)', 2, '%', 'below 1%', 'not_met'),
    row('bpcer', 'BPCER (real person refused)', 1, '%', 'below 3%', 'met'),
    row('avg_ms', 'Response time (average)', 150, 'ms', 'below 250 ms', 'met', 'live'),
    row('p95_ms', 'Response time p95', 212, 'ms', 'below 250 ms', 'close_to_limit', 'live'),
    row('throughput', 'Throughput', null, 'checks/s per server', '15 to 25 checks/s', 'not_available'),
    row('errors', 'Server errors', 0, '%', 'below 0.1%', 'met', 'live'),
  ],
  older_than_90_days: false, live_from: '2026-12-02', live_to: '2026-12-08', data_to: '2026-12-08T10:00:00+00:00',
};
const EVALS = { runs: [], threshold_curve: [{ x: 0.3, far: 1, frr: 0.5 }, { x: 0.42, far: 0.05, frr: 2.5 }, { x: 0.6, far: 0.01, frr: 6 }], spoof_curve: [{ x: 0.3, apcer: 4, bpcer: 0.5 }, { x: 0.6, apcer: 1, bpcer: 3 }], chosen_threshold: 0.42, source_line: SOURCE, older_than_90_days: false, data_to: '2026-12-08T10:00:00+00:00' };
const STEPS = { steps: [{ step: 'capture', avg_ms: 40 }, { step: 'detect', avg_ms: 60 }], total_ms: 190, from: '2026-12-02', to: '2026-12-08', data_to: '2026-12-08T10:00:00+00:00' };
const URLS = { timeout: 20_000 };
async function serve(page: Page, over: { params?: unknown; evals?: unknown; steps?: unknown; csv?: string } = {}) {
  await page.route('**/admin/v1/kpis/**', (route) => {
    const url = new URL(route.request().url());
    if (url.pathname.endsWith('/export')) return route.fulfill({ status: 200, contentType: 'text/csv', body: over.csv ?? 'Step,Average ms\r\ncapture,40\r\n' });
    if (url.pathname.endsWith('/parameters')) return route.fulfill(json(200, over.params ?? PARAMS));
    if (url.pathname.endsWith('/evaluations')) return route.fulfill(json(200, over.evals ?? EVALS));
    return route.fulfill(json(200, over.steps ?? STEPS));
  });
}

test.describe('Accuracy and speed dashboard', () => {
  test('TC-TEN10-009-J30: an administrator sees eight parameters, each status as a word, and the three panels', async ({ page }) => {
    // @tc TC-TEN10-009-J30
    await asRole(page, 'tenant_admin');
    await serve(page);
    await page.goto('/accuracy', { timeout: URLS.timeout });
    await expect(page.getByRole('heading', { name: 'Accuracy and Speed Dashboard', level: 1 })).toBeVisible(URLS);
    await expect(page.getByTestId('accuracy-parameters').locator('tbody tr')).toHaveCount(8, URLS);
    await expect(page.getByTestId('status-far')).toContainText('Met');
    await expect(page.getByTestId('status-frr')).toContainText('Close to the limit');
    await expect(page.getByTestId('status-apcer')).toContainText('Not met');
    await expect(page.getByTestId('status-throughput')).toContainText('Not available');
    await expect(page.getByTestId('accuracy-source')).toContainText('evaluation run of 2026-11-10');
    await expect(page.getByTestId('accuracy-panel-threshold')).toContainText('chosen threshold 0.42');
    await expect(page.getByTestId('accuracy-panel-steps')).toContainText('190 ms');
    await expect(page.getByTestId('accuracy-viewer')).toHaveCount(0);
    await page.screenshot({ path: 'tests/screenshots/accuracy-j30-page.png', fullPage: true });
  });

  test('TC-TEN10-009-J31: a viewer sees the read-only line and still exports', async ({ page }) => {
    // @tc TC-TEN10-009-J31
    await asRole(page, 'tenant_viewer');
    await serve(page);
    await page.goto('/accuracy', { timeout: URLS.timeout });
    await expect(page.getByTestId('accuracy-viewer')).toContainText('You are signed in as a Viewer', URLS);
    const download = page.waitForEvent('download', URLS);
    await page.getByRole('button', { name: 'Export CSV: Speed by step' }).click();
    expect((await download).suggestedFilename()).toBe('accuracy-steps.csv');
    await expect(page.getByTestId('accuracy-note-steps')).toContainText('downloaded', URLS);
  });

  test('TC-TEN10-010-J30: a panel switches between graph and table', async ({ page }) => {
    // @tc TC-TEN10-010-J30
    await asRole(page, 'tenant_admin');
    await serve(page);
    await page.goto('/accuracy', { timeout: URLS.timeout });
    const panel = page.getByTestId('accuracy-panel-threshold');
    await expect(panel.getByTestId('accuracy-chart')).toBeVisible(URLS);
    await panel.getByRole('button', { name: 'Table' }).click();
    await expect(panel.getByTestId('accuracy-table-row')).toHaveCount(3);
    await expect(panel.getByTestId('accuracy-chart')).toHaveCount(0);
  });

  test('TC-TEN10-011-J30: no evaluation run yet still shows the live speed', async ({ page }) => {
    // @tc TC-TEN10-011-J30
    await asRole(page, 'tenant_admin');
    await serve(page, { params: { ...PARAMS, source_line: null }, evals: { ...EVALS, threshold_curve: [], spoof_curve: [], source_line: null } });
    await page.goto('/accuracy', { timeout: URLS.timeout });
    await expect(page.getByTestId('accuracy-norun')).toContainText('No evaluation run yet', URLS);
    await expect(page.getByTestId('accuracy-panel-steps')).toContainText('190 ms');
    await expect(page.getByTestId('accuracy-source')).toHaveCount(0);
  });

  test('TC-TEN10-012-J30: an old evaluation shows a banner naming the date', async ({ page }) => {
    // @tc TC-TEN10-012-J30
    await asRole(page, 'tenant_admin');
    await serve(page, { params: { ...PARAMS, older_than_90_days: true } });
    await page.goto('/accuracy', { timeout: URLS.timeout });
    await expect(page.getByTestId('accuracy-old')).toContainText('older than 90 days', URLS);
    await expect(page.getByTestId('accuracy-old')).toContainText('2026-11-10');
  });

  test('TC-TEN10-013-J30: a failed read can be tried again', async ({ page }) => {
    // @tc TC-TEN10-013-J30
    await asRole(page, 'tenant_admin');
    let fail = true;
    await page.route('**/admin/v1/kpis/**', (route) => {
      const path = new URL(route.request().url()).pathname;
      if (fail) return route.fulfill(json(500, { error: { code: 'INTERNAL' } }));
      return route.fulfill(json(200, path.endsWith('/parameters') ? PARAMS : path.endsWith('/evaluations') ? EVALS : STEPS));
    });
    await page.goto('/accuracy', { timeout: URLS.timeout });
    await expect(page.getByTestId('accuracy-failed')).toBeVisible(URLS);
    fail = false;
    await page.getByRole('button', { name: 'Try again' }).click();
    await expect(page.getByTestId('accuracy-parameters')).toBeVisible(URLS);
  });

  test('TC-TEN10-014-J30: an ended session opens the Session ended page; a refusal shows the notice', async ({ page }) => {
    // @tc TC-TEN10-014-J30
    await asRole(page, 'tenant_admin');
    await page.route('**/admin/v1/kpis/**', (route) => route.fulfill(json(401, { error: { code: 'SESSION_EXPIRED' } })));
    await page.goto('/accuracy', { timeout: URLS.timeout });
    await expect(page).toHaveURL(/session-ended\?return_to=%2Faccuracy/, URLS);
    await page.unroute('**/admin/v1/kpis/**');
    await page.route('**/admin/v1/kpis/**', (route) => route.fulfill(json(403, { error: { code: 'FORBIDDEN' } })));
    await page.goto('/accuracy', { timeout: URLS.timeout });
    await expect(page.getByTestId('accuracy-forbidden')).toBeVisible(URLS);
  });
});
