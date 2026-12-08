/**
 * @file     tests/e2e/tenant-created.spec.ts
 * @module   Tenant administration
 * @description
 *   Browser tests of the result page after a tenant is created (PLT-05, state tenant-created).
 *   In plain words: the result page, back to the tenant list, and Send again (works, fails once then works, nothing sent but the tenant identifier).
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-01
 * @lld-file docs/modules/PLT/lld/EPIC-PLT-01/LLD-EPIC-PLT-01-tenant-onboarding-and-lifecycle-v0.1.md
 * @pseudo-source docs/modules/PLT/lld/EPIC-PLT-01/pseudo-code/tests/e2e/tenant-created.spec.ts
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT01-011
 * @subtask  ST-PLT01-011-FE-04
 * @contract C-PLT01-02, C-PLT01-06
 *
 * Runs against the real console page in a browser; the admin API is stood in for by `page.route`, so no back end is needed.
 */
import { expect, test } from '@playwright/test';
import type { Page } from '@playwright/test';

const PAGE = '/tenants/createtenant';
const CREATED = {
  id: 'a1b2c3d4-0000-4000-8000-000000000008', display_no: 8, name: 'Deccan Auto', short_code: 'DECAUTO', status: 'active', delivery_type: 'cloud_hosted', region: 'ap-south-1',
  primary_contact: 'S. Kulkarni', created_at: '2026-12-07T10:00:00+00:00', limits: { requests_per_minute: 60, monthly_allowance: 300000 }, first_admin: { name: 'S. Kulkarni', email: 's***@deccanauto.example' }, invitation_sent: true,
};
const json = (status: number, body: unknown) => ({ status, contentType: 'application/json', body: JSON.stringify(body) });

async function createWith(page: Page, tenant: object) {
  await page.route('**/admin/v1/tenants', (route) => route.fulfill(json(201, tenant)));
  await page.goto(PAGE);
  await page.getByLabel(/Company name/).fill('Deccan Auto');
  await page.getByLabel(/Short code/).fill('DECAUTO');
  await page.getByLabel(/Primary contact/).fill('S. Kulkarni');
  await page.getByLabel(/First administrator, name/).fill('S. Kulkarni');
  await page.getByLabel(/First administrator, e-mail/).fill('s.kulkarni@deccanauto.example');
  await page.getByRole('button', { name: 'Create tenant' }).click();
  await expect(page.getByTestId('tenant-created')).toBeVisible();
}

test.describe('Tenant created', () => {
  test('TC-PLT01-011-J01: the result page says what was created, where the invitation went, and the next steps', async ({ page }) => {
    // @tc TC-PLT01-011-J01
    await createWith(page, CREATED);
    const box = page.getByTestId('tenant-created-box');
    await expect(box).toContainText('Tenant created');
    await expect(box).toContainText('TEN-008 (Deccan Auto, code DECAUTO)');
    await expect(box).toContainText('An invitation was sent to s***@deccanauto.example; it is valid for 7 days.');
    await expect(page.getByRole('heading', { name: 'Next steps' })).toBeVisible();
    await expect(page.locator('.tl .dot')).toHaveCount(3);
    await expect(page.getByText('Cloud-hosted \u00b7 India (Mumbai)')).toBeVisible();
    await expect(page.getByTestId('invitation-not-sent')).toHaveCount(0);
    await page.screenshot({ path: 'tests/screenshots/tenant-created-j01.png', fullPage: true });
  });

  test('TC-PLT01-011-E01: Back to Tenant List opens the tenant list address', async ({ page }) => {
    // @tc TC-PLT01-011-E01
    await page.route('**/platform/tenants', (route) => route.fulfill({ status: 200, contentType: 'text/html', body: '<html><body><h1>Tenant list stand-in</h1></body></html>' }));
    await createWith(page, CREATED);
    await page.getByRole('button', { name: 'Back to Tenant List' }).click();
    await expect(page).toHaveURL(/\/platform\/tenants$/);
  });

  test('TC-PLT01-011-J02: Send again fails once, says so, and works the second time; only the tenant identifier is sent', async ({ page }) => {
    // @tc TC-PLT01-011-J02
    const seen: { url: string; body: string | null }[] = [];
    let answers = [json(503, { request_id: 'r', outcome: 'error', data: null, error: { code: 'SERVICE_UNAVAILABLE', message: 'x', hint: null } }), json(200, { invitation_sent: true })];
    await page.route('**/admin/v1/tenants/*/invitation/resend', (route) => {
      seen.push({ url: route.request().url(), body: route.request().postData() });
      return route.fulfill(answers.shift() ?? json(500, {}));
    });
    await createWith(page, { ...CREATED, invitation_sent: false });
    await expect(page.getByTestId('invitation-not-sent')).toContainText('Invitation not sent');
    await page.getByRole('button', { name: 'Send again' }).click();
    await expect(page.getByTestId('resend-note')).toHaveText('The invitation could not be sent. Try again later.');
    await expect(page.getByRole('button', { name: 'Send again' })).toBeEnabled();
    await page.getByRole('button', { name: 'Send again' }).click();
    await expect(page.getByTestId('resend-note')).toHaveText('The invitation was sent again.');
    await expect(page.getByTestId('invitation-not-sent')).toHaveCount(0);
    expect(seen).toHaveLength(2);
    expect(seen[0].url).toMatch(/\/admin\/v1\/tenants\/a1b2c3d4-0000-4000-8000-000000000008\/invitation\/resend$/);
    expect(seen.every((s) => s.body === null)).toBe(true);
    answers = [];
  });

  test('TC-PLT01-011-E02: a second click while the first request runs sends only one', async ({ page }) => {
    // @tc TC-PLT01-011-E02
    let calls = 0;
    await page.route('**/admin/v1/tenants/*/invitation/resend', async (route) => {
      calls += 1;
      await new Promise((r) => setTimeout(r, 600));
      await route.fulfill(json(200, { invitation_sent: true }));
    });
    await createWith(page, { ...CREATED, invitation_sent: false });
    const button = page.getByRole('button', { name: 'Send again' });
    await button.click();
    await expect(button).toBeDisabled();
    await button.click({ force: true, timeout: 500 }).catch(() => undefined);
    await expect(page.getByTestId('resend-note')).toHaveText('The invitation was sent again.');
    expect(calls).toBe(1);
  });

  test('TC-PLT01-011-S01: hostile names on the result page are shown as text', async ({ page }) => {
    // @tc TC-PLT01-011-S01
    const hostile = '<img src=x onerror="window.__hit=1">';
    await createWith(page, { ...CREATED, name: hostile, first_admin: { name: hostile, email: '<b>x</b>@y.example' } });
    await expect(page.getByTestId('tenant-created-box')).toContainText(hostile);
    await expect(page.locator('[data-testid="tenant-created"] img')).toHaveCount(0);
    expect(await page.evaluate(() => (window as unknown as { __hit?: number }).__hit)).toBeUndefined();
  });
});
