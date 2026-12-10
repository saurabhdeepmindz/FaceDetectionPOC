/**
 * @file     tests/e2e/users.spec.ts
 * @module   Users
 * @description
 *   Browser tests of the user list pages (tenant and platform).
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-003
 * @subtask  ST-LGN01-003-FE-07
 *
 * Runs against the real console page in a browser; the admin API is stood in for by `page.route`, so no back end is needed.
 */
import { expect, test } from '@playwright/test';
import type { Page } from '@playwright/test';

const json = (status: number, body: unknown) => ({ status, contentType: 'application/json', body: JSON.stringify(body) });
const asRole = (page: Page, role: string) => page.route('**/admin/v1/auth/me', (route) => route.fulfill(json(200, { role })));
const ID = '11111111-1111-4111-8111-111111111111';
const row = (over: Record<string, unknown> = {}) => ({ id: ID, username: 'viewer@abc.example', role: 'tenant_viewer', status: 'active', locked: true, tenant_id: 'x', ...over });

const err = (status: number, code: string) => json(status, { request_id: 'r', outcome: 'error', data: null, error: { code, message: 'x', hint: null } });

test.describe('User lists', () => {
  test('TC-LGN01-003-J40: a tenant administrator sees the viewers and unlocks a locked one', async ({ page }) => {
    // @tc TC-LGN01-003-J40
    await asRole(page, 'tenant_admin');
    await page.route('**/admin/v1/users', (route) => route.fulfill(json(200, { items: [row(), row({ id: '22222222-2222-4222-8222-222222222222', username: 'other@abc.example', locked: false })] })));
    const seen: string[] = [];
    await page.route(`**/admin/v1/users/${ID}/unlock`, (route) => {
      seen.push(route.request().headers()['x-fdapi-console']);
      return route.fulfill(json(200, { unlocked: true }));
    });
    await page.goto('/users');
    await expect(page.getByRole('heading', { name: 'Tenant Users and Roles', level: 1 })).toBeVisible();
    await expect(page.getByTestId('roles-note')).toContainText('Administrator changes settings. Viewer reads Dashboard, Usage, Audit log and Accuracy and speed, and changes nothing');
    await expect(page.getByTestId('user-row')).toHaveCount(2);
    await expect(page.getByRole('button', { name: 'Unlock' })).toHaveCount(1);
    await page.screenshot({ path: 'tests/screenshots/users-j40-list.png' });
    await page.getByRole('button', { name: 'Unlock' }).click();
    await expect(page.getByTestId('unlock-unlocked')).toBeVisible();
    await expect(page.getByRole('button', { name: 'Unlock' })).toHaveCount(0);
    expect(seen).toEqual(['1']);
    await page.screenshot({ path: 'tests/screenshots/users-j40-unlocked.png' });
  });

  test('TC-LGN01-003-J41: a super administrator opens the platform list under its own title', async ({ page }) => {
    // @tc TC-LGN01-003-J41
    await asRole(page, 'platform_super_admin');
    await page.route('**/admin/v1/users', (route) => route.fulfill(json(200, { items: [row({ role: 'tenant_admin', username: 'boss@abc.example' })] })));
    await page.goto('/platform/administrators');
    await expect(page.getByRole('heading', { name: 'Platform Administrator Users', level: 1 })).toBeVisible();
    await expect(page.getByTestId('user-row')).toContainText('Tenant Administrator');
  });

  test('TC-LGN01-003-E40: a refused unlock shows its own note and the mark stays', async ({ page }) => {
    // @tc TC-LGN01-003-E40
    await asRole(page, 'tenant_admin');
    await page.route('**/admin/v1/users', (route) => route.fulfill(json(200, { items: [row()] })));
    await page.route(`**/admin/v1/users/${ID}/unlock`, (route) => route.fulfill(err(403, 'FORBIDDEN_UNLOCK')));
    await page.goto('/users');
    await page.getByRole('button', { name: 'Unlock' }).click();
    await expect(page.getByTestId('unlock-forbidden')).toBeVisible();
    await expect(page.getByText('Locked', { exact: true })).toBeVisible();
  });

  test('TC-LGN01-003-E41: an empty list shows the empty card and a 401 opens Session ended with this page to return to', async ({ page }) => {
    // @tc TC-LGN01-003-E41
    await asRole(page, 'tenant_admin');
    await page.route('**/admin/v1/users', (route) => route.fulfill(json(200, { items: [] })));
    await page.goto('/users');
    await expect(page.getByTestId('empty')).toBeVisible();
    await page.screenshot({ path: 'tests/screenshots/users-e41-empty.png' });
    await page.unroute('**/admin/v1/users');
    await page.route('**/admin/v1/users', (route) => route.fulfill(err(401, 'UNAUTHORIZED')));
    await page.goto('/users');
    await expect(page).toHaveURL(/session-ended\?return_to=%2Fusers/);
  });

  test('TC-LGN01-004-J42: an administrator disables a person and then enables them again', async ({ page }) => {
    // @tc TC-LGN01-004-J42
    await asRole(page, 'tenant_admin');
    await page.route('**/admin/v1/users', (route) => route.fulfill(json(200, { items: [row({ locked: false })] })));
    const seen: string[] = [];
    await page.route(`**/admin/v1/users/${ID}/disable`, (route) => {
      seen.push(`disable:${route.request().headers()['x-fdapi-console']}`);
      return route.fulfill(json(200, { status: 'disabled' }));
    });
    await page.route(`**/admin/v1/users/${ID}/enable`, (route) => {
      seen.push(`enable:${route.request().headers()['x-fdapi-console']}`);
      return route.fulfill(json(200, { status: 'active' }));
    });
    await page.goto('/users');
    await page.getByRole('button', { name: 'Disable' }).click();
    await expect(page.getByTestId('change-disabled')).toBeVisible();
    await expect(page.getByText('Disabled', { exact: true })).toBeVisible();
    await page.screenshot({ path: 'tests/screenshots/users-j42-disabled.png' });
    await page.getByRole('button', { name: 'Enable' }).click();
    await expect(page.getByTestId('change-enabled')).toBeVisible();
    await expect(page.getByRole('button', { name: 'Disable' })).toBeVisible();
    expect(seen).toEqual(['disable:1', 'enable:1']);
    await page.screenshot({ path: 'tests/screenshots/users-j42-enabled.png' });
  });

  test('TC-LGN01-004-E42: a refused disable shows its own note and the state stays', async ({ page }) => {
    // @tc TC-LGN01-004-E42
    await asRole(page, 'tenant_admin');
    await page.route('**/admin/v1/users', (route) => route.fulfill(json(200, { items: [row({ locked: false })] })));
    await page.route(`**/admin/v1/users/${ID}/disable`, (route) => route.fulfill(err(403, 'FORBIDDEN_UNLOCK')));
    await page.goto('/users');
    await page.getByRole('button', { name: 'Disable' }).click();
    await expect(page.getByTestId('change-forbidden')).toBeVisible();
    await expect(page.getByText('Active', { exact: true })).toBeVisible();
  });

  test('TC-TEN09-002-J43: a tenant administrator invites a viewer and the new person shows as Invited', async ({ page }) => {
    // @tc TC-TEN09-002-J43
    await asRole(page, 'tenant_admin');
    const NEW = '33333333-3333-4333-8333-333333333333';
    await page.route('**/admin/v1/users', (route) => {
      if (route.request().method() === 'POST') {
        const sent = route.request().postDataJSON();
        expect(sent).toEqual({ username: 'new.person@abc.example', role: 'tenant_viewer' });
        expect(route.request().headers()['x-fdapi-console']).toBe('1');
        return route.fulfill(json(201, { id: NEW, username: 'new.person@abc.example', role: 'tenant_viewer', status: 'invited' }));
      }
      return route.fulfill(json(200, { items: [row({ locked: false })] }));
    });
    await page.goto('/users');
    await expect(page.getByTestId('invite-form')).toBeVisible();
    await page.getByLabel('E-mail address').fill('new.person@abc.example');
    await page.screenshot({ path: 'tests/screenshots/users-j43-invite-form.png' });
    await page.getByRole('button', { name: 'Send invitation' }).click();
    await expect(page.getByTestId('invite-invited')).toContainText('new.person@abc.example');
    await expect(page.getByTestId('user-row')).toHaveCount(2);
    await expect(page.getByText('Invited', { exact: true })).toBeVisible();
    await page.screenshot({ path: 'tests/screenshots/users-j43-invited.png' });
  });

  test('TC-TEN09-002-E43: an address already in use shows its own note and adds nobody', async ({ page }) => {
    // @tc TC-TEN09-002-E43
    await asRole(page, 'tenant_admin');
    await page.route('**/admin/v1/users', (route) => (route.request().method() === 'POST' ? route.fulfill(err(409, 'CONFLICT')) : route.fulfill(json(200, { items: [row({ locked: false })] }))));
    await page.goto('/users');
    await page.getByLabel('E-mail address').fill('viewer@abc.example');
    await page.getByRole('button', { name: 'Send invitation' }).click();
    await expect(page.getByTestId('invite-conflict')).toBeVisible();
    await expect(page.getByTestId('user-row')).toHaveCount(1);
  });

  test('TC-PLT04-005-J44: a super administrator changes a role from the row and the note says so', async ({ page }) => {
    // @tc TC-PLT04-005-J44
    await asRole(page, 'platform_super_admin');
    await page.route('**/admin/v1/users', (route) => route.fulfill(json(200, { items: [row({ role: 'platform_support', username: 'help@dm.example', locked: false, tenant_id: null })] })));
    const seen: unknown[] = [];
    await page.route(`**/admin/v1/users/${ID}/role`, (route) => {
      seen.push(route.request().postDataJSON());
      return route.fulfill(json(200, { role: 'platform_super_admin' }));
    });
    await page.goto('/platform/administrators');
    await page.getByLabel('Role of help@dm.example').selectOption('platform_super_admin');
    await expect(page.getByTestId('change-role_changed')).toBeVisible();
    await expect(page.getByLabel('Role of help@dm.example')).toHaveValue('platform_super_admin');
    expect(seen).toEqual([{ role: 'platform_super_admin' }]);
    await page.screenshot({ path: 'tests/screenshots/users-j44-role.png' });
  });

  test('TC-TEN09-003-J45: an invited person can be sent the invitation again and then have it cancelled', async ({ page }) => {
    // @tc TC-TEN09-003-J45
    await asRole(page, 'tenant_admin');
    await page.route('**/admin/v1/users', (route) => route.fulfill(json(200, { items: [row({ locked: false, status: 'invited' })] })));
    const seen: string[] = [];
    await page.route(`**/admin/v1/users/${ID}/invitation/resend`, (route) => {
      seen.push(`resend:${route.request().headers()['x-fdapi-console']}`);
      return route.fulfill(json(200, { sent: true }));
    });
    await page.route(`**/admin/v1/users/${ID}/invitation/cancel`, (route) => {
      seen.push(`cancel:${route.request().headers()['x-fdapi-console']}`);
      return route.fulfill(json(200, { cancelled: true }));
    });
    await page.goto('/users');
    await expect(page.getByText('Invited', { exact: true })).toBeVisible();
    await expect(page.getByRole('button', { name: 'Disable' })).toHaveCount(0);
    await page.screenshot({ path: 'tests/screenshots/users-j45-invited.png' });
    await page.getByRole('button', { name: 'Send again' }).click();
    await expect(page.getByTestId('change-sent')).toBeVisible();
    await page.getByRole('button', { name: 'Cancel invitation' }).click();
    await expect(page.getByTestId('change-cancelled')).toBeVisible();
    await expect(page.getByText('Cancelled', { exact: true })).toBeVisible();
    await expect(page.getByRole('button', { name: 'Send again' })).toHaveCount(0);
    expect(seen).toEqual(['resend:1', 'cancel:1']);
    await page.screenshot({ path: 'tests/screenshots/users-j45-cancelled.png' });
  });

  test('TC-TEN09-003-E45: a mail that does not go and a person who has signed in each show their own note', async ({ page }) => {
    // @tc TC-TEN09-003-E45
    await asRole(page, 'tenant_admin');
    await page.route('**/admin/v1/users', (route) => route.fulfill(json(200, { items: [row({ locked: false, status: 'invited' })] })));
    await page.route(`**/admin/v1/users/${ID}/invitation/resend`, (route) => route.fulfill(err(503, 'SERVICE_UNAVAILABLE')));
    await page.route(`**/admin/v1/users/${ID}/invitation/cancel`, (route) => route.fulfill(err(409, 'CONFLICT')));
    await page.goto('/users');
    await page.getByRole('button', { name: 'Send again' }).click();
    await expect(page.getByTestId('change-mail_failed')).toBeVisible();
    await page.getByRole('button', { name: 'Cancel invitation' }).click();
    await expect(page.getByTestId('change-conflict')).toBeVisible();
    await expect(page.getByText('Invited', { exact: true })).toBeVisible();
  });
});

