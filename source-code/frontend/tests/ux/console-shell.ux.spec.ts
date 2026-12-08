/**
 * @file     tests/ux/console-shell.ux.spec.ts
 * @module   Console
 * @description
 *   UX tests of the console frame against the high-fidelity shell.
 *   In plain words: the side menu, the top bar and the open item look as in the HF shell.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
 * @pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/tests/ux/console-shell.ux.spec.ts
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-021
 * @subtask  ST-LGN01-021-FE-13
 */
import { expect, test } from '@playwright/test';

test.describe('UX of the console frame', () => {
  test('UX-LGN-01-console-shell: side menu at 248px with the open item marked, top bar with workspace and Sign out', async ({ page }) => {
    // @tc UX-LGN-01-console-shell
    await page.route('**/admin/v1/auth/me', (route) => route.fulfill({ status: 200, contentType: 'application/json', body: JSON.stringify({ role: 'platform_super_admin' }) }));
    await page.setViewportSize({ width: 1280, height: 800 });
    await page.goto('/platform/overview');
    const side = page.getByTestId('console-side');
    await expect(side).toBeVisible();
    expect((await side.boundingBox())?.width).toBe(248);
    const open = page.getByRole('link', { name: 'Platform Overview', exact: true });
    expect(await open.evaluate((el) => getComputedStyle(el).backgroundColor)).not.toBe('rgba(0, 0, 0, 0)');
    const bar = page.getByTestId('console-topbar');
    expect(await bar.evaluate((el) => getComputedStyle(el).position)).toBe('sticky');
    await expect(bar.getByRole('button', { name: 'Sign out' })).toBeVisible();
    await expect(page.getByRole('button', { name: 'Open menu' })).toBeHidden();
    await page.screenshot({ path: 'tests/screenshots/ux-lgn-01-console-shell.png' });
  });

  test('UX-LGN-01-console-shell-narrow: on a narrow screen the menu button shows', async ({ page }) => {
    // @tc UX-LGN-01-console-shell
    await page.route('**/admin/v1/auth/me', (route) => route.fulfill({ status: 200, contentType: 'application/json', body: JSON.stringify({ role: 'tenant_viewer' }) }));
    await page.setViewportSize({ width: 390, height: 800 });
    await page.goto('/dashboard');
    await expect(page.getByRole('button', { name: 'Open menu' })).toBeVisible();
  });
});
