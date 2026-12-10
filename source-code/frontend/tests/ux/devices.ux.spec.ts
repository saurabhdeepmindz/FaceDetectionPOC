/**
 * @file     tests/ux/devices.ux.spec.ts
 * @module   Device registry
 * @description Look and fit of the Devices page.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-API-10
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-API10-003
 * @subtask  ST-API10-003-FE-11
 * @contract C-API10-03
 */
import { expect, test } from '@playwright/test';

const json = (status: number, body: unknown) => ({ status, contentType: 'application/json', body: JSON.stringify(body) });
const DEV = { id: '0b9f6d0e-3c1e-4f0a-9d0b-1f0a5c2f7a11', name: 'Front desk', type: 'usb_camera', type_name: 'USB camera on a PC', status: 'pending', created_by: 'ab', created_at: '2026-12-09T10:00:00+00:00', paired_at: null, last_seen_at: null, key_id: null, pairing_expires_at: null, rate_limit_per_minute: null };
const TYPES = [{ key: 'usb_camera', name: 'USB camera on a PC', tier: 2, photos: 3, infrared: false, credential: 'device_key' }];

test.describe('UX of the Devices page', () => {
  test('UX-API-10-devices: the add button is primary, row actions are outline buttons, nothing scrolls sideways on a phone', async ({ page }) => {
    // @tc UX-API-10-devices
    await page.setViewportSize({ width: 390, height: 800 });
    await page.route('**/admin/v1/auth/me', (route) => route.fulfill(json(200, { role: 'tenant_admin' })));
    await page.route('**/admin/v1/devices', (route) => route.fulfill(json(200, { items: [DEV], types: TYPES, read_only: false })));
    await page.goto('/devices', { timeout: 20_000 });
    await expect(page.getByTestId('devices-table')).toBeVisible({ timeout: 20_000 });
    await expect(page.getByRole('button', { name: 'Add device' })).toHaveClass(/btn-primary/);
    await expect(page.getByRole('button', { name: 'Rename' })).toHaveClass(/btn-outline/);
    expect(await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth)).toBe(true);
    await page.screenshot({ path: 'tests/screenshots/ux-api-10-devices.png', fullPage: true });
  });
});
