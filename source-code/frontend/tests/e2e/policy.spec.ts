/**
 * @file     tests/e2e/policy.spec.ts
 * @module   Match policy
 * @description
 *   Browser tests of the Match Strictness and Policy page.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-06
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN06-005, US-TEN06-007, US-TEN06-008
 * @subtask  ST-TEN06-005-FE-08
 * @contract C-TEN06-01, C-TEN06-02
 *
 * Runs against the real console page in a browser; the admin API is stood in for by `page.route`, so no back end is needed.
 */
import { expect, test } from '@playwright/test';
import type { Page } from '@playwright/test';

const json = (status: number, body: unknown) => ({ status, contentType: 'application/json', body: JSON.stringify(body) });
const asRole = (page: Page, role: string) => page.route('**/admin/v1/auth/me', (route) => route.fulfill(json(200, { role })));
const RANGES = { match_threshold: { min: 0.3, max: 0.6 }, min_face_px: { min: 40, max: 300 }, max_head_angle_deg: { min: 5, max: 45 }, liveness_threshold: { min: 0.5, max: 0.95 } };
const DEFAULTS = { match_threshold: 0.42, min_face_px: 80, max_head_angle_deg: 25, liveness_threshold: 0.85 };
const view = (over: Record<string, unknown> = {}) => ({ policy: DEFAULTS, defaults: DEFAULTS, ranges: RANGES, is_default: true, last_change: null, ...over });
const URLS = { timeout: 20_000 };

