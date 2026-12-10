/**
 * @file     tests/e2e/parameters.spec.ts
 * @module   Tenant parameters
 * @description
 *   Browser tests of the Parameters, Parameter Approvals and Parameter History screens.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-05
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT05-003, US-PLT05-004, US-PLT05-006, US-PLT05-008
 * @subtask  ST-PLT05-003-FE-08
 * @contract C-PLT05-03, C-PLT05-05, C-PLT05-07
 */
import { expect, test } from '@playwright/test';
import type { Page } from '@playwright/test';

const json = (status: number, body: unknown) => ({ status, contentType: 'application/json', body: JSON.stringify(body) });
const asRole = (page: Page, role: string) => page.route('**/admin/v1/auth/me', (route) => route.fulfill(json(200, { role })));
const URLS = { timeout: 20_000 };
const REQ = { id: 5, key: 'dashboard_default_days', old_value: 7, new_value: 14, reason: 'Longer view', state: 'waiting', origin: 'tenant', requested_by: 'ab***@x.com', requested_at: '2026-12-08T10:00:00+00:00', decided_by: null, decided_at: null, decision_note: null };
const item = (over: Record<string, unknown> = {}) => ({ key: 'dashboard_default_days', name: 'Days shown by the Dashboard at first', unit: 'days', default: 7, min: 1, max: 92, safe: null, value: 7, source: 'default', waiting: null, last_decision: null, ...over });
const EXPORT = { key: 'export_row_limit', name: 'Rows in one CSV export', unit: 'rows', default: 100000, min: 1000, max: 100000, safe: 'down', value: 100000, source: 'default', waiting: null, last_decision: null };

test.describe('Parameters', () => {
  test('TC-PLT05-003-J30: an administrator asks for a change with a reason and sees it waiting', async ({ page }) => {
    // @tc TC-PLT05-003-J30
    await asRole(page, 'tenant_admin');
    let waiting = false;
    const sent: unknown[] = [];
    await page.route('**/admin/v1/parameters', (route) => route.fulfill(json(200, { items: [item({ waiting: waiting ? REQ : null }), EXPORT], read_only: false })));
    await page.route('**/admin/v1/parameter-requests', (route) => {
      sent.push(route.request().postDataJSON());
      waiting = true;
      return route.fulfill(json(201, REQ));
    });
    await page.goto('/parameters', { timeout: URLS.timeout });
    await expect(page.getByRole('heading', { name: 'Parameters', level: 1 })).toBeVisible(URLS);
    await expect(page.getByTestId('value-in-force-dashboard_default_days')).toContainText('7 days');
    await page.getByRole('button', { name: 'Ask for a change' }).first().click();
    await expect(page.getByRole('button', { name: 'Send for approval' })).toBeDisabled();
    await page.getByTestId('value-dashboard_default_days').fill('200');
    await expect(page.getByTestId('value-error-dashboard_default_days')).toHaveText('Choose a value from 1 to 92.');
    await page.getByTestId('value-dashboard_default_days').fill('14');
    await page.getByTestId('reason-dashboard_default_days').fill('Longer view');
    await page.getByRole('button', { name: 'Send for approval' }).click();
    await expect(page.getByTestId('waiting-dashboard_default_days')).toContainText('Waiting for approval: 14', URLS);
    expect(sent).toEqual([{ key: 'dashboard_default_days', value: 14, reason: 'Longer view' }]);
    await page.screenshot({ path: 'tests/screenshots/parameters-j30.png', fullPage: true });
  });

  test('TC-PLT05-005-J30: a waiting request is withdrawn', async ({ page }) => {
    // @tc TC-PLT05-005-J30
    await asRole(page, 'tenant_admin');
    let withdrawn = false;
    await page.route('**/admin/v1/parameters', (route) => route.fulfill(json(200, { items: [item({ waiting: withdrawn ? null : REQ })], read_only: false })));
    await page.route('**/admin/v1/parameter-requests/5', (route) => {
      withdrawn = true;
      return route.fulfill({ status: 204 });
    });
    await page.goto('/parameters', { timeout: URLS.timeout });
    await page.getByRole('button', { name: 'Withdraw' }).click();
    await expect(page.getByTestId('note-dashboard_default_days')).toContainText('withdrawn', URLS);
    await expect(page.getByTestId('waiting-dashboard_default_days')).toHaveCount(0);
  });

  test('TC-PLT05-004-J30: a viewer reads and cannot ask', async ({ page }) => {
    // @tc TC-PLT05-004-J30
    await asRole(page, 'tenant_viewer');
    await page.route('**/admin/v1/parameters', (route) => route.fulfill(json(200, { items: [item()], read_only: true })));
    await page.goto('/parameters', { timeout: URLS.timeout });
    await expect(page.getByTestId('parameters-viewer')).toBeVisible(URLS);
    await expect(page.getByRole('button', { name: 'Ask for a change' })).toHaveCount(0);
  });

  test('TC-PLT05-003-J31: a 401 opens the Session ended page with this page to return to', async ({ page }) => {
    // @tc TC-PLT05-003-J31
    await asRole(page, 'tenant_admin');
    await page.route('**/admin/v1/parameters', (route) => route.fulfill(json(401, {})));
    await page.goto('/parameters', { timeout: URLS.timeout });
    await expect(page).toHaveURL(/session-ended\?return_to=%2Fparameters/, URLS);
  });
});

