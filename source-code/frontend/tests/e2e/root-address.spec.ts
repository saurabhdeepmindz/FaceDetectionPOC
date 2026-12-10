/**
 * @file     tests/e2e/root-address.spec.ts
 * @module   Sign-in
 * @description
 *   The plain console address opens the sign-in page.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-015
 * @subtask  ST-LGN01-015-FE-01
 */
import { expect, test } from '@playwright/test';

test('TC-LGN01-015-J40: the plain address opens the sign-in page, not a 404', async ({ page }) => {
  // @tc TC-LGN01-015-J40
  await page.goto('/', { timeout: 20_000 });
  await expect(page).toHaveURL(/\/login/, { timeout: 20_000 });
});
