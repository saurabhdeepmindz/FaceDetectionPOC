/**
 * @file     tests/e2e/session-storage.spec.ts
 * @module   Front-end shared pieces
 * @description
 *   SessionStorageSpec: no session token is ever held by page scripts or browser storage, and every failed
 *   sign-in shows the same message.
 *   In plain words: the page keeps who you are (four fields) and never the secret that proves it; the sign-in
 *   screen cannot tell a visitor whether the account exists, is locked or has another password.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-SEC-01
 * @lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
 * @pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/tests/e2e/session-storage.spec.ts
 * @lld-synced v0.1
 * @status   built
 * @story    US-SEC01-016, US-SEC01-015
 * @subtask  ST-SEC01-016-FE-02
 *
 * Runs in Playwright without a server: it drives the real AuthService and sessionStore with a stand-in for the
 * network call, and reads the source files. The screens of the login epic add their own page checks later.
 */
import { readdirSync, readFileSync, statSync } from 'node:fs';
import { join } from 'node:path';
import { expect, test } from '@playwright/test';

import { SIGN_IN_FAILED, MFA_FAILED } from '../../src/features/auth/constants/signInMessages';
import { AuthService, type Request } from '../../src/features/auth/services/auth.service';
import { sessionStore } from '../../src/store/sessionStore';

const PROBE_ONE = 'probe_one_value_that_must_not_be_kept_0123456789abcdef';
const PROBE_TWO = 'probe_two_value_that_must_not_be_kept_0123456789abcdef';

const GOOD_BODY = {
  role: 'platform_super_admin', redirect_to: '/platform/overview',
  // a faulty server that put secrets into the body: the page must drop them
  access: PROBE_ONE, refresh: PROBE_TWO, access_token: PROBE_ONE, refresh_token: PROBE_TWO, token: PROBE_ONE,
};

function files(dir: string): string[] {
  return readdirSync(dir).flatMap((name) => {
    const path = join(dir, name);
    if (statSync(path).isDirectory()) return files(path);
    return /\.(ts|tsx)$/.test(name) && !/\.(test|spec)\.tsx?$/.test(name) ? [path] : [];
  });
}

test.describe('no session token in page scripts or storage', () => {
  test('TC-SEC01-016-S01: the screen state holds the role only and never a token', async () => {
    // @tc TC-SEC01-016-S01
    sessionStore.clear();
    const request: Request = async () => ({ status: 200, body: GOOD_BODY });
    const result = await new AuthService(request).verifyMfa('123456');
    expect(result).toEqual({ ok: true, mfaRequired: false, redirectTo: '/platform/overview' });
    const view = sessionStore.get();
    expect(Object.keys(view ?? {})).toEqual(['role']);
    const text = JSON.stringify(view);
    expect(text).not.toContain(PROBE_ONE);
    expect(text).not.toContain(PROBE_TWO);
    sessionStore.clear();
    expect(sessionStore.get()).toBeNull();
  });

  test('TC-SEC01-016-S01: no source file of the screens writes to browser storage or reads the cookie string', async () => {
    // @tc TC-SEC01-016-S01
    const offenders: string[] = [];
    for (const file of files('src')) {
      const body = readFileSync(file, 'utf8').replace(/\/\*[\s\S]*?\*\//g, '').replace(/^\s*\/\/.*$/gm, '');
      if (/\b(localStorage|sessionStorage|indexedDB)\b|document\.cookie/.test(body)) offenders.push(file);
    }
    expect(offenders).toEqual([]);
  });

  test('TC-SEC01-016-S01: the second-factor step also keeps no token', async () => {
    // @tc TC-SEC01-016-S01
    sessionStore.clear();
    const request: Request = async () => ({ status: 200, body: GOOD_BODY });
    const result = await new AuthService(request).verifyMfa('123456');
    expect(result.ok).toBe(true);
    expect(JSON.stringify(sessionStore.get())).not.toContain('probe_');
    sessionStore.clear();
  });
});

test.describe('same message for every failed sign-in', () => {
  const CAUSES: ReadonlyArray<readonly [string, Request]> = [
    ['unknown account', async () => ({ status: 401, body: { error: { code: 'UNAUTHORIZED', message: 'No such user asha' } } })],
    ['wrong password', async () => ({ status: 401, body: { error: { code: 'UNAUTHORIZED', message: 'Wrong password' } } })],
    ['locked account', async () => ({ status: 403, body: { error: { code: 'FORBIDDEN', message: 'Account locked' } } })],
    ['too many tries', async () => ({ status: 429, body: { error: { code: 'RATE_LIMITED', message: 'Slow down' } } })],
    ['server down', async () => ({ status: 503, body: { error: { code: 'SERVICE_UNAVAILABLE', message: 'db is down at host-1' } } })],
    ['network failure', async () => { throw new Error('connect ECONNREFUSED 10.0.0.5:443'); }],
    ['answer without the expected fields', async () => ({ status: 200, body: { role: 'tenant_admin' } })],
  ];

  for (const [name, request] of CAUSES) {
    test(`same_message_for_unknown_and_wrong_account: ${name}`, async () => {
      // @tc TC-SEC01-016-S01
      sessionStore.clear();
      const result = await new AuthService(request).signIn({ username: 'asha@example.test', password: 'a-long-enough-password' });
      expect(result).toEqual({ ok: false, message: SIGN_IN_FAILED });
      expect(sessionStore.get()).toBeNull();
    });
  }

  test('a refused second-factor code shows its own fixed message, whatever the cause', async () => {
    // @tc TC-SEC01-016-S01
    for (const [, request] of CAUSES) {
      expect(await new AuthService(request).verifyMfa('123456')).toEqual({ ok: false, message: MFA_FAILED });
    }
  });
});
