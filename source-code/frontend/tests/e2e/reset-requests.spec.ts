/**
 * @file     tests/e2e/reset-requests.spec.ts
 * @module   Approvals
 * @description
 *   Browser tests of the Reset Requests screen.
 *   In plain words: the open requests, Approve with a key, an already decided request, the empty card and a ended session.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-011
 * @subtask  ST-LGN01-011-FE-09
 *
 * Runs against the real console page in a browser; the admin API is stood in for by `page.route`, so no back end is needed.
 */
import { expect, test } from '@playwright/test';
import type { Page } from '@playwright/test';

const json = (status: number, body: unknown) => ({ status, contentType: 'application/json', body: JSON.stringify(body) });
const asRole = (page: Page, role: string) => page.route('**/admin/v1/auth/me', (route) => route.fulfill(json(200, { role })));

const PAGE = '/reset-requests';
const ID = '11111111-1111-4111-8111-111111111111';
const ITEM = { id: ID, username: 'viewer@abc.example', role: 'tenant_viewer', kind: 'password', requested_at: '2026-12-08T09:00:00+00:00', expires_at: '2026-12-15T09:00:00+00:00', locked: false };
const err = (status: number, code: string) => json(status, { request_id: 'r', outcome: 'error', data: null, error: { code, message: 'x', hint: null } });

test.describe('Reset Requests', () => {
  test('TC-LGN01-011-J20: the list shows the request and Approve sends one call with a key', async ({ page }) => {
    // @tc TC-LGN01-011-J20
    await asRole(page, 'tenant_admin');
    await page.route('**/admin/v1/auth/reset-requests', (route) => route.fulfill(json(200, { items: [ITEM] })));
    const seen: { key?: string; console?: string }[] = [];
    await page.route(`**/admin/v1/auth/reset-requests/${ID}/approve`, (route) => {
      const h = route.request().headers();
      seen.push({ key: h['idempotency-key'], console: h['x-fdapi-console'] });
      return route.fulfill(json(200, { approved: true }));
    });
    await page.goto(PAGE);
    await expect(page.getByRole('heading', { name: 'Reset Requests', level: 1 })).toBeVisible();
    await expect(page.getByTestId('request-row')).toContainText('viewer@abc.example');
    await page.screenshot({ path: 'tests/screenshots/reset-requests-j20-list.png' });
    await page.getByRole('button', { name: 'Approve' }).click();
    await expect(page.getByTestId('row-approved')).toBeVisible();
    expect(seen).toHaveLength(1);
    expect(seen[0].key).toMatch(/^approve-/);
    expect(seen[0].console).toBe('1');
    await page.screenshot({ path: 'tests/screenshots/reset-requests-j20-approved.png' });
  });

  test('TC-LGN01-011-E20: an already decided request and a refused approval show their own note', async ({ page }) => {
    // @tc TC-LGN01-011-E20
    await asRole(page, 'platform_super_admin');
    await page.route('**/admin/v1/auth/reset-requests', (route) => route.fulfill(json(200, { items: [ITEM] })));
    await page.route(`**/admin/v1/auth/reset-requests/${ID}/approve`, (route) => route.fulfill(err(409, 'CONFLICT')));
    await page.goto(PAGE);
    await page.getByRole('button', { name: 'Approve' }).click();
    await expect(page.getByTestId('row-already_decided')).toBeVisible();
  });

  test('TC-LGN01-011-E21: an empty list shows the empty card', async ({ page }) => {
    // @tc TC-LGN01-011-E21
    await asRole(page, 'tenant_admin');
    await page.route('**/admin/v1/auth/reset-requests', (route) => route.fulfill(json(200, { items: [] })));
    await page.goto(PAGE);
    await expect(page.getByTestId('empty')).toBeVisible();
    await page.screenshot({ path: 'tests/screenshots/reset-requests-e21-empty.png' });
  });

  test('TC-LGN01-011-E22: a 401 on the list opens the Session ended page with this page to return to', async ({ page }) => {
    // @tc TC-LGN01-011-E22
    await asRole(page, 'tenant_admin');
    await page.route('**/admin/v1/auth/reset-requests', (route) => route.fulfill(err(401, 'UNAUTHORIZED')));
    await page.goto(PAGE);
    await expect(page).toHaveURL(/session-ended\?return_to=%2Freset-requests/);
  });

  test('TC-LGN01-003-J30: a locked person has Unlock; it posts once, the mark goes and Approve stays', async ({ page }) => {
    // @tc TC-LGN01-003-J30
    await asRole(page, 'tenant_admin');
    await page.route('**/admin/v1/auth/reset-requests', (route) => route.fulfill(json(200, { items: [{ ...ITEM, locked: true }] })));
    const seen: string[] = [];
    await page.route(`**/admin/v1/auth/reset-requests/${ID}/unlock`, (route) => {
      seen.push(route.request().headers()['x-fdapi-console']);
      return route.fulfill(json(200, { unlocked: true }));
    });
    await page.goto(PAGE);
    await expect(page.getByText('Locked')).toBeVisible();
    await page.screenshot({ path: 'tests/screenshots/reset-requests-j30-locked.png' });
    await page.getByRole('button', { name: 'Unlock' }).click();
    await expect(page.getByTestId('unlock-unlocked')).toBeVisible();
    await expect(page.getByText('Locked', { exact: true })).toHaveCount(0);
    await expect(page.getByRole('button', { name: 'Approve' })).toBeVisible();
    expect(seen).toEqual(['1']);
    await page.screenshot({ path: 'tests/screenshots/reset-requests-j30-unlocked.png' });
  });

  test('TC-LGN01-003-E30: a refused unlock shows its own note and the mark stays', async ({ page }) => {
    // @tc TC-LGN01-003-E30
    await asRole(page, 'tenant_admin');
    await page.route('**/admin/v1/auth/reset-requests', (route) => route.fulfill(json(200, { items: [{ ...ITEM, locked: true }] })));
    await page.route(`**/admin/v1/auth/reset-requests/${ID}/unlock`, (route) => route.fulfill(err(403, 'FORBIDDEN')));
    await page.goto(PAGE);
    await page.getByRole('button', { name: 'Unlock' }).click();
    await expect(page.getByTestId('unlock-forbidden')).toBeVisible();
    await expect(page.getByText('Locked', { exact: true })).toBeVisible();
  });
});
