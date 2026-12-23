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
 * @story    US-TEN06-005, US-TEN06-007, US-TEN06-008, US-TEN06-020, US-TEN06-021
 * @subtask  ST-TEN06-005-FE-08
 * @contract C-TEN06-01, C-TEN06-02
 *
 * Runs against the real console page in a browser; the admin API is stood in for by `page.route`, so no back end is needed.
 */
import { expect, test } from '@playwright/test';
import type { Page } from '@playwright/test';

const json = (status: number, body: unknown) => ({ status, contentType: 'application/json', body: JSON.stringify(body) });
const asRole = (page: Page, role: string) => page.route('**/admin/v1/auth/me', (route) => route.fulfill(json(200, { role })));
const RANGES = { match_threshold: { min: 0.3, max: 0.6 }, min_face_px: { min: 40, max: 300 }, max_head_angle_deg: { min: 5, max: 45 }, liveness_threshold: { min: 0.45, max: 0.95 }, min_face_height_percent: { min: 5, max: 60 }, max_centre_offset_percent: { min: 10, max: 50 }, max_yaw_deg: { min: 5, max: 45 }, max_pitch_deg: { min: 5, max: 45 }, max_roll_deg: { min: 5, max: 45 } };
const DEFAULTS = { match_threshold: 0.42, min_face_px: 80, max_head_angle_deg: 25, liveness_threshold: 0.85, min_face_height_percent: 20, max_centre_offset_percent: 25, max_yaw_deg: 25, max_pitch_deg: 20, max_roll_deg: 20 };
const view = (over: Record<string, unknown> = {}) => ({ policy: DEFAULTS, defaults: DEFAULTS, ranges: RANGES, is_default: true, last_change: null, ...over });
const URLS = { timeout: 20_000 };

const STD = { min_height_pct: 18, min_height_px: 80, max_centre_offset_pct: 32, max_yaw: 22, max_pitch: 22, max_roll: 20, dominance_ratio: 1.8, min_confidence: 0.72 };
const RNG = Object.fromEntries(Object.keys(STD).map((k) => [k, { min: 5, max: 100 }]));
const groups = (list: unknown[]) => ({ groups: list, standard: STD, ranges: RNG });