test.describe('Parameter approvals', () => {
  const ROW = { ...REQ, tenant: 'Alpha Co', tenant_id: '8e829dcd-2be8-424c-961b-487f66874db4', days_waiting: 2 };

  test('TC-PLT05-006-J30: a super administrator approves a waiting request with a note', async ({ page }) => {
    // @tc TC-PLT05-006-J30
    await asRole(page, 'platform_super_admin');
    let decided = false;
    let body: unknown = null;
    await page.route('**/admin/v1/platform/parameter-requests?**', (route) => route.fulfill(json(200, { items: decided ? [] : [ROW], next_before: null, read_only: false })));
    await page.route('**/admin/v1/platform/parameter-requests/5/approve', (route) => {
      body = route.request().postDataJSON();
      decided = true;
      return route.fulfill(json(200, { ...REQ, state: 'approved' }));
    });
    await page.goto('/platform/parameter-approvals', { timeout: URLS.timeout });
    await expect(page.getByTestId('approval-row')).toContainText('Alpha Co', URLS);
    await expect(page.getByTestId('approval-row')).toContainText('7 to 14');
    await page.getByTestId('note-input-5').fill('fine');
    await page.getByRole('button', { name: 'Approve' }).click();
    await expect(page.getByTestId('row-note-5')).toContainText('Approved', URLS);
    expect(body).toEqual({ note: 'fine' });
    await page.screenshot({ path: 'tests/screenshots/parameter-approvals-j30.png', fullPage: true });
  });

  test('TC-PLT05-006-J31: reject needs a reason; support reads and has no buttons', async ({ page }) => {
    // @tc TC-PLT05-006-J31
    await asRole(page, 'platform_super_admin');
    await page.route('**/admin/v1/platform/parameter-requests?**', (route) => route.fulfill(json(200, { items: [ROW], next_before: null, read_only: false })));
    await page.goto('/platform/parameter-approvals', { timeout: URLS.timeout });
    await expect(page.getByRole('button', { name: 'Reject' })).toBeDisabled(URLS);
    await page.getByTestId('note-input-5').fill('Not now');
    await expect(page.getByRole('button', { name: 'Reject' })).toBeEnabled();
    const support = await page.context().newPage();
    await asRole(support, 'platform_support');
    await support.route('**/admin/v1/platform/parameter-requests?**', (route) => route.fulfill(json(200, { items: [ROW], next_before: null, read_only: true })));
    await support.goto('/platform/parameter-approvals', { timeout: URLS.timeout });
    await expect(support.getByTestId('approvals-readonly')).toBeVisible(URLS);
    await expect(support.getByRole('button', { name: 'Approve' })).toHaveCount(0);
  });
});

