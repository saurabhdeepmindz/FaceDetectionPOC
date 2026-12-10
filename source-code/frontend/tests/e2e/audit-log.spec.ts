/**
 * @file     tests/e2e/audit-log.spec.ts
 * @module   Audit log
 * @description
 *   Browser tests of the Audit Log Viewer page.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-07
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN07-002, US-TEN07-003, US-TEN07-004
 * @subtask  ST-TEN07-002-FE-08
 * @contract C-TEN07-01, C-TEN07-02, C-TEN07-03
 *
 * Runs against the real console page in a browser; the admin API is stood in for by `page.route`, so no back end is needed.
 */
import { expect, test } from '@playwright/test';
import type { Page } from '@playwright/test';

const json = (status: number, body: unknown) => ({ status, contentType: 'application/json', body: JSON.stringify(body) });
const asRole = (page: Page, role: string) => page.route('**/admin/v1/auth/me', (route) => route.fulfill(json(200, { role })));
const row = (n: number, over: Record<string, unknown> = {}) => ({ check_id: `req-${n}`, time: '2026-12-08T10:00:00+00:00', key_prefix: 'fdk_a', group: 'g1', call: 'verify', outcome: 'matched', reason_code: null, total_ms: 12.5, photos: 1, ...over });
const page1 = (over: Record<string, unknown> = {}) => ({ rows: [row(1), row(2, { outcome: 'rejected', reason_code: 'SPOOF_SUSPECTED' })], next_cursor: null, from: '2026-12-02', to: '2026-12-08', retention_days: 92, empty: false, ...over });
const URLS = { timeout: 20_000 };

