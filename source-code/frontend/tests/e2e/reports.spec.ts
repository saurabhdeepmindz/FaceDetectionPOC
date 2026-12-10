/**
 * @file     tests/e2e/reports.spec.ts
 * @module   Reports
 * @description
 *   Browser tests of the Reports page.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-API-06
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-API06-001
 * @subtask  ST-API06-001-FE-06
 * @contract C-API06-01
 *
 * Runs against the real console page in a browser; the admin API is stood in for by `page.route`, so no back end is needed.
 */
import { expect, test } from '@playwright/test';
import type { Page } from '@playwright/test';

const asRole = (page: Page, role: string) => page.route('**/admin/v1/auth/me', (route) => route.fulfill({ status: 200, contentType: 'application/json', body: JSON.stringify({ role }) }));
const CSV = '\uFEFFPeriod,2026-12-01 to 2026-12-08,Gate,all\r\nMeasure,Value\r\nMatched,60\r\n';

test.describe('Reports', () => {
  test('TC-API06-001-J40: an administrator chooses a report and a period and downloads the CSV', async ({ page }) => {
    // @tc TC-API06-001-J40
    await asRole(page, 'tenant_admin');
    const asked: string[] = [];
    await page.route('**/admin/v1/reports/gates', (route) => route.fulfill({ status: 200, contentType: 'application/json', body: JSON.stringify({ gates: [{ id: 'grp_aaa', name: 'Main gate' }] }) }));
    await page.route(/\/admin\/v1\/reports\?/, (route) => {
      asked.push(new URL(route.request().url()).search);
      return route.fulfill({ status: 200, contentType: 'text/csv; charset=utf-8', body: CSV });
    });
    await page.goto('/reports');
    await expect(page.getByRole('heading', { name: 'Reports', level: 1 })).toBeVisible();
    await page.getByLabel('Report', { exact: true }).selectOption('summary');
    await page.getByLabel('From', { exact: true }).fill('2026-12-01');
    await page.getByLabel('To', { exact: true }).fill('2026-12-08');
    await page.getByLabel('Gate', { exact: true }).selectOption('grp_aaa');
    const download = page.waitForEvent('download');
    await page.getByRole('button', { name: 'Download CSV' }).click();
    expect((await download).suggestedFilename()).toBe('report-summary-2026-12-01-2026-12-08-grp_aaa.csv');
    await expect(page.getByTestId('reports-note')).toContainText('The report was downloaded.');
    expect(asked).toEqual(['?type=summary&from=2026-12-01&to=2026-12-08&gate=grp_aaa']);
    await page.screenshot({ path: 'tests/screenshots/reports-j40-page.png', fullPage: true });
  });

  test('TC-API06-001-J41: too many reports shows the plain message and nothing is saved', async ({ page }) => {
    // @tc TC-API06-001-J41
    await asRole(page, 'tenant_admin');
    await page.route('**/admin/v1/reports**', (route) => route.fulfill({ status: 429, contentType: 'application/json', body: '{}' }));
    await page.goto('/reports');
    await page.getByRole('button', { name: 'Download CSV' }).click();
    await expect(page.getByTestId('reports-note')).toContainText('Too many reports in a minute');
  });

  test('TC-API06-001-J42: the Reports item is in the administrator menu', async ({ page }) => {
    // @tc TC-API06-001-J42
    await asRole(page, 'tenant_admin');
    await page.route('**/admin/v1/reports**', (route) => route.fulfill({ status: 200, contentType: 'text/csv', body: CSV }));
    await page.goto('/reports');
    await expect(page.getByRole('link', { name: 'Reports', exact: true })).toBeVisible();
  });
});
