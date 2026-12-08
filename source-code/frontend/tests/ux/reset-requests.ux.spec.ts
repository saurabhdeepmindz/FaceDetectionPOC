/**
 * @file     tests/ux/reset-requests.ux.spec.ts
 * @module   Approvals
 * @description
 *   UX checks of the Reset Requests page.
 *   In plain words: the table has six columns and Approve is a primary button.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-011
 * @subtask  ST-LGN01-011-FE-10
 *
 * Runs against the real console page in a browser; the admin API is stood in for by `page.route`, so no back end is needed.
 */
import { expect, test } from '@playwright/test';
import type { Page } from '@playwright/test';

const json = (status: number, body: unknown) => ({ status, contentType: 'application/json', body: JSON.stringify(body) });
const asRole = (page: Page, role: string) => page.route('**/admin/v1/auth/me', (route) => route.fulfill(json(200, { role })));

test.describe('UX of the reset requests', () => {
  test('UX-LGN-01-reset-requests: six columns and a primary Approve button', async ({ page }) => {
    // @tc UX-LGN-01-reset-requests
    await asRole(page, 'tenant_admin');
    await page.route('**/admin/v1/auth/reset-requests', (route) =>
      route.fulfill(json(200, { items: [{ id: '11111111-1111-4111-8111-111111111111', username: 'v@abc.example', role: 'tenant_viewer', kind: 'both', requested_at: '2026-12-08T09:00:00+00:00', expires_at: '2026-12-15T09:00:00+00:00', locked: true }] })),
    );
    await page.goto('/reset-requests');
    await expect(page.locator('th')).toHaveCount(6);
    await expect(page.getByText('Locked')).toBeVisible();
    const button = page.getByRole('button', { name: 'Approve' });
    expect(await button.evaluate((el) => getComputedStyle(el).backgroundColor)).toBe('rgb(0, 100, 107)');
    await page.screenshot({ path: 'tests/screenshots/ux-lgn-01-reset-requests.png' });
  });
});
