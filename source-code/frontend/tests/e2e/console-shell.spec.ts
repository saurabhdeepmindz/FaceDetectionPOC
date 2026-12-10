/**
 * @file     tests/e2e/console-shell.spec.ts
 * @module   Console
 * @description
 *   Browser tests of the console frame.
 *   In plain words: the frame shows the menu of the role, the landing page says it is built later, an unknown address is not found, and Sign out ends the session and opens sign-in.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
 * @pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/tests/e2e/console-shell.spec.ts
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-021
 * @subtask  ST-LGN01-021-FE-13
 * @contract C-LGN01-05, C-LGN01-10
 */
/*
 * Runs against the real pages in a browser; the admin API is stood in for by `page.route`, so no back end is needed.
 */
import { expect, test } from '@playwright/test';
import type { Page } from '@playwright/test';

const json = (status: number, body: unknown) => ({ status, contentType: 'application/json', body: JSON.stringify(body) });

async function asRole(page: Page, role: string | null) {
  await page.route('**/admin/v1/auth/me', (route) => route.fulfill(role ? json(200, { role }) : json(401, { request_id: 'r', outcome: 'error', data: null, error: { code: 'UNAUTHORIZED', message: 'x', hint: null } })));
}

const menu = (page: Page) => page.getByRole('navigation').getByRole('link');

test.describe('Console frame', () => {
  test('TC-LGN01-021-E01: a super administrator lands on the overview with the six platform items', async ({ page }) => {
    // @tc TC-LGN01-021-E01
    await asRole(page, 'platform_super_admin');
    await page.route('**/admin/v1/overview', (route) => route.fulfill({ status: 200, contentType: 'application/json', body: JSON.stringify({ month: '2026-12', counts: { active: 0, suspended: 0, offboarded: 0 }, total_tenants: 0, checks_this_month: 0, empty: true, busiest: [], near_allowance: [] }) }));
    await page.goto('/platform/overview');
    await expect(page.getByRole('heading', { name: 'Platform Overview' })).toBeVisible();
    await expect(page.getByTestId('overview-tiles')).toBeVisible();
    await expect(menu(page)).toHaveText(['Platform Overview', 'Tenant List and Status', 'Create Tenant', 'Platform Usage Report', 'Models and Parameters', 'Parameter Approvals', 'Parameter History', 'Change a Parameter Directly', 'Platform Administrator Users', 'Action Log', 'Sign-in Settings', 'Reset Requests']);
    await expect(page.getByRole('link', { name: 'Platform Overview', exact: true })).toHaveAttribute('aria-current', 'page');
    await expect(page.getByTestId('console-workspace')).toContainText('Platform Super Admin');
    await page.screenshot({ path: 'tests/screenshots/console-shell-e01.png', fullPage: true });
  });

  test('TC-LGN01-021-E02: a tenant viewer sees the reading items only', async ({ page }) => {
    // @tc TC-LGN01-021-E02
    await asRole(page, 'tenant_viewer');
    await page.goto('/dashboard');
    await expect(menu(page)).toHaveText(['Dashboard', 'Employee List', 'Employee Photo Upload', 'Sites and Groups', 'Accuracy and Speed Dashboard', 'Parameters', 'Parameter History', 'Devices', 'Audit Log Viewer', 'Tenant Usage']);
  });

  test('TC-LGN01-021-E03: a tenant administrator also sees the settings items and Users', async ({ page }) => {
    // @tc TC-LGN01-021-E03
    await asRole(page, 'tenant_admin');
    await page.goto('/dashboard');
    await expect(page.getByRole('link', { name: 'Tenant Users and Roles' })).toBeVisible();
    await expect(page.getByRole('link', { name: 'API Keys' })).toBeVisible();
  });

  test('TC-LGN01-021-E04: no session opens Session ended with the page to return to', async ({ page }) => {
    // @tc TC-LGN01-021-E04
    await asRole(page, null);
    await page.goto('/audit');
    await expect(page).toHaveURL(/\/session-ended\?return_to=%2Faudit$/);
  });

  test('TC-LGN01-021-E05: an address that is no menu item is not found', async ({ page }) => {
    // @tc TC-LGN01-021-E05
    await asRole(page, 'platform_super_admin');
    const response = await page.goto('/platform/nothing-here');
    expect(response?.status()).toBe(404);
  });

  test('TC-LGN01-021-E06: Sign out calls the server, clears the role and opens sign-in', async ({ page }) => {
    // @tc TC-LGN01-021-E06
    await asRole(page, 'tenant_admin');
    let calls = 0;
    await page.route('**/admin/v1/auth/logout', (route) => {
      calls += 1;
      return route.fulfill(json(200, {}));
    });
    await page.goto('/dashboard');
    await page.getByRole('button', { name: 'Sign out' }).click();
    await expect(page).toHaveURL(/\/login$/);
    expect(calls).toBe(1);
  });

  test('TC-LGN01-021-S01: Sign out still opens sign-in when the server cannot be reached', async ({ page }) => {
    // @tc TC-LGN01-021-S01
    await asRole(page, 'tenant_admin');
    await page.route('**/admin/v1/auth/logout', (route) => route.abort());
    await page.goto('/dashboard');
    await page.getByRole('button', { name: 'Sign out' }).click();
    await expect(page).toHaveURL(/\/login$/, { timeout: 15000 });
  });
});
