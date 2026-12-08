/**
 * @file     tests/e2e/tenant-create.spec.ts
 * @module   Tenant administration
 * @description
 *   Browser tests of the Create Tenant screen (PLT-05).
 *   In plain words: valid create, validation errors, duplicate short code, on-premise disables the region, a view-only role has no form, the not-sent result and Send again.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-01
 * @lld-file docs/modules/PLT/lld/EPIC-PLT-01/LLD-EPIC-PLT-01-tenant-onboarding-and-lifecycle-v0.1.md
 * @pseudo-source docs/modules/PLT/lld/EPIC-PLT-01/pseudo-code/tests/e2e/tenant-create.spec.ts
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT01-010
 * @subtask  ST-PLT01-010-FE-08
 * @contract C-PLT01-02
 *
 * Runs against the real console page in a browser; the admin API is stood in for by `page.route`, so no back end is needed.
 */
import { expect, test } from '@playwright/test';
import type { Page } from '@playwright/test';

const PAGE = '/tenants/createtenant';
const CREATED = {
  id: 'a1b2c3d4-0000-4000-8000-000000000001', display_no: null, name: 'Alpha Industries', short_code: 'ALPHA', status: 'active', delivery_type: 'cloud_hosted', region: 'ap-south-1',
  primary_contact: 'R. Menon', created_at: '2026-12-07T10:00:00+00:00', limits: { requests_per_minute: 60, monthly_allowance: 300000 }, first_admin: { name: 'Asha Rao', email: 'a***@example.com' }, invitation_sent: true,
};
const json = (status: number, body: unknown) => ({ status, contentType: 'application/json', body: JSON.stringify(body) });

async function fillGood(page: Page, over: Partial<Record<string, string>> = {}) {
  await page.getByLabel(/Company name/).fill(over.name ?? 'Alpha Industries');
  await page.getByLabel(/Short code/).fill(over.code ?? 'ALPHA');
  await page.getByLabel(/Primary contact/).fill('R. Menon');
  await page.getByLabel(/First administrator, name/).fill('Asha Rao');
  await page.getByLabel(/First administrator, e-mail/).fill('asha@example.com');
}

