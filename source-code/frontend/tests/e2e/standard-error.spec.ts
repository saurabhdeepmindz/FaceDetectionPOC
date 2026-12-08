/**
 * @file     tests/e2e/standard-error.spec.ts
 * @module   Security test set
 * @description
 *   Playwright contract check: an API failure shows only the standard message through the screen client.
 *   In plain words: when the server answers a call with a failure, the screen shows the fixed standard
 *   message and never the stack, SQL, file path or library name, even if a faulty answer carried them.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-SEC-01
 * @lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
 * @pseudo-source none (the card has no pseudo-code; built from the sub-task page)
 * @lld-synced v0.1
 * @status   elaborated
 * @story    US-SEC01-028
 * @subtask  ST-SEC01-028-IN-05
 * @contract C-SEC01-01
 *
 * Runs with Playwright against the running console (E2E_BASE_URL, default http://localhost:3000).
 * E2E_SCREEN_PATH is the address of a screen that calls the API on load (taken from src/constants/addressMap.ts
 * by the pipeline); the API address pattern is E2E_API_PATTERN (default any path holding /v1/).
 * Not yet run: the frontend package and the screen client are not built in this sprint.
 */
import { expect, test, type Page } from '@playwright/test';

const SCREEN_PATH = process.env.E2E_SCREEN_PATH ?? '/';
const API_PATTERN = process.env.E2E_API_PATTERN ?? '**/v1/**';
const STANDARD_MESSAGE = 'The service is temporarily unavailable. Try again later.';

// Anything here on a screen is a leak (same list as the back end contract test).
const LEAKS: RegExp[] = [
  /Traceback|\bline \d+, in\b|at \S+ \(.+:\d+:\d+\)/,
  /\b(select|insert into|delete from)\b[^.]{0,80}\b(from|values|where)\b/i,
  /[A-Za-z]:\|\/(usr|app|home|var|srv)\/|\.py\b|site-packages/,
  /sqlalchemy|asyncpg|psycopg|pydantic|starlette|fastapi|uvicorn/i,
  /internal-host|postgres:\/\/|redis:\/\//i,
];

// A faulty server answer: the standard parts plus extra fields that must never be shown.
const leakyBody = {
  request_id: 'req-synthetic-1',
  outcome: 'error',
  data: null,
  error: { code: 'SERVICE_UNAVAILABLE', message: STANDARD_MESSAGE, hint: null },
  detail: 'Traceback (most recent call last): File "/app/libs/db.py", line 9, in run  SELECT * FROM users (asyncpg) at internal-host.example:5432',
};

async function blockExternal(page: Page): Promise<void> {
  await page.route(/^https?:\/\/(?!localhost|127\.0\.0\.1)/i, (route) => route.abort());
}

async function failEveryApiCall(page: Page, status: number, body: unknown): Promise<void> {
  await page.route(API_PATTERN, (route) =>
    route.fulfill({ status, contentType: 'application/json', body: JSON.stringify(body) }),
  );
}

async function screenText(page: Page): Promise<string> {
  await page.goto(SCREEN_PATH);
  await page.waitForLoadState('networkidle');
  return page.locator('body').innerText();
}

test.describe('standard failure body through the screen client (C-SEC01-01)', () => {
  test.beforeEach(async ({ page }) => {
    await blockExternal(page);
  });

  test('a failed call shows the standard message and no inner detail', async ({ page }) => {
    // @tc -
    // @story US-SEC01-028
    await failEveryApiCall(page, 503, leakyBody);
    const text = await screenText(page);
    await expect(page.getByText(STANDARD_MESSAGE).first()).toBeVisible();
    for (const leak of LEAKS) {
      expect(text, `leak on the screen: ${leak}`).not.toMatch(leak);
    }
    expect(text).not.toContain('req-synthetic-1-secret');
  });

  test('an unknown server error shows the generic message, not the raw answer', async ({ page }) => {
    // @tc -
    // @story US-SEC01-028
    await failEveryApiCall(page, 500, '<html><body>java.lang.NullPointerException at /srv/app/x.py line 3</body></html>');
    const text = await screenText(page);
    for (const leak of LEAKS) {
      expect(text, `leak on the screen: ${leak}`).not.toMatch(leak);
    }
    expect(text).not.toMatch(/NullPointerException|<html>/);
    await expect(page.getByRole('alert').first()).toBeVisible();
  });

  test('a refused request shows the fixed message of its code, different from the 503 one', async ({ page }) => {
    // @tc -
    // @story US-SEC01-028
    await failEveryApiCall(page, 403, {
      request_id: 'req-synthetic-2',
      outcome: 'error',
      data: null,
      error: { code: 'FORBIDDEN', message: 'You do not have access to this.', hint: null },
    });
    const text = await screenText(page);
    expect(text).toContain('You do not have access to this.');
    expect(text).not.toContain(STANDARD_MESSAGE);
  });
});
