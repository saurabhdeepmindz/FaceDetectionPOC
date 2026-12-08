/**
 * @file     src/features/auth/schemas/resetRequestSchema.test.ts
 * @module   Sign-in
 * @description
 *   Tests of the forgot-password form check.
 *   In plain words: good and bad usernames and kinds.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-020
 * @subtask  ST-LGN01-020-FE-03
 */
import { describe, expect, it } from 'vitest';

import { isResetKind, parseResetRequest } from './resetRequestSchema';

describe('resetRequestSchema', () => {
  it('takes a username and a kind and trims the name (TC-LGN01-020-J01)', () => {
    expect(parseResetRequest({ username: '  meera@abc.example ', kind: 'both' })).toEqual({ username: 'meera@abc.example', kind: 'both' });
  });

  it.each(['', '   ', 'a'.repeat(255), 'a\nb', 'a\u0000b', 'a\u200eb'])('refuses the username %j (TC-LGN01-020-E01)', (username) => {
    expect(parseResetRequest({ username, kind: 'password' })).toBeNull();
  });

  it('refuses another kind, a missing kind and extra fields (TC-LGN01-020-E01)', () => {
    expect(parseResetRequest({ username: 'a', kind: 'sms' })).toBeNull();
    expect(parseResetRequest({ username: 'a' })).toBeNull();
    expect(parseResetRequest({ username: 'a', kind: 'password', email: 'x@y.z' })).toBeNull();
    expect(parseResetRequest(null)).toBeNull();
  });

  it('knows the three kinds (TC-LGN01-020-J02)', () => {
    expect(['password', 'second_factor', 'both', 'sms', 5].map(isResetKind)).toEqual([true, true, true, false, false]);
  });
});