test.describe('Match strictness and policy', () => {
  test.beforeEach(async ({ page }) => {
    // the group limits section loads its list on every visit; an empty answer keeps the older journeys quiet (a later, narrower route in a test wins)
    await page.route(/\/admin\/v1\/policy\/groups$/, (route) => route.fulfill(json(200, groups([]))));
  });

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

  test('TC-TEN06-021-J30: the preset fills the whole form, sends nothing, and the five limits are then asked for with one reason', async ({ page }) => {
    // @tc TC-TEN06-021-J30
    await asRole(page, 'tenant_admin');
    const sent: Array<{ key: string; value: number; reason: string }> = [];
    await page.route('**/admin/v1/policy', (route) => route.fulfill(json(200, view())));
    await page.route('**/admin/v1/parameters', (route) => route.fulfill(json(200, { items: [], read_only: false })));
    await page.route('**/admin/v1/parameter-requests', (route) => {
      sent.push(route.request().postDataJSON());
      return route.fulfill(json(201, { id: sent.length, state: 'waiting' }));
    });
    await page.goto('/policy', { timeout: URLS.timeout });
    await expect(page.getByTestId('policy-group-photo')).toBeVisible(URLS);
    await page.getByRole('button', { name: 'Fill in the values for photos from phones' }).click();
    expect(sent).toEqual([]);
    await expect(page.getByLabel('Largest head nod up or down (degrees)', { exact: true })).toHaveValue('35');
    await expect(page.getByLabel('Smallest face height (percent of the picture)', { exact: true })).toHaveValue('15');
    await expect(page.getByLabel('Live-person pass mark', { exact: true })).toHaveValue('0.5');
    await page.getByTestId('policy-reason').fill('Photos from phones in the field');
    await page.getByRole('button', { name: 'Ask for approval' }).click();
    await expect(page.getByTestId('policy-note')).toContainText('Asked for approval', URLS);
    const byKey = Object.fromEntries(sent.map((r) => [r.key, r.value]));
    expect(byKey).toMatchObject({ min_face_height_percent: 15, max_centre_offset_percent: 35, max_yaw_deg: 35, max_pitch_deg: 35, max_roll_deg: 25, match_threshold_pct: 50, liveness_threshold_pct: 50, min_face_px: 60, max_head_angle_deg: 35 });
    expect(sent.every((r) => r.reason === 'Photos from phones in the field')).toBe(true);
    await page.screenshot({ path: 'tests/screenshots/policy-j30-preset.png', fullPage: true });
  });

  test('TC-TEN06-020-J30: a photo limit outside its range is said in words and cannot be asked for', async ({ page }) => {
    // @tc TC-TEN06-020-J30
    await asRole(page, 'tenant_admin');
    await page.route('**/admin/v1/policy', (route) => route.fulfill(json(200, view())));
    await page.goto('/policy', { timeout: URLS.timeout });
    await expect(page.getByTestId('policy-form')).toBeVisible(URLS);
    await page.getByLabel('Largest head nod up or down (degrees)', { exact: true }).fill('60');
    await expect(page.getByTestId('policy-error-max_pitch_deg')).toHaveText('Value outside the allowed range. Choose a value from 5 to 45.');
    await page.getByLabel('Largest head nod up or down (degrees)', { exact: true }).fill('30.5');
    await expect(page.getByTestId('policy-error-max_pitch_deg')).toHaveText('Enter a whole number.');
    await page.getByTestId('policy-reason').fill('Phone photos');
    await expect(page.getByRole('button', { name: 'Ask for approval' })).toBeDisabled();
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

  test('TC-API04-003-J31: an administrator sets limits for one group, sees them listed and puts the group back to the standard values', async ({ page }) => {
    // @tc TC-API04-003-J31
    await asRole(page, 'tenant_admin');
    await page.route('**/admin/v1/policy', (route) => route.fulfill(json(200, view())));
    let list: unknown[] = [];
    const sent: unknown[] = [];
    await page.route(/\/admin\/v1\/policy\/groups$/, (route) => route.fulfill(json(200, groups(list))));
    await page.route(/\/admin\/v1\/policy\/groups\/gate-a$/, (route) => {
      if (route.request().method() === 'PUT') {
        sent.push(route.request().postDataJSON());
        list = [{ group_id: 'gate-a', limits: { max_yaw: 30 }, updated_by: 'user-1234567', updated_at: '2026-12-11T10:00:00+00:00' }];
        return route.fulfill(json(200, { group_id: 'gate-a', limits: { max_yaw: 30 }, changed: ['max_yaw'] }));
      }
      list = [];
      return route.fulfill({ status: 204 });
    });
    await page.goto('/policy', { timeout: URLS.timeout });
    await expect(page.getByRole('heading', { name: 'Gate limits for each group' })).toBeVisible(URLS);
    await expect(page.getByText('No group has limits of its own.')).toBeVisible(URLS);
    await page.getByLabel('Group (as used by the terminal)').fill('gate-a');
    await page.getByLabel('Head turned left or right (degrees)').fill('30');
    await page.getByRole('button', { name: 'Save limits' }).click();
    await expect(page.getByTestId('group-limits-note')).toContainText('Limits saved for gate-a.', URLS);
    await expect(page.getByTestId('group-limits-row')).toContainText('gate-a');
    expect(sent).toEqual([{ limits: { max_yaw: 30 } }]);
    await page.screenshot({ path: 'tests/screenshots/policy-j31-group-limits.png', fullPage: true });
    await page.getByRole('button', { name: 'Use the standard values' }).click();
    await expect(page.getByTestId('group-limits-note')).toContainText('gate-a uses the standard values again.', URLS);
    await expect(page.getByText('No group has limits of its own.')).toBeVisible(URLS);
  });

  test('TC-API04-004-J31: a limit outside its range is refused in words and nothing is changed', async ({ page }) => {
    // @tc TC-API04-004-J31
    await asRole(page, 'tenant_admin');
    await page.route('**/admin/v1/policy', (route) => route.fulfill(json(200, view())));
    await page.route(/\/admin\/v1\/policy\/groups\/gate-a$/, (route) => route.fulfill(json(400, { error: { code: 'INVALID_REQUEST' } })));
    await page.goto('/policy', { timeout: URLS.timeout });
    await page.getByLabel('Group (as used by the terminal)').fill('gate-a');
    await page.getByLabel('Head turned left or right (degrees)').fill('90');
    await page.getByRole('button', { name: 'Save limits' }).click();
    await expect(page.getByTestId('group-limits-error')).toContainText('Nothing was saved', URLS);
  });
});
