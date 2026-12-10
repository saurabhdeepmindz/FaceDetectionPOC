/**
 * @file     tests/e2e/tenant-detail.spec.ts
 * @module   Tenant administration
 * @description
 *   Browser tests of the tenant detail page (state and limits).
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT01-004
 * @subtask  ST-PLT01-004-FE-07
 *
 * Runs against the real console page in a browser; the admin API is stood in for by `page.route`, so no back end is needed.
 */
import { expect, test } from '@playwright/test';
import type { Page } from '@playwright/test';

const json = (status: number, body: unknown) => ({ status, contentType: 'application/json', body: JSON.stringify(body) });
const asRole = (page: Page, role: string) => page.route('**/admin/v1/auth/me', (route) => route.fulfill(json(200, { role })));

const ID = 'a1b2c3d4-0000-4000-8000-000000000001';
const PAGE = `/platform/tenants/${ID}`;
const tenant = (over: Record<string, unknown> = {}) => ({ id: ID, display_no: 1, name: 'Alpha Industries', short_code: 'ALPHA', status: 'active', delivery_type: 'cloud_hosted', region: 'ap-south-1', primary_contact: 'R. Menon', created_at: '2026-12-01T00:00:00Z', limits: { requests_per_minute: 60, monthly_allowance: 300000 }, ...over });
const err = (status: number, code: string) => json(status, { request_id: 'r', outcome: 'error', data: null, error: { code, message: 'x', hint: null } });