test.describe('Create Tenant', () => {
  test('TC-PLT01-010-J01: a good form is sent once with a key and the result page opens', async ({ page }) => {
    // @tc TC-PLT01-010-J01
    const seen: { key: string | undefined; console: string | undefined; body: unknown }[] = [];
    await page.route('**/admin/v1/tenants', (route) => {
      const r = route.request();
      seen.push({ key: r.headers()['idempotency-key'], console: r.headers()['x-fdapi-console'], body: r.postDataJSON() });
      return route.fulfill(json(201, CREATED));
    });
    await page.goto(PAGE);
    await expect(page.getByRole('heading', { name: 'Create Tenant', level: 1 })).toBeVisible();
    await page.screenshot({ path: 'tests/screenshots/tenant-create-j01-form.png' });
    await fillGood(page);
    await page.getByRole('button', { name: 'Create tenant' }).click();
    await expect(page.getByTestId('tenant-created-box')).toContainText('Tenant created');
    await expect(page.getByTestId('tenant-created-box')).toContainText('An invitation was sent to a***@example.com');
    expect(seen).toHaveLength(1);
    expect(seen[0].key).toMatch(/^[0-9a-f-]{36}$/);
    expect(seen[0].console).toBe('1');
    expect(seen[0].body).toEqual({
      name: 'Alpha Industries', short_code: 'ALPHA', primary_contact: 'R. Menon', delivery_type: 'cloud_hosted', region: 'ap-south-1',
      requests_per_minute: 60, monthly_allowance: 300000, admin_name: 'Asha Rao', admin_email: 'asha@example.com',
    });
    await page.screenshot({ path: 'tests/screenshots/tenant-create-j01-result.png' });
  });

  test('TC-PLT01-010-E01: an empty form names every field and sends nothing', async ({ page }) => {
    // @tc TC-PLT01-010-E01
    let calls = 0;
    await page.route('**/admin/v1/tenants', (route) => {
      calls += 1;
      return route.fulfill(json(201, CREATED));
    });
    await page.goto(PAGE);
    await page.getByRole('button', { name: 'Create tenant' }).click();
    await expect(page.getByTestId('create-tenant-banner')).toContainText('Please correct the highlighted fields');
    for (const m of ['Enter the company name.', 'Enter a short code.', 'Enter the primary contact.', 'Enter the administrator name.', 'Enter a valid e-mail address.']) {
      await expect(page.getByText(m)).toBeVisible();
    }
    expect(calls).toBe(0);
    await page.screenshot({ path: 'tests/screenshots/tenant-create-e01.png' });
  });

  test('TC-PLT01-010-E02: a short code in use shows the other company and creates nothing', async ({ page }) => {
    // @tc TC-PLT01-010-E02
    await page.route('**/admin/v1/tenants', (route) =>
      route.fulfill(json(409, { request_id: 'r1', outcome: 'error', data: null, error: { code: 'SHORT_CODE_IN_USE', message: 'x', hint: 'Used by ABC Industries.' } })),
    );
    await page.goto(PAGE);
    await fillGood(page, { code: 'ABCIND' });
    await page.getByRole('button', { name: 'Create tenant' }).click();
    await expect(page.getByTestId('create-tenant-banner')).toContainText('Short code already in use');
    await expect(page.getByText('The short code ABCIND is already used by ABC Industries. Choose another.')).toBeVisible();
    await expect(page.getByTestId('tenant-created')).toHaveCount(0);
    await page.screenshot({ path: 'tests/screenshots/tenant-create-e02.png' });
  });

  test('TC-PLT01-010-J02: on-premise turns the region off and sends none', async ({ page }) => {
    // @tc TC-PLT01-010-J02
    let body: Record<string, unknown> = {};
    await page.route('**/admin/v1/tenants', (route) => {
      body = route.request().postDataJSON();
      return route.fulfill(json(201, { ...CREATED, delivery_type: 'on_premise', region: null }));
    });
    await page.goto(PAGE);
    await expect(page.getByLabel(/Region/)).toBeEnabled();
    await page.getByLabel(/Deployment type/).selectOption('on_premise');
    await expect(page.getByLabel(/Region/)).toBeDisabled();
    await fillGood(page);
    await page.getByRole('button', { name: 'Create tenant' }).click();
    await expect(page.getByTestId('tenant-created')).toBeVisible();
    expect(body.delivery_type).toBe('on_premise');
    expect(body.region).toBeNull();
  });

  test('TC-PLT01-010-E06: a view-only role sees no form', async ({ page }) => {
    // @tc TC-PLT01-010-E06
    await page.goto(PAGE); // the dev server builds the page once, so the move after sign-in stays inside the app and keeps the role in memory
    await page.route('**/admin/v1/auth/login', (route) => route.fulfill(json(200, { mfa_required: true })));
    await page.route('**/admin/v1/auth/code', (route) => route.fulfill(json(200, { role: 'platform_support', redirect_to: PAGE })));
    await page.goto(`/login?return_to=${encodeURIComponent(PAGE)}`);
    await page.getByLabel('Username').fill('support');
    await page.getByLabel('Password').fill('a-long-secret-1');
    await page.getByRole('button', { name: 'Continue' }).click();
    await page.getByLabel(/Six-digit code/).fill('123456');
    await page.getByRole('button', { name: 'Sign in' }).click();
    await expect(page).toHaveURL(/\/tenants\/createtenant$/);
    await expect(page.getByTestId('create-tenant-view-only')).toContainText('Only the Platform Super Administrator');
    await expect(page.getByRole('button', { name: 'Create tenant' })).toHaveCount(0);
    await page.screenshot({ path: 'tests/screenshots/tenant-create-e06.png' });
  });

  test('TC-PLT01-011-E01: when the invitation was not sent the page says so and Send again works', async ({ page }) => {
    // @tc TC-PLT01-011-E01
    let resent = 0;
    await page.route('**/admin/v1/tenants', (route) => route.fulfill(json(201, { ...CREATED, invitation_sent: false })));
    await page.route('**/admin/v1/tenants/*/invitation/resend', (route) => {
      resent += 1;
      return route.fulfill(json(200, { invitation_sent: true }));
    });
    await page.goto(PAGE);
    await fillGood(page);
    await page.getByRole('button', { name: 'Create tenant' }).click();
    await expect(page.getByTestId('invitation-not-sent')).toContainText('Invitation not sent');
    await page.screenshot({ path: 'tests/screenshots/tenant-create-011-e01-not-sent.png' });
    await page.getByRole('button', { name: 'Send again' }).click();
    await expect(page.getByTestId('resend-note')).toHaveText('The invitation was sent again.');
    await expect(page.getByTestId('invitation-not-sent')).toHaveCount(0);
    expect(resent).toBe(1);
  });

  test('TC-PLT01-011-E02: a resend refused because the password was set says so', async ({ page }) => {
    // @tc TC-PLT01-011-E02
    await page.route('**/admin/v1/tenants', (route) => route.fulfill(json(201, { ...CREATED, invitation_sent: false })));
    await page.route('**/admin/v1/tenants/*/invitation/resend', (route) =>
      route.fulfill(json(409, { request_id: 'r1', outcome: 'error', data: null, error: { code: 'ALREADY_ACCEPTED', message: 'x', hint: null } })),
    );
    await page.goto(PAGE);
    await fillGood(page);
    await page.getByRole('button', { name: 'Create tenant' }).click();
    await page.getByRole('button', { name: 'Send again' }).click();
    await expect(page.getByTestId('resend-note')).toHaveText('The administrator has already accepted the invitation.');
  });

  test('TC-PLT01-010-S01: hostile text is sent as typed and shown as text', async ({ page }) => {
    // @tc TC-PLT01-010-S01
    const hostile = '<img src=x onerror="window.__hit=1"> & Co';
    let sent: Record<string, unknown> = {};
    await page.route('**/admin/v1/tenants', (route) => {
      sent = route.request().postDataJSON();
      return route.fulfill(json(201, { ...CREATED, name: hostile }));
    });
    await page.goto(PAGE);
    await fillGood(page, { name: hostile });
    await page.getByRole('button', { name: 'Create tenant' }).click();
    await expect(page.getByTestId('tenant-created-box')).toContainText(hostile);
    expect(sent.name).toBe(hostile);
    expect(await page.evaluate(() => (window as unknown as { __hit?: number }).__hit)).toBeUndefined();
    await expect(page.locator('[data-testid="tenant-created"] img')).toHaveCount(0);
  });

  test('TC-PLT01-010-S02: an ended session opens the Session ended page that returns here', async ({ page }) => {
    // @tc TC-PLT01-010-S02
    await page.route('**/admin/v1/tenants', (route) => route.fulfill(json(401, { request_id: 'r1', outcome: 'error', data: null, error: { code: 'UNAUTHORIZED', message: 'x', hint: null } })));
    await page.goto(PAGE);
    await fillGood(page);
    await page.getByRole('button', { name: 'Create tenant' }).click();
    await expect(page).toHaveURL(/\/session-ended\?return_to=%2Ftenants%2Fcreatetenant$/);
  });

  test('CD-15: after a reload the role is asked of the server; a viewer sees no form', async ({ page }) => {
    // supporting case of decision CD-15 (no TC id)
    let asked = 0;
    await page.route('**/admin/v1/auth/me', (route) => {
      asked += 1;
      return route.fulfill(json(200, { role: 'tenant_viewer' }));
    });
    await page.goto(PAGE);
    await expect(page.getByTestId('create-tenant-view-only')).toBeVisible();
    await expect(page.getByTestId('create-tenant')).toHaveCount(0);
    expect(asked).toBeGreaterThanOrEqual(1); // development mode runs an effect twice
  });

  test('CD-15: the lookup says Super Administrator and the form opens', async ({ page }) => {
    await page.route('**/admin/v1/auth/me', (route) => route.fulfill(json(200, { role: 'platform_super_admin' })));
    await page.goto(PAGE);
    await expect(page.getByTestId('create-tenant')).toBeVisible();
  });

  test('CD-15: no session at the lookup opens the Session ended page', async ({ page }) => {
    await page.route('**/admin/v1/auth/me', (route) => route.fulfill(json(401, { request_id: 'r1', outcome: 'error', data: null, error: { code: 'UNAUTHORIZED', message: 'x', hint: null } })));
    await page.goto(PAGE);
    await expect(page).toHaveURL(/\/session-ended\?return_to=%2Ftenants%2Fcreatetenant$/);
  });
});
