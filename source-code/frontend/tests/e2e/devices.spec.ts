/**
 * @file     tests/e2e/devices.spec.ts
 * @module   Device registry
 * @description Browser tests of the Devices page with the server's answers faked.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-API-10
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-API10-003, US-API10-005
 * @subtask  ST-API10-003-FE-10
 * @contract C-API10-03
 */
import { expect, test } from '@playwright/test';
import type { Page } from '@playwright/test';

const json = (status: number, body: unknown) => ({ status, contentType: 'application/json', body: JSON.stringify(body) });
const asRole = (page: Page, role: string) => page.route('**/admin/v1/auth/me', (route) => route.fulfill(json(200, { role })));
const ID = '0b9f6d0e-3c1e-4f0a-9d0b-1f0a5c2f7a11';
const DEV = { id: ID, name: 'Front desk', type: 'usb_camera', type_name: 'USB camera on a PC', status: 'pending', created_by: 'ab', created_at: '2026-12-09T10:00:00+00:00', paired_at: null, last_seen_at: null, key_id: null, pairing_expires_at: null, rate_limit_per_minute: null };
const TYPES = [{ key: 'usb_camera', name: 'USB camera on a PC', tier: 2, photos: 3, infrared: false, credential: 'device_key' }];
const URLS = { timeout: 20_000 };

test.describe('Devices', () => {
  test('TC-API10-003-J30: an administrator adds a device, sees the code once and revokes it', async ({ page }) => {
    // @tc TC-API10-003-J30
    await asRole(page, 'tenant_admin');
    let items: unknown[] = [];
    await page.route('**/admin/v1/devices', (route) => {
      if (route.request().method() === 'POST') {
        items = [DEV];
        return route.fulfill(json(201, { ...DEV, pairing_code: 'ABCD-2345', pairing_expires_at: '2026-12-09T10:15:00+00:00' }));
      }
      return route.fulfill(json(200, { items, types: TYPES, read_only: false }));
    });
    await page.route(`**/admin/v1/devices/${ID}/revoke`, (route) => {
      items = [{ ...DEV, status: 'revoked' }];
      return route.fulfill(json(200, items[0]));
    });
    await page.goto('/devices', { timeout: URLS.timeout });
    await expect(page.getByRole('heading', { name: 'Devices', level: 1 })).toBeVisible(URLS);
    await expect(page.getByTestId('devices-empty')).toBeVisible(URLS);
    await page.getByLabel(/Device name/).fill('Front desk');
    await page.getByRole('button', { name: 'Add device' }).click();
    await expect(page.getByTestId('devices-code')).toHaveText('ABCD-2345', URLS);
    await expect(page.getByTestId('devices-row')).toContainText('Waiting to be paired', URLS);
    await page.screenshot({ path: 'tests/screenshots/devices-j30.png', fullPage: true });
    await page.getByRole('button', { name: 'I have noted the code' }).click();
    await expect(page.getByTestId('devices-code')).toHaveCount(0);
    await page.getByRole('button', { name: 'Revoke' }).click();
    await page.getByRole('button', { name: 'Yes, revoke' }).click();
    await expect(page.getByTestId('devices-row')).toContainText('Revoked', URLS);
  });

  test('TC-API10-003-J31: a viewer reads the list; the menu shows Devices', async ({ page }) => {
    // @tc TC-API10-003-J31
    await asRole(page, 'tenant_viewer');
    await page.route('**/admin/v1/devices', (route) => route.fulfill(json(200, { items: [DEV], types: TYPES, read_only: true })));
    await page.goto('/devices', { timeout: URLS.timeout });
    await expect(page.getByTestId('devices-readonly')).toBeVisible(URLS);
    await expect(page.getByRole('button', { name: 'Add device' })).toHaveCount(0);
    await expect(page.getByRole('navigation').getByRole('link', { name: 'Devices' })).toBeVisible();
  });

  test('TC-API10-003-J32: a 401 opens the Session ended page with this page to return to', async ({ page }) => {
    // @tc TC-API10-003-J32
    await asRole(page, 'tenant_admin');
    await page.route('**/admin/v1/devices', (route) => route.fulfill(json(401, {})));
    await page.goto('/devices', { timeout: URLS.timeout });
    await expect(page).toHaveURL(/session-ended\?return_to=%2Fdevices/, URLS);
  });

  test('TC-API10-008-J30: an administrator gives a device its own limit and takes it away again', async ({ page }) => {
    // @tc TC-API10-008-J30
    await asRole(page, 'tenant_admin');
    let device: Record<string, unknown> = { ...DEV, status: 'active' };
    await page.route('**/admin/v1/devices', (route) => route.fulfill(json(200, { items: [device], types: TYPES, read_only: false })));
    const sent: unknown[] = [];
    await page.route(`**/admin/v1/devices/${ID}/limit`, (route) => {
      const body = route.request().postDataJSON() as { limit: number | null };
      sent.push(body.limit);
      device = { ...device, rate_limit_per_minute: body.limit };
      return route.fulfill(json(200, device));
    });
    await page.goto('/devices', { timeout: URLS.timeout });
    await expect(page.getByTestId('devices-limit')).toHaveText('Same as the account', URLS);
    await page.getByRole('button', { name: 'Limit' }).click();
    await page.getByTestId('devices-limit-input').fill('45');
    await page.getByRole('button', { name: 'Save' }).click();
    await expect(page.getByTestId('devices-limit')).toHaveText('45 a minute', URLS);
    await page.screenshot({ path: 'tests/screenshots/devices-limit-j30.png', fullPage: true });
    await page.getByRole('button', { name: 'Limit' }).click();
    await page.getByRole('button', { name: 'Use the account limit' }).click();
    await expect(page.getByTestId('devices-limit')).toHaveText('Same as the account', URLS);
    expect(sent).toEqual([45, null]);
  });
});
