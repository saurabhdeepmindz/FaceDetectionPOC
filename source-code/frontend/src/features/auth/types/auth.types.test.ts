/**
 * @file     src/features/auth/types/auth.types.test.ts
 * @module   Sign-in
 * @description
 *   Tests of the sign-in types.
 *   In plain words: the four roles and the check of an answer.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-015
 * @subtask  ST-LGN01-015-FE-20
 */
import { describe, expect, it } from 'vitest';

import { AUTH_ROLES, isAuthRole, readAttemptsLeft, readSignedIn } from './auth.types';

describe('auth types', () => {
  it('knows the four roles the server names (TC-LGN01-015-J01)', () => {
    expect([...AUTH_ROLES]).toEqual(['platform_super_admin', 'platform_support', 'tenant_admin', 'tenant_viewer']);
    expect(isAuthRole('tenant_admin')).toBe(true);
  });

  it('refuses any other role text (TC-LGN01-015-E01)', () => {
    for (const v of ['', 'admin', 'TENANT_ADMIN', 10001, null, undefined, {}]) expect(isAuthRole(v)).toBe(false);
  });

  it('reads attempts_left only as a whole number of zero or more (TC-LGN01-015-E02)', () => {
    expect(readAttemptsLeft({ attempts_left: 3 })).toBe(3);
    expect(readAttemptsLeft({ attempts_left: 0 })).toBe(0);
    for (const v of [{ attempts_left: -1 }, { attempts_left: 2.5 }, { attempts_left: '3' }, { attempts_left: true }, {}, null, 'x']) expect(readAttemptsLeft(v)).toBeNull();
  });

  it('reads a signed-in answer only with a known role and a page of this site (TC-LGN01-016-S01)', () => {
    expect(readSignedIn({ role: 'tenant_admin', redirect_to: '/dashboard' })).toEqual({ role: 'tenant_admin', redirectTo: '/dashboard' });
    for (const to of ['https://evil.example/x', '//evil.example', '/\\evil', 'dashboard', '', 7]) expect(readSignedIn({ role: 'tenant_admin', redirect_to: to })).toBeNull();
    expect(readSignedIn({ role: 'root', redirect_to: '/dashboard' })).toBeNull();
    expect(readSignedIn(null)).toBeNull();
  });
});
