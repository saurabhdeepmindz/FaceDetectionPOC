/**
 * @file     tests/ux/parameters.ux.spec.ts
 * @module   Tenant parameters
 * @description
 *   Look tests of the three parameter screens: one table, a primary action, nothing scrolls sideways.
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

const json = (status: number, body: unknown) => ({ status, contentType: 'application/json', body: JSON.stringify(body) });
const REQ = { id: 5, key: 'dashboard_default_days', old_value: 7, new_value: 14, reason: 'Longer view', state: 'waiting', origin: 'tenant', requested_by: 'ab***@x.com', requested_at: '2026-12-08T10:00:00+00:00', decided_by: null, decided_at: null, decision_note: null, tenant: 'Alpha Co', days_waiting: 2 };
const ITEM = { key: 'dashboard_default_days', name: 'Days shown by the Dashboard at first', unit: 'days', default: 7, min: 1, max: 92, safe: null, value: 7, source: 'default', waiting: null, last_decision: null };

test.describe('UX of the parameter pages', () => {
  test('UX-PLT-05-parameters: the table, the ask button as an outline button, the form with a primary send, nothing scrolls sideways', async ({ page }) => {
    // @tc UX-PLT-05-parameters
    await page.route('**/admin/v1/auth/me', (route) => route.fulfill(json(200, { role: 'tenant_admin' })));
    await page.route('**/admin/v1/parameters', (route) => route.fulfill(json(200, { items: [ITEM], read_only: false })));
    await page.goto('/parameters', { timeout: 20_000 });
    await expect(page.getByTestId('parameters-table')).toBeVisible({ timeout: 20_000 });
    await expect(page.getByRole('button', { name: 'Ask for a change' })).toHaveClass(/btn-outline/);
    await page.getByRole('button', { name: 'Ask for a change' }).click();
    await expect(page.getByRole('button', { name: 'Send for approval' })).toHaveClass(/btn-primary/);
    expect(await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth)).toBe(true);
    await page.screenshot({ path: 'tests/screenshots/ux-plt-05-parameters.png', fullPage: true });
  });

  test('UX-PLT-05-approvals: the approve button is primary, reject is outline, nothing scrolls sideways', async ({ page }) => {
    // @tc UX-PLT-05-approvals
    await page.route('**/admin/v1/auth/me', (route) => route.fulfill(json(200, { role: 'platform_super_admin' })));
    await page.route('**/admin/v1/platform/parameter-requests?**', (route) => route.fulfill(json(200, { items: [REQ], next_before: null, read_only: false })));
    await page.goto('/platform/parameter-approvals', { timeout: 20_000 });
    await expect(page.getByTestId('approvals-table')).toBeVisible({ timeout: 20_000 });
    await expect(page.getByRole('button', { name: 'Approve' })).toHaveClass(/btn-primary/);
    await expect(page.getByRole('button', { name: 'Reject' })).toHaveClass(/btn-outline/);
    expect(await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth)).toBe(true);
    await page.screenshot({ path: 'tests/screenshots/ux-plt-05-approvals.png', fullPage: true });
  });
});
