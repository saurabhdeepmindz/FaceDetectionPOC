/**
 * @file     tests/ux/audit-log.ux.spec.ts
 * @module   Audit log
 * @description
 *   Layout checks of the Audit Log Viewer page.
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
const row = (n: number) => ({ check_id: `req-${n}`, time: '2026-12-08T10:00:00+00:00', key_prefix: 'fdk_a', group: 'g1', call: 'verify', outcome: 'matched', reason_code: null, total_ms: 12.5, photos: 1 });

test.describe('UX of the audit log', () => {
  test('UX-TEN-07-audit-log: nine columns, the filters above the table, an outline Export, nothing scrolls sideways', async ({ page }) => {
    // @tc UX-TEN-07-audit-log
    await asRole(page, 'tenant_admin');
    await page.route('**/admin/v1/logs', (route) => route.fulfill(json(200, { rows: [row(1), row(2)], next_cursor: 'c1', from: '2026-12-02', to: '2026-12-08', retention_days: 92, empty: false })));
    await page.goto('/audit', { timeout: 20_000 });
    await expect(page.getByTestId('log-table').locator('thead th')).toHaveCount(9, { timeout: 20_000 });
    const [filters, table] = [await page.getByTestId('log-filters').boundingBox(), await page.getByTestId('log-table').boundingBox()];
    expect((filters?.y ?? 0) + (filters?.height ?? 0) <= (table?.y ?? 0) + 1).toBe(true);
    await expect(page.getByRole('button', { name: 'Export CSV', exact: true })).toHaveClass(/btn-outline/);
    await expect(page.getByRole('button', { name: 'Apply', exact: true })).toHaveClass(/btn-primary/);
    expect(await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth)).toBe(true);
    await page.screenshot({ path: 'tests/screenshots/ux-ten-07-audit-log.png', fullPage: true });
  });
});
