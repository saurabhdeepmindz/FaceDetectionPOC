/**
 * @file     src/features/auth/constants/auth.constants.test.ts
 * @module   Sign-in
 * @description
 *   Tests of the sign-in wording.
 *   In plain words: eight states, no demo wording, attempts text.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-015
 * @subtask  ST-LGN01-015-FE-21
 */
import { describe, expect, it } from 'vitest';

import { AUTH_TEXT, attemptsLeftText } from './auth.constants';

describe('AUTH_TEXT', () => {
  it('has the wording of all eight states of the HF page (TC-LGN01-015-J02)', () => {
    expect(Object.keys(AUTH_TEXT.HF).sort()).toEqual(
      ['accountLocked', 'codeStep', 'firstTimeSecondFactor', 'forgotPassword', 'main', 'sessionExpired', 'setPassword', 'signInError'].sort(),
    );
  });

  it('says the same for a wrong username and a wrong password (TC-LGN01-015-E02)', () => {
    expect(AUTH_TEXT.HF.signInError.title).toBe('The username or password is not right');
    expect(AUTH_TEXT.HF.signInError.body).toMatch(/do not say which one/i);
  });

  it('keeps demo accounts, demo codes and decision tags out of the wording (TC-LGN01-015-S01)', () => {
    const all = JSON.stringify(AUTH_TEXT);
    expect(all).not.toMatch(/demo|123456|illustrative|\bL-D\d|\bT-D\d|Anita|Vikram/i);
  });

  it('says how many attempts are left, in the singular and plural (TC-LGN01-015-E02)', () => {
    expect(attemptsLeftText(3)).toBe('3 attempts left before the account locks.');
    expect(attemptsLeftText(1)).toBe('1 attempt left before the account locks.');
    expect(attemptsLeftText(0)).toBe('');
    expect(attemptsLeftText(null)).toBe('');
  });
});
