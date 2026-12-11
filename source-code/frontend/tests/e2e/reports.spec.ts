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
  test.beforeEach(async ({ page }) => {
    // the jobs panel loads its lists on every visit; an empty answer keeps the older journeys quiet (a later, narrower route in a test wins)
    await page.route(/\/admin\/v1\/reports\/jobs$/, (route) => route.fulfill({ status: 200, contentType: 'application/json', body: '{"jobs":[]}' }));
    await page.route(/\/admin\/v1\/reports\/schedules$/, (route) => route.fulfill({ status: 200, contentType: 'application/json', body: '{"schedules":[]}' }));
  });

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

  test('TC-API06-013-J43: a report is asked for later, shows as done, and downloads through a signed link', async ({ page }) => {
    // @tc TC-API06-013-J43
    await asRole(page, 'tenant_admin');
    const JOB = '3f2b8c1e-5a4d-4e6f-9b0a-1c2d3e4f5a6b';
    const TOKEN = `${'a'.repeat(24)}.${'b'.repeat(24)}`;
    let asked = false;
    await page.route('**/admin/v1/reports/gates', (route) => route.fulfill({ status: 200, contentType: 'application/json', body: JSON.stringify({ gates: [] }) }));
    await page.route('**/admin/v1/reports/schedules', (route) => route.fulfill({ status: 200, contentType: 'application/json', body: JSON.stringify({ schedules: [] }) }));
    await page.route(/\/admin\/v1\/reports\/jobs$/, (route) => {
      if (route.request().method() === 'POST') {
        asked = true;
        return route.fulfill({ status: 201, contentType: 'application/json', body: '{}' });
      }
      const jobs = asked ? [{ id: JOB, type: 'summary', from: '2026-12-01', to: '2026-12-07', gate: null, state: 'done', expires_at: null, rows: 2, scheduled: false, failure: null }] : [];
      return route.fulfill({ status: 200, contentType: 'application/json', body: JSON.stringify({ jobs }) });
    });
    await page.route(`**/admin/v1/reports/jobs/${JOB}/link`, (route) => route.fulfill({ status: 200, contentType: 'application/json', body: JSON.stringify({ download_path: `/admin/v1/reports/download?token=${TOKEN}`, expires_in_seconds: 600, file_name: 'report-summary.csv' }) }));
    await page.route('**/admin/v1/reports/download?**', (route) => route.fulfill({ status: 200, contentType: 'text/csv; charset=utf-8', body: CSV }));
    await page.goto('/reports');
    await expect(page.getByTestId('report-jobs')).toContainText('No reports asked for yet.');
    await page.getByLabel('Report', { exact: true }).selectOption('summary');
    await page.getByRole('button', { name: 'Make this report later' }).click();
    await expect(page.getByTestId('report-job-row')).toContainText('Done');
    const download = page.waitForEvent('download');
    await page.getByTestId('report-job-row').getByRole('button', { name: 'Download' }).click();
    expect((await download).suggestedFilename()).toBe('report-summary.csv');
    await page.screenshot({ path: 'tests/screenshots/reports-j43-jobs.png', fullPage: true });
  });

  test('TC-API06-013-J44: a schedule is added and removed, and too many waiting reports shows plain text', async ({ page }) => {
    // @tc TC-API06-013-J44
    await asRole(page, 'tenant_admin');
    const ID = '4a2b8c1e-5a4d-4e6f-9b0a-1c2d3e4f5a6b';
    let made = false;
    await page.route('**/admin/v1/reports/gates', (route) => route.fulfill({ status: 200, contentType: 'application/json', body: JSON.stringify({ gates: [] }) }));
    await page.route(/\/admin\/v1\/reports\/jobs$/, (route) => route.request().method() === 'POST' ? route.fulfill({ status: 409, contentType: 'application/json', body: '{}' }) : route.fulfill({ status: 200, contentType: 'application/json', body: '{"jobs":[]}' }));
    await page.route(/\/admin\/v1\/reports\/schedules$/, (route) => {
      if (route.request().method() === 'POST') {
        made = true;
        return route.fulfill({ status: 201, contentType: 'application/json', body: '{}' });
      }
      const schedules = made ? [{ id: ID, type: 'checks_by_day', gate: null, every: 'weekly', days: 14, next_run: '2026-12-12T20:30:00Z' }] : [];
      return route.fulfill({ status: 200, contentType: 'application/json', body: JSON.stringify({ schedules }) });
    });
    await page.route(`**/admin/v1/reports/schedules/${ID}`, (route) => {
      made = false;
      return route.fulfill({ status: 204, body: '' });
    });
    await page.goto('/reports');
    await page.getByLabel('Every', { exact: true }).selectOption('weekly');
    await page.getByLabel('Days covered').fill('14');
    await page.getByRole('button', { name: 'Add schedule' }).click();
    await expect(page.getByTestId('report-schedule-row')).toContainText('week, 14 days');
    await page.getByTestId('report-schedule-row').getByRole('button', { name: 'Remove' }).click();
    await expect(page.getByTestId('report-schedule-row')).toHaveCount(0);
    await page.getByRole('button', { name: 'Make this report later' }).click();
    await expect(page.getByTestId('report-jobs-error')).toContainText('Too many waiting');
  });
});