test.describe('Match strictness and policy', () => {
  test('TC-TEN06-005-J30: an administrator sees the four values with their ranges', async ({ page }) => {
    // @tc TC-TEN06-005-J30
    await asRole(page, 'tenant_admin');
    await page.route('**/admin/v1/policy', (route) => route.fulfill(json(200, view())));
    await page.goto('/policy', { timeout: URLS.timeout });
    await expect(page.getByRole('heading', { name: 'Match Strictness and Policy', level: 1 })).toBeVisible(URLS);
    await expect(page.getByLabel('Match strictness', { exact: true })).toHaveValue('0.42');
    await expect(page.getByText('Allowed range 0.3 to 0.6, set by the platform administrator.')).toBeVisible();
    await expect(page.getByTestId('policy-status')).toContainText('standard values are in use');
    await expect(page.getByRole('button', { name: 'Ask for approval' })).toBeDisabled();
    await page.screenshot({ path: 'tests/screenshots/policy-j30-page.png', fullPage: true });
  });

  test('TC-TEN06-007-J30: a changed value is asked for with a reason and nothing is saved until it is approved', async ({ page }) => {
    // @tc TC-TEN06-007-J30
    await asRole(page, 'tenant_admin');
    const sent: unknown[] = [];
    await page.route('**/admin/v1/policy', (route) => route.fulfill(json(200, view())));
    await page.route('**/admin/v1/parameters', (route) => route.fulfill(json(200, { items: [], read_only: false })));
    await page.route('**/admin/v1/parameter-requests', (route) => {
      sent.push(route.request().postDataJSON());
      return route.fulfill(json(201, { id: 7, key: 'min_face_px', old_value: 80, new_value: 90, reason: 'Poor cameras', state: 'waiting', origin: 'tenant', requested_by: 'ab***@x.com', requested_at: '2026-12-08T10:00:00+00:00', decided_by: null, decided_at: null, decision_note: null }));
    });
    await page.goto('/policy', { timeout: URLS.timeout });
    await expect(page.getByTestId('policy-form')).toBeVisible(URLS);
    await page.getByLabel('Minimum face size (pixels)', { exact: true }).fill('90');
    await expect(page.getByRole('button', { name: 'Ask for approval' })).toBeDisabled();
    await page.getByTestId('policy-reason').fill('Poor cameras');
    await page.getByRole('button', { name: 'Ask for approval' }).click();
    await expect(page.getByTestId('policy-note')).toContainText('Asked for approval: Minimum face size (pixels)', URLS);
    expect(sent).toEqual([{ key: 'min_face_px', value: 90, reason: 'Poor cameras' }]);
    await expect(page.getByLabel('Minimum face size (pixels)', { exact: true })).toHaveValue('80');
  });

  test('TC-PLT05-020-J30: a change that is waiting for approval is shown under its value', async ({ page }) => {
    // @tc TC-PLT05-020-J30
    await asRole(page, 'tenant_admin');
    await page.route('**/admin/v1/policy', (route) => route.fulfill(json(200, view())));
    await page.route('**/admin/v1/parameters', (route) => route.fulfill(json(200, { items: [{ key: 'match_threshold_pct', waiting: { id: 8, new_value: 50 } }], read_only: false })));
    await page.goto('/policy', { timeout: URLS.timeout });
    await expect(page.getByTestId('policy-waiting-match_threshold')).toContainText('A change to 0.5 is waiting for approval', URLS);
  });

  test('TC-TEN06-008-J30: a value outside the range is said in words and cannot be saved; Cancel goes back', async ({ page }) => {
    // @tc TC-TEN06-008-J30
    await asRole(page, 'tenant_admin');
    await page.route('**/admin/v1/policy', (route) => route.fulfill(json(200, view())));
    await page.goto('/policy', { timeout: URLS.timeout });
    await expect(page.getByTestId('policy-form')).toBeVisible(URLS);
    await page.getByLabel('Match strictness', { exact: true }).fill('0.72');
    await expect(page.getByTestId('policy-error-match_threshold')).toHaveText('Value outside the allowed range. Choose a value from 0.3 to 0.6.');
    await expect(page.getByRole('button', { name: 'Ask for approval' })).toBeDisabled();
    await page.getByRole('button', { name: 'Cancel' }).click();
    await expect(page.getByLabel('Match strictness', { exact: true })).toHaveValue('0.42');
    await expect(page.getByTestId('policy-error-match_threshold')).toHaveCount(0);
  });

  test('TC-TEN06-008-J31: a request the server refuses is said in words and the ranges are read again', async ({ page }) => {
    // @tc TC-TEN06-008-J31
    await asRole(page, 'tenant_admin');
    let reads = 0;
    await page.route('**/admin/v1/policy', (route) => {
      reads += 1;
      return route.fulfill(json(200, view()));
    });
    await page.route('**/admin/v1/parameter-requests', (route) => route.fulfill(json(400, { code: 'INVALID_REQUEST' })));
    await page.goto('/policy', { timeout: URLS.timeout });
    await expect(page.getByTestId('policy-form')).toBeVisible(URLS);
    await page.getByLabel('Minimum face size (pixels)', { exact: true }).fill('90');
    await page.getByTestId('policy-reason').fill('Poor cameras');
    await page.getByRole('button', { name: 'Ask for approval' }).click();
    await expect(page.getByTestId('policy-note')).toContainText('The server refused a value', URLS);
    await expect.poll(() => reads).toBeGreaterThanOrEqual(2);
  });

  test('TC-TEN06-001-J31: a failed read shows a retry that reads again', async ({ page }) => {
    // @tc TC-TEN06-001-J31
    await asRole(page, 'tenant_admin');
    let failing = true;
    await page.route('**/admin/v1/policy', (route) => route.fulfill(failing ? json(500, {}) : json(200, view())));
    await page.goto('/policy', { timeout: URLS.timeout });
    await expect(page.getByTestId('policy-failed')).toBeVisible(URLS);
    failing = false;
    await page.getByRole('button', { name: 'Try again' }).click();
    await expect(page.getByTestId('policy-form')).toBeVisible(URLS);
  });

  test('TC-TEN06-001-J32: a 401 opens the Session ended page with this page to return to', async ({ page }) => {
    // @tc TC-TEN06-001-J32
    await asRole(page, 'tenant_admin');
    await page.route('**/admin/v1/policy', (route) => route.fulfill(json(401, {})));
    await page.goto('/policy', { timeout: URLS.timeout });
    await expect(page).toHaveURL(/session-ended\?return_to=%2Fpolicy/, URLS);
  });

  test('TC-TEN06-011-J30: a 403 is said in words', async ({ page }) => {
    // @tc TC-TEN06-011-J30
    await asRole(page, 'tenant_admin');
    await page.route('**/admin/v1/policy', (route) => route.fulfill(json(403, { code: 'FORBIDDEN' })));
    await page.goto('/policy', { timeout: URLS.timeout });
    await expect(page.getByTestId('policy-forbidden')).toBeVisible(URLS);
  });
});
