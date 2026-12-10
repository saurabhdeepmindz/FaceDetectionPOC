/**
 * @file     tests/ux/accuracy.ux.spec.ts
 * @module   Accuracy and speed dashboard
 * @description
 *   Layout tests of the Accuracy and Speed Dashboard page.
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

test.describe('UX of the accuracy and speed dashboard', () => {
  test('UX-TEN-10-accuracy: the table comes first, the panels follow in order, nothing scrolls sideways, status never relies on colour', async ({ page }) => {
    // @tc UX-TEN-10-accuracy
    await asRole(page, 'tenant_admin');
    await serve(page);
    await page.goto('/accuracy', { timeout: 20_000 });
    await expect(page.getByTestId('accuracy-parameters')).toBeVisible(URLS);
    const ids = ['parameters', 'threshold', 'spoof', 'steps'];
    const tops: number[] = [];
    for (const id of ids) tops.push((await page.getByTestId(`accuracy-panel-${id}`).boundingBox())?.y ?? -1);
    expect([...tops].sort((a, b) => a - b)).toEqual(tops);
    expect(new Set(tops).size).toBe(4);
    const status = await page.getByTestId('status-apcer').innerText();
    expect(status).toMatch(/[\u25CF\u25B2\u25A0\u25CB]/);
    expect(status).toContain('Not met');
    await expect(page.getByRole('button', { name: 'Export CSV: Threshold curve' })).toHaveClass(/btn-outline/);
    expect(await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth)).toBe(true);
    await page.screenshot({ path: 'tests/screenshots/ux-ten-10-accuracy.png', fullPage: true });
  });
});
