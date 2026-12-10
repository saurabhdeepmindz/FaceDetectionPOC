/**
 * @file     tests/ux/policy.ux.spec.ts
 * @module   Match policy
 * @description
 *   Layout checks of the Match Strictness and Policy page.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-06
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN06-005, US-TEN06-007, US-TEN06-008
 * @subtask  ST-TEN06-005-FE-08
 * @contract C-TEN06-01, C-TEN06-02
 *
 * Runs against the real console page in a browser; the admin API is stood in for by `page.route`, so no back end is needed.
 */
import { expect, test } from '@playwright/test';

const json = (status: number, body: unknown) => ({ status, contentType: 'application/json', body: JSON.stringify(body) });
const RANGES = { match_threshold: { min: 0.3, max: 0.6 }, min_face_px: { min: 40, max: 300 }, max_head_angle_deg: { min: 5, max: 45 }, liveness_threshold: { min: 0.5, max: 0.95 } };
const DEFAULTS = { match_threshold: 0.42, min_face_px: 80, max_head_angle_deg: 25, liveness_threshold: 0.85 };

test.describe('UX of the policy page', () => {
  test('UX-TEN-06-policy: four cards stacked in order, a primary Ask for approval and an outline Cancel, nothing scrolls sideways', async ({ page }) => {
    // @tc UX-TEN-06-policy
    await page.route('**/admin/v1/auth/me', (route) => route.fulfill(json(200, { role: 'tenant_admin' })));
    await page.route('**/admin/v1/policy', (route) => route.fulfill(json(200, { policy: DEFAULTS, defaults: DEFAULTS, ranges: RANGES, is_default: true, last_change: null })));
    await page.goto('/policy', { timeout: 20_000 });
    const cards = page.locator('[data-testid^="policy-field-"]');
    await expect(cards).toHaveCount(4, { timeout: 20_000 });
    const boxes = await cards.evaluateAll((els) => els.map((e) => e.getBoundingClientRect().top));
    expect([...boxes].sort((a, b) => a - b)).toEqual(boxes);
    await expect(page.getByRole('button', { name: 'Ask for approval' })).toHaveClass(/btn-primary/);
    await expect(page.getByRole('button', { name: 'Cancel' })).toHaveClass(/btn-outline/);
    expect(await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth)).toBe(true);
    await page.screenshot({ path: 'tests/screenshots/ux-ten-06-policy.png', fullPage: true });
  });
});