test.describe('Tenant detail', () => {
  test('TC-PLT01-004-J30: the page shows the facts, the state and the limits', async ({ page }) => {
    // @tc TC-PLT01-004-J30
    await asRole(page, 'platform_super_admin');
    await page.route(`**/admin/v1/tenants/${ID}`, (route) => route.fulfill(json(200, tenant())));
    await page.goto(PAGE);
    await expect(page.getByRole('heading', { name: 'Alpha Industries', level: 1 })).toBeVisible();
    await expect(page.getByTestId('facts')).toContainText('TEN-001 (ALPHA)');
    await expect(page.getByTestId('status-badge')).toHaveText('Active');
    await expect(page.getByLabel('Requests per minute per key')).toHaveValue('60');
    await page.screenshot({ path: 'tests/screenshots/tenant-detail-j30-page.png', fullPage: true });
  });

  test('TC-PLT01-014-J30: a Super Administrator sets the keep period and the page reloads the tenant', async ({ page }) => {
    // @tc TC-PLT01-014-J30
    await asRole(page, 'platform_super_admin');
    let months = 12;
    const sent: unknown[] = [];
    await page.route(`**/admin/v1/tenants/${ID}`, (route) => route.fulfill(json(200, tenant({ keep_months: months }))));
    await page.route(`**/admin/v1/tenants/${ID}/keep-period`, (route) => {
      const body = route.request().postDataJSON() as { keep_months: number };
      sent.push(body);
      months = body.keep_months;
      return route.fulfill(json(200, { keep_months: months }));
    });
    await page.goto(PAGE);
    await expect(page.getByLabel('Months to keep (1 to 120)')).toHaveValue('12');
    await page.getByLabel('Months to keep (1 to 120)').fill('0');
    await page.getByRole('button', { name: 'Save keep period' }).click();
    await expect(page.getByText('Enter a whole number from 1 to 120.')).toBeVisible();
    expect(sent).toEqual([]);
    await page.getByLabel('Months to keep (1 to 120)').fill('24');
    await page.getByRole('button', { name: 'Save keep period' }).click();
    await expect(page.getByTestId('keep-note')).toHaveText('The keep period is saved.');
    expect(sent).toEqual([{ keep_months: 24 }]);
    await page.screenshot({ path: 'tests/screenshots/tenant-detail-j35-keep-period.png', fullPage: true });
  });

  test('TC-PLT01-014-J31: Support sees the keep period but cannot change it', async ({ page }) => {
    // @tc TC-PLT01-014-J31
    await asRole(page, 'platform_support');
    await page.route(`**/admin/v1/tenants/${ID}`, (route) => route.fulfill(json(200, tenant({ keep_months: 18 }))));
    await page.goto(PAGE);
    await expect(page.getByLabel('Months to keep (1 to 120)')).toHaveValue('18');
    await expect(page.getByLabel('Months to keep (1 to 120)')).toBeDisabled();
    await expect(page.getByRole('button', { name: 'Save keep period' })).toHaveCount(0);
  });

  test('TC-PLT01-004-J31: suspend then reactivate send one call each and the page follows the answer', async ({ page }) => {
    // @tc TC-PLT01-004-J31
    await asRole(page, 'platform_super_admin');
    let status = 'active';
    const bodies: unknown[] = [];
    await page.route(`**/admin/v1/tenants/${ID}`, (route) => route.fulfill(json(200, tenant({ status }))));
    await page.route(`**/admin/v1/tenants/${ID}/status`, (route) => {
      const body = route.request().postDataJSON() as { status: string };
      bodies.push(body);
      status = body.status;
      return route.fulfill(json(200, tenant({ status })));
    });
    await page.goto(PAGE);
    await page.getByRole('button', { name: 'Suspend' }).click();
    await expect(page.getByTestId('status-question')).toContainText('nothing is deleted');
    await expect(page.getByRole('button', { name: 'Suspend this tenant' })).toBeDisabled();
    await page.getByLabel('Reason (required)').fill('Invoice unpaid');
    await page.getByRole('button', { name: 'Suspend this tenant' }).click();
    await expect(page.getByTestId('status-badge')).toHaveText('Suspended');
    await page.screenshot({ path: 'tests/screenshots/tenant-detail-j31-suspended.png' });
    await page.getByRole('button', { name: 'Reactivate' }).click();
    await page.getByLabel('Reason (required)').fill('Paid');
    await page.getByRole('button', { name: 'Reactivate this tenant' }).click();
    await expect(page.getByTestId('status-badge')).toHaveText('Active');
    expect(bodies).toEqual([{ status: 'suspended', reason: 'Invoice unpaid' }, { status: 'active', reason: 'Paid' }]);
  });

  test('TC-PLT01-004-J32: an offboard needs the short code typed again and sends it', async ({ page }) => {
    // @tc TC-PLT01-004-J32
    await asRole(page, 'platform_super_admin');
    const bodies: unknown[] = [];
    await page.route(`**/admin/v1/tenants/${ID}`, (route) => route.fulfill(json(200, tenant())));
    await page.route(`**/admin/v1/tenants/${ID}/status`, (route) => {
      bodies.push(route.request().postDataJSON());
      return route.fulfill(json(200, tenant({ status: 'offboarded' })));
    });
    await page.goto(PAGE);
    await page.getByRole('button', { name: 'Offboard', exact: true }).click();
    const go = page.getByRole('button', { name: 'Offboard this tenant' });
    await expect(go).toBeDisabled();
    await expect(page.getByTestId('status-question')).toContainText('cannot be undone');
    await page.screenshot({ path: 'tests/screenshots/tenant-detail-j32-confirm.png' });
    await page.getByLabel('Type the short code to confirm').fill('alpha');
    await expect(go).toBeDisabled();
    await page.getByLabel('Reason (required)').fill('Contract ended');
    await go.click();
    await expect(page.getByTestId('status-badge')).toHaveText('Offboarded');
    await expect(page.getByRole('button', { name: 'Suspend' })).toHaveCount(0);
    expect(bodies).toEqual([{ status: 'offboarded', reason: 'Contract ended', confirm: 'alpha' }]);
  });

  test('TC-PLT01-004-J33: the limits are checked, then sent with PUT', async ({ page }) => {
    // @tc TC-PLT01-004-J33
    await asRole(page, 'platform_super_admin');
    const bodies: unknown[] = [];
    await page.route(`**/admin/v1/tenants/${ID}`, (route) => route.fulfill(json(200, tenant())));
    await page.route(`**/admin/v1/tenants/${ID}/limits`, (route) => {
      expect(route.request().method()).toBe('PUT');
      bodies.push(route.request().postDataJSON());
      return route.fulfill(json(200, { requests_per_minute: 120, monthly_allowance: 300000 }));
    });
    await page.goto(PAGE);
    await page.getByLabel('Requests per minute per key').fill('0');
    await page.getByRole('button', { name: 'Save limits' }).click();
    await expect(page.getByText('Enter a whole number from 1 to 6000.')).toBeVisible();
    expect(bodies).toHaveLength(0);
    await page.getByLabel('Requests per minute per key').fill('120');
    await page.getByRole('button', { name: 'Save limits' }).click();
    await expect(page.getByTestId('limits-note')).toHaveText('The limits are saved.');
    expect(bodies).toEqual([{ requests_per_minute: 120, monthly_allowance: 300000 }]);
  });

  test('TC-PLT01-004-E30: support sees the page and no change controls', async ({ page }) => {
    // @tc TC-PLT01-004-E30
    await asRole(page, 'platform_support');
    await page.route(`**/admin/v1/tenants/${ID}`, (route) => route.fulfill(json(200, tenant())));
    await page.goto(PAGE);
    await expect(page.getByTestId('view-only')).toBeVisible();
    await expect(page.getByRole('button', { name: 'Suspend' })).toHaveCount(0);
    await expect(page.getByRole('button', { name: 'Save limits' })).toHaveCount(0);
  });

  test('TC-PLT01-004-E31: a step the server refuses shows its note, and an unknown tenant shows not found', async ({ page }) => {
    // @tc TC-PLT01-004-E31
    await asRole(page, 'platform_super_admin');
    await page.route(`**/admin/v1/tenants/${ID}`, (route) => route.fulfill(json(200, tenant())));
    await page.route(`**/admin/v1/tenants/${ID}/status`, (route) => route.fulfill(err(409, 'CONFLICT')));
    await page.goto(PAGE);
    await page.getByRole('button', { name: 'Suspend' }).click();
    await page.getByLabel('Reason (required)').fill('Invoice unpaid');
    await page.getByRole('button', { name: 'Suspend this tenant' }).click();
    await expect(page.getByTestId('status-note')).toContainText('not allowed now');
    await page.unroute(`**/admin/v1/tenants/${ID}`);
    await page.route('**/admin/v1/tenants/a1b2c3d4-0000-4000-8000-000000000002', (route) => route.fulfill(err(404, 'NOT_FOUND')));
    await page.goto('/platform/tenants/a1b2c3d4-0000-4000-8000-000000000002');
    await expect(page.getByTestId('not-found')).toBeVisible();
  });

  test('TC-PLT01-004-E32: a 401 opens the Session ended page with this page to return to', async ({ page }) => {
    // @tc TC-PLT01-004-E32
    await asRole(page, 'platform_super_admin');
    await page.route(`**/admin/v1/tenants/${ID}`, (route) => route.fulfill(err(401, 'UNAUTHORIZED')));
    await page.goto(PAGE);
    await expect(page).toHaveURL(/session-ended\?return_to=%2Fplatform%2Ftenants%2Fa1b2c3d4/);
  });

  test('TC-PLT01-004-J34: a name in the list opens its page', async ({ page }) => {
    // @tc TC-PLT01-004-J34
    await asRole(page, 'platform_super_admin');
    await page.route('**/admin/v1/tenants?*', (route) => route.fulfill(json(200, { items: [tenant()], total: 1, offset: 0, limit: 25 })));
    await page.route(`**/admin/v1/tenants/${ID}`, (route) => route.fulfill(json(200, tenant())));
    await page.goto('/platform/tenants');
    await page.getByRole('button', { name: 'Alpha Industries' }).click();
    await expect(page).toHaveURL(new RegExp(`/platform/tenants/${ID}$`));
    await expect(page.getByTestId('tenant-detail')).toBeVisible();
  });

  const allowance = (over: Record<string, unknown> = {}) => ({ month: '2026-12-01', monthly_allowance: 1000, used: 850, percent: 85, warned: true, ...over });
  const OFF = { features: { infrared: false, standalone_liveness: false } };

  test('TC-PLT02-010-J33: the page shows the checks used this month with the warning from 80 per cent', async ({ page }) => {
    // @tc TC-PLT02-010-J33
    await asRole(page, 'platform_super_admin');
    await page.route(`**/admin/v1/tenants/${ID}`, (route) => route.fulfill(json(200, tenant())));
    await page.route(`**/admin/v1/tenants/${ID}/features`, (route) => route.fulfill(json(200, OFF)));
    await page.route(`**/admin/v1/tenants/${ID}/allowance`, (route) => route.fulfill(json(200, allowance())));
    await page.goto(PAGE);
    await expect(page.getByTestId('allowance-used')).toHaveText('850 of 1,000 checks used (85%)');
    await expect(page.getByTestId('allowance-warning')).toContainText('Eighty per cent');
    await expect(page.getByTestId('allowance-warned')).toBeVisible();
    await page.screenshot({ path: 'tests/screenshots/tenant-detail-j33-allowance.png', fullPage: true });
  });

  test('TC-PLT02-009-J34: a super administrator switches a capability on and the one change is sent', async ({ page }) => {
    // @tc TC-PLT02-009-J34
    await asRole(page, 'platform_super_admin');
    const bodies: unknown[] = [];
    await page.route(`**/admin/v1/tenants/${ID}`, (route) => route.fulfill(json(200, tenant())));
    await page.route(`**/admin/v1/tenants/${ID}/allowance`, (route) => route.fulfill(json(200, allowance({ used: 5, percent: 0, warned: false }))));
    await page.route(`**/admin/v1/tenants/${ID}/features`, (route) => {
      if (route.request().method() === 'PUT') {
        bodies.push(route.request().postDataJSON());
        return route.fulfill(json(200, { features: { infrared: true, standalone_liveness: false } }));
      }
      return route.fulfill(json(200, OFF));
    });
    await page.goto(PAGE);
    const save = page.getByRole('button', { name: 'Save capabilities' });
    await expect(save).toBeDisabled();
    await page.getByLabel('Infrared check').check();
    await expect(save).toBeEnabled();
    await save.click();
    await expect(page.getByTestId('capabilities-note')).toHaveText('The capabilities are saved.');
    await expect(page.getByLabel('Infrared check')).toBeChecked();
    expect(bodies).toEqual([{ features: { infrared: true, standalone_liveness: false } }]);
    await page.screenshot({ path: 'tests/screenshots/tenant-detail-j34-capabilities.png', fullPage: true });
  });

  test('TC-PLT02-009-S33: support reads the capabilities and has no save button', async ({ page }) => {
    // @tc TC-PLT02-009-S33
    await asRole(page, 'platform_support');
    await page.route(`**/admin/v1/tenants/${ID}`, (route) => route.fulfill(json(200, tenant())));
    await page.route(`**/admin/v1/tenants/${ID}/features`, (route) => route.fulfill(json(200, OFF)));
    await page.route(`**/admin/v1/tenants/${ID}/allowance`, (route) => route.fulfill(json(200, allowance())));
    await page.goto(PAGE);
    await expect(page.getByTestId('capabilities-view-only')).toBeVisible();
    await expect(page.getByLabel('Infrared check')).toBeDisabled();
    await expect(page.getByRole('button', { name: 'Save capabilities' })).toHaveCount(0);
  });

  test('TC-PLT02-009-E33: a refused change shows the reason and keeps the page', async ({ page }) => {
    // @tc TC-PLT02-009-E33
    await asRole(page, 'platform_super_admin');
    await page.route(`**/admin/v1/tenants/${ID}`, (route) => route.fulfill(json(200, tenant())));
    await page.route(`**/admin/v1/tenants/${ID}/allowance`, (route) => route.fulfill(json(200, allowance())));
    await page.route(`**/admin/v1/tenants/${ID}/features`, (route) => (route.request().method() === 'PUT' ? route.fulfill(err(409, 'CONFLICT')) : route.fulfill(json(200, OFF))));
    await page.goto(PAGE);
    await page.getByLabel('Standalone live-person check').check();
    await page.getByRole('button', { name: 'Save capabilities' }).click();
    await expect(page.getByTestId('capabilities-note')).toContainText('may have been offboarded');
    await expect(page.getByTestId('limits-card')).toBeVisible();
  });
  test('TC-PLT01-011-J33: a Super Administrator sends the invitation again from the tenant page', async ({ page }) => {
    // @tc TC-PLT01-011-J33
    await asRole(page, 'platform_super_admin');
    let calls = 0;
    await page.route(`**/admin/v1/tenants/${ID}`, (route) => route.fulfill(json(200, tenant())));
    await page.route(`**/admin/v1/tenants/${ID}/invitation/resend`, (route) => {
      calls += 1;
      return route.fulfill(json(200, { invitation_sent: calls > 1 }));
    });
    await page.goto(PAGE);
    await page.getByRole('button', { name: 'Send invitation again' }).click();
    await expect(page.getByTestId('invitation-note')).toHaveText('The invitation could not be sent. Try again later.');
    await page.getByRole('button', { name: 'Send invitation again' }).click();
    await expect(page.getByTestId('invitation-note')).toHaveText('The invitation was sent again.');
    await page.screenshot({ path: 'tests/screenshots/tenant-detail-j33-invitation.png', fullPage: true });
  });

  test('TC-PLT01-011-J34: Support does not see the invitation button', async ({ page }) => {
    // @tc TC-PLT01-011-J34
    await asRole(page, 'platform_support');
    await page.route(`**/admin/v1/tenants/${ID}`, (route) => route.fulfill(json(200, tenant())));
    await page.goto(PAGE);
    await expect(page.getByTestId('limits-card')).toBeVisible();
    await expect(page.getByRole('button', { name: 'Send invitation again' })).toHaveCount(0);
  });
  test('TC-PLT01-015-J33: a Super Administrator makes a one-time link, copies it and hides it', async ({ page, context }) => {
    // @tc TC-PLT01-015-J33
    await context.grantPermissions(['clipboard-read', 'clipboard-write']);
    await asRole(page, 'platform_super_admin');
    await page.route(`**/admin/v1/tenants/${ID}`, (route) => route.fulfill(json(200, tenant())));
    await page.route(`**/admin/v1/tenants/${ID}/invitation/link`, (route) => route.fulfill(json(200, { link: 'https://console.example.org/set-password?token=abc123', valid_days: 7 })));
    await page.goto(PAGE);
    await expect(page.getByTestId('invitation-link')).toHaveCount(0);
    await page.getByRole('button', { name: 'Make invitation link' }).click();
    await expect(page.getByTestId('invitation-link')).toHaveValue('https://console.example.org/set-password?token=abc123');
    await page.getByRole('button', { name: 'Copy link' }).click();
    await expect(page.getByTestId('invitation-copy-note')).toHaveText('Copied.');
    expect(await page.evaluate(() => navigator.clipboard.readText())).toBe('https://console.example.org/set-password?token=abc123');
    await page.screenshot({ path: 'tests/screenshots/tenant-detail-j36-invitation-link.png', fullPage: true });
    await page.getByRole('button', { name: 'Hide link' }).click();
    await expect(page.getByTestId('invitation-link')).toHaveCount(0);
  });

  test('TC-PLT01-015-E33: an administrator who already accepted gets a plain line, no link', async ({ page }) => {
    // @tc TC-PLT01-015-E33
    await asRole(page, 'platform_super_admin');
    await page.route(`**/admin/v1/tenants/${ID}`, (route) => route.fulfill(json(200, tenant())));
    await page.route(`**/admin/v1/tenants/${ID}/invitation/link`, (route) => route.fulfill(err(409, 'ALREADY_ACCEPTED')));
    await page.goto(PAGE);
    await page.getByRole('button', { name: 'Make invitation link' }).click();
    await expect(page.getByTestId('invitation-link-note')).toHaveText('The administrator has already accepted the invitation.');
    await expect(page.getByTestId('invitation-link')).toHaveCount(0);
  });
});