test.describe('Audit log', () => {
  test('TC-TEN06-004-J30: the Audit Log Viewer shows the policy changes with who, what and when', async ({ page }) => {
    // @tc TC-TEN06-004-J30
    await asRole(page, 'tenant_viewer');
    await page.route('**/admin/v1/logs', (route) => route.fulfill(json(200, page1())));
    await page.route('**/admin/v1/logs/policy-changes', (route) => route.fulfill(json(200, { months: 12, items: [{ at: '2026-12-08T09:30:00+00:00', by: 'asha@example.com', field: 'match_threshold', old: '0.6', new: '0.7' }] })));
    await page.goto('/audit', { timeout: 20_000 });
    const row = page.getByTestId('policy-change-row').first();
    await expect(row).toContainText('asha@example.com', { timeout: 20_000 });
    await expect(row).toContainText('Match strictness');
    await expect(row).toContainText('0.6');
    await expect(row).toContainText('0.7');
  });

  test('TC-API10-007-J30: a call made with a device key shows the name of the device beside the key', async ({ page }) => {
    // @tc TC-API10-007-J30
    await asRole(page, 'tenant_admin');
    await page.route('**/admin/v1/logs', (route) => route.fulfill(json(200, page1({ rows: [row(1, { key_prefix: 'fdd_ab', device: 'Front desk camera' }), row(2)] }))));
    await page.goto('/audit', { timeout: URLS.timeout });
    await expect(page.getByTestId('log-device')).toHaveText('(Front desk camera)', URLS);
    await expect(page.getByTestId('log-device')).toHaveCount(1);
  });

  test('TC-TEN07-002-J30: an administrator sees the checks newest first with the time in IST', async ({ page }) => {
    // @tc TC-TEN07-002-J30
    await asRole(page, 'tenant_admin');
    await page.route('**/admin/v1/logs', (route) => route.fulfill(json(200, page1())));
    await page.goto('/audit', { timeout: URLS.timeout });
    await expect(page.getByRole('heading', { name: 'Audit Log Viewer', level: 1 })).toBeVisible(URLS);
    await expect(page.getByTestId('log-row')).toHaveCount(2);
    await expect(page.getByTestId('log-row').first()).toContainText('2026-12-08 15:30:00');
    await expect(page.getByTestId('log-viewer')).toHaveCount(0);
    await page.screenshot({ path: 'tests/screenshots/audit-log-j30-page.png', fullPage: true });
  });

  test('TC-TEN07-002-J31: a viewer sees the read-only line; the filters are sent and Load more adds the next rows', async ({ page }) => {
    // @tc TC-TEN07-002-J31
    await asRole(page, 'tenant_viewer');
    const asked: string[] = [];
    await page.route('**/admin/v1/logs**', (route) => {
      const url = new URL(route.request().url());
      asked.push(url.search);
      if (url.pathname.endsWith('/logs/req-1')) return route.fulfill(json(404, {}));
      if (url.searchParams.get('cursor') === 'c1') return route.fulfill(json(200, page1({ rows: [row(3)] })));
      return route.fulfill(json(200, page1({ rows: [row(1)], next_cursor: url.searchParams.get('outcome') ? null : 'c1' })));
    });
    await page.goto('/audit', { timeout: URLS.timeout });
    await expect(page.getByTestId('log-viewer')).toContainText('You are signed in as a Viewer', URLS);
    await page.getByRole('button', { name: 'Load more' }).click();
    await expect(page.getByTestId('log-row')).toHaveCount(2);
    await expect(page.getByTestId('log-end')).toBeVisible();
    await page.getByLabel('Outcome', { exact: true }).selectOption('refused');
    await page.getByRole('button', { name: 'Apply', exact: true }).click();
    await expect.poll(() => asked.some((q) => q.includes('outcome=refused'))).toBe(true);
  });

  test('TC-TEN07-002-J32: no checks shows the empty card', async ({ page }) => {
    // @tc TC-TEN07-002-J32
    await asRole(page, 'tenant_admin');
    await page.route('**/admin/v1/logs', (route) => route.fulfill(json(200, page1({ rows: [], empty: true }))));
    await page.goto('/audit', { timeout: URLS.timeout });
    await expect(page.getByText('No checks in this period')).toBeVisible(URLS);
  });

  test('TC-TEN07-003-J30: a check id opens its steps, and a gone check says so', async ({ page }) => {
    // @tc TC-TEN07-003-J30
    await asRole(page, 'tenant_admin');
    await page.route('**/admin/v1/logs', (route) => route.fulfill(json(200, page1())));
    await page.route('**/admin/v1/logs/req-1', (route) => route.fulfill(json(200, { ...row(1), steps: { detect: 40, embed: 70 }, strictness: 'medium', liveness_pass_mark: 0.5 })));
    await page.route('**/admin/v1/logs/req-2', (route) => route.fulfill(json(404, { code: 'NOT_FOUND' })));
    await page.goto('/audit', { timeout: URLS.timeout });
    await page.getByRole('button', { name: 'Open check req-1' }).click();
    await expect(page.getByTestId('log-detail-strictness')).toHaveText('medium', URLS);
    await expect(page.getByTestId('log-detail-steps')).toContainText('embed');
    await page.getByRole('button', { name: 'Open check req-2' }).click();
    await expect(page.getByTestId('log-detail-missing')).toBeVisible();
    await page.getByRole('button', { name: 'Close', exact: true }).click();
    await expect(page.getByTestId('log-detail')).toHaveCount(0);
  });

  test('TC-TEN07-004-J30: Export CSV downloads a file named for the dates', async ({ page }) => {
    // @tc TC-TEN07-004-J30
    await asRole(page, 'tenant_admin');
    await page.route('**/admin/v1/logs**', (route) => {
      const url = new URL(route.request().url());
      return url.searchParams.get('format') === 'csv' ? route.fulfill({ status: 200, contentType: 'text/csv', body: 'Time (IST),Check id,Call\r\n2026-12-08 15:30:00,req-1,verify\r\n' }) : route.fulfill(json(200, page1()));
    });
    await page.goto('/audit', { timeout: URLS.timeout });
    await expect(page.getByTestId('log-table')).toBeVisible(URLS);
    await page.getByLabel('From', { exact: true }).fill('2026-12-01');
    await page.getByLabel('To', { exact: true }).fill('2026-12-08');
    const applied = page.waitForRequest((r) => r.url().includes('from=2026-12-01') && !r.url().includes('format=csv'));
    await page.getByRole('button', { name: 'Apply', exact: true }).click();
    await applied;
    await expect(page.getByTestId('log-table')).toBeVisible(URLS);
    const download = page.waitForEvent('download');
    await page.getByRole('button', { name: 'Export CSV', exact: true }).click();
    expect((await download).suggestedFilename()).toBe('check-log-2026-12-01-2026-12-08.csv');
    await expect(page.getByTestId('log-note')).toHaveText('The CSV was downloaded.');
  });

  test('TC-TEN07-004-J31: too many exports and a failed read are said in words', async ({ page }) => {
    // @tc TC-TEN07-004-J31
    await asRole(page, 'tenant_admin');
    let failing = true;
    await page.route('**/admin/v1/logs**', (route) => {
      const url = new URL(route.request().url());
      if (url.searchParams.get('format') === 'csv') return route.fulfill(json(429, { code: 'RATE_LIMITED' }));
      return route.fulfill(failing ? json(500, {}) : json(200, page1()));
    });
    await page.goto('/audit', { timeout: URLS.timeout });
    await expect(page.getByTestId('log-failed')).toBeVisible(URLS);
    failing = false;
    await page.getByTestId('log-failed').getByRole('button', { name: 'Try again' }).click();
    await expect(page.getByTestId('log-table')).toBeVisible(URLS);
    await page.getByRole('button', { name: 'Export CSV', exact: true }).click();
    await expect(page.getByTestId('log-note')).toHaveText('Too many exports in a minute. Wait a moment and try again.');
  });

  test('TC-TEN07-002-J33: a 401 opens the Session ended page with this page to return to', async ({ page }) => {
    // @tc TC-TEN07-002-J33
    await asRole(page, 'tenant_admin');
    await page.route('**/admin/v1/logs', (route) => route.fulfill(json(401, {})));
    await page.goto('/audit', { timeout: URLS.timeout });
    await expect(page).toHaveURL(/session-ended\?return_to=%2Faudit/, URLS);
  });

  test('TC-TEN07-002-J34: a platform person is told this page is for the organisation', async ({ page }) => {
    // @tc TC-TEN07-002-J34
    await asRole(page, 'platform_support');
    await page.route('**/admin/v1/logs', (route) => route.fulfill(json(403, { code: 'FORBIDDEN' })));
    await page.goto('/audit', { timeout: URLS.timeout });
    await expect(page.getByTestId('log-forbidden')).toBeVisible(URLS);
  });
});