test.describe('Parameter history', () => {
  const ROW = { ...REQ, state: 'approved', decided_by: 'Platform administrator', decided_at: '2026-12-08T12:00:00+00:00', decision_note: 'fine' };

  test('TC-PLT05-008-J30: a tenant sees who asked and who decided and exports the CSV', async ({ page }) => {
    // @tc TC-PLT05-008-J30
    await asRole(page, 'tenant_admin');
    await page.route('**/admin/v1/parameter-history/export**', (route) => route.fulfill({ status: 200, contentType: 'text/csv', body: 'id,key\r\n5,dashboard_default_days\r\n' }));
    await page.route('**/admin/v1/parameter-history?**', (route) => route.fulfill(json(200, { items: [ROW], next_before: null })));
    await page.route('**/admin/v1/parameter-history', (route) => route.fulfill(json(200, { items: [ROW], next_before: null })));
    await page.goto('/parameter-history', { timeout: URLS.timeout });
    await expect(page.getByTestId('history-row')).toContainText('Platform administrator', URLS);
    await expect(page.getByTestId('history-row')).toContainText('ab***@x.com');
    const download = page.waitForEvent('download');
    await page.getByRole('button', { name: 'Export CSV' }).click();
    expect((await download).suggestedFilename()).toBe('parameter-history.csv');
    await expect(page.getByTestId('history-export-note')).toContainText('saved', URLS);
    await page.screenshot({ path: 'tests/screenshots/parameter-history-j30.png', fullPage: true });
  });

  test('TC-PLT05-008-J31: the platform history has the tenant column and refuses a badly typed tenant', async ({ page }) => {
    // @tc TC-PLT05-008-J31
    await asRole(page, 'platform_support');
    await page.route('**/admin/v1/parameter-history**', (route) => route.fulfill(json(200, { items: [{ ...ROW, tenant: 'Alpha Co' }], next_before: null })));
    await page.route('**/admin/v1/tenants?**', (route) => route.fulfill(json(500, {})));
    await page.goto('/platform/parameter-history', { timeout: URLS.timeout });
    await expect(page.getByTestId('history-row')).toContainText('Alpha Co', URLS);
    await page.getByTestId('h-tenant').fill('nope');
    await page.getByRole('button', { name: 'Show' }).click();
    await expect(page.getByTestId('history-bad-filter')).toBeVisible();
  });

  test('TC-PLT05-009-J32: the platform chooses a tenant by name in the history', async ({ page }) => {
    // @tc TC-PLT05-009-J32
    await asRole(page, 'platform_super_admin');
    const T = '0b9f6d0e-3c1e-4f0a-9d0b-1f0a5c2f7a11';
    const asked: string[] = [];
    await page.route('**/admin/v1/tenants?**', (route) => route.fulfill(json(200, { items: [{ id: T, display_no: 1, name: 'Alpha Co', short_code: 'ALPHA', status: 'active', delivery_type: 'cloud_hosted', region: null, primary_contact: 'a@x.com', created_at: '2026-12-01T10:00:00+00:00' }], total: 1 })));
    await page.route('**/admin/v1/parameter-history**', (route) => {
      asked.push(new URL(route.request().url()).search);
      return route.fulfill(json(200, { items: [{ ...ROW, tenant: 'Alpha Co' }], next_before: null }));
    });
    await page.goto('/platform/parameter-history', { timeout: URLS.timeout });
    await expect(page.getByTestId('history-row')).toContainText('Alpha Co', URLS);
    await page.getByTestId('h-tenant').selectOption(T);
    await page.getByRole('button', { name: 'Show' }).click();
    await expect.poll(() => asked.some((q) => q.includes(`tenant=${T}`))).toBe(true);
    await page.screenshot({ path: 'tests/screenshots/parameter-history-j32.png', fullPage: true });
  });

  test('TC-PLT05-009-J33: the person who asked sees the decision as a notice and dismisses it', async ({ page }) => {
    // @tc TC-PLT05-009-J33
    await asRole(page, 'tenant_admin');
    let notices: unknown[] = [{ ...REQ, state: 'approved', decided_by: 'Platform administrator', decided_at: '2026-12-09T10:00:00+00:00', decision_note: 'Fine' }];
    await page.route('**/admin/v1/parameters', (route) => route.fulfill(json(200, { items: [item()], read_only: false, notices })));
    await page.route('**/admin/v1/parameter-requests/5/seen', (route) => {
      notices = [];
      return route.fulfill({ status: 204 });
    });
    await page.goto('/parameters', { timeout: URLS.timeout });
    await expect(page.getByTestId('parameters-notice')).toContainText('was approved on 2026-12-09 15:30 (IST) by Platform administrator', URLS);
    await page.screenshot({ path: 'tests/screenshots/parameters-notice-j33.png', fullPage: true });
    await page.getByRole('button', { name: 'Got it' }).click();
    await expect(page.getByTestId('parameters-notice')).toHaveCount(0, URLS);
  });
});
