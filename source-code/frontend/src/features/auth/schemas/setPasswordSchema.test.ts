/**
 * @file     src/features/auth/schemas/setPasswordSchema.test.ts
 * @module   Sign-in
 * @description
 *   Tests of setPasswordSchema.
 *   In plain words: the order of the rules, the body, no trimming.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-018
 * @subtask  ST-LGN01-018-FE-05
 */
import { describe, expect, it } from 'vitest';

import { isPasswordRule, parseSetPassword } from './setPasswordSchema';

const GOOD = 'amber-Harbour-92-meadow';

describe('parseSetPassword', () => {
  it('gives the body for a password of 12 or more characters with a letter and a digit, same twice (TC-LGN01-018-J01)', () => {
    expect(parseSetPassword({ newPassword: GOOD, repeat: GOOD })).toEqual({ ok: true, body: { new_password: GOOD, repeat_password: GOOD } });
    const twelve = 'abcdefghij' + '1k';
    expect(parseSetPassword({ newPassword: twelve, repeat: twelve }).ok).toBe(true);
  });

  it('does not trim: a space is part of the password (TC-LGN01-018-J01)', () => {
    const spaced = ' ' + GOOD + ' ';
    expect(parseSetPassword({ newPassword: spaced, repeat: spaced })).toEqual({ ok: true, body: { new_password: spaced, repeat_password: spaced } });
    expect(parseSetPassword({ newPassword: spaced, repeat: GOOD })).toEqual({ ok: false, rule: 'repeat_matches' });
  });

  it.each([
    ['', 'min_length_12'],
    ['short1', 'min_length_12'],
    ['abcdefghij1', 'min_length_12'],
    ['onlylettershere', 'needs_letter_and_digit'],
    ['123456789012', 'needs_letter_and_digit'],
    ['p'.repeat(1025), 'max_length_1024'],
    ['good-pass-123\n', 'bad_characters'],
    ['good-pass-123\u0007', 'bad_characters'],
  ])('names the rule %j breaks: %s (TC-LGN01-018-E01)', (value, rule) => {
    expect(parseSetPassword({ newPassword: value, repeat: value })).toEqual({ ok: false, rule });
  });

  it('names a repeat that differs (TC-LGN01-018-E01)', () => {
    expect(parseSetPassword({ newPassword: GOOD, repeat: GOOD + 'x' })).toEqual({ ok: false, rule: 'repeat_matches' });
    expect(parseSetPassword({ newPassword: GOOD, repeat: '' })).toEqual({ ok: false, rule: 'repeat_matches' });
  });

  it('counts a letter and a digit of any alphabet and refuses what is not text (TC-LGN01-018-S01)', () => {
    expect(parseSetPassword({ newPassword: 'सुरक्षित-शब्द-९९', repeat: 'सुरक्षित-शब्द-९९' }).ok).toBe(true);
    expect(parseSetPassword({ newPassword: 5 as unknown as string, repeat: 5 as unknown as string })).toEqual({ ok: false, rule: 'min_length_12' });
  });

  it('knows the names of the rules of the server answer (TC-LGN01-018-S01)', () => {
    for (const rule of ['not_the_user_name', 'common_password', 'not_one_of_last_5', 'min_length_12']) expect(isPasswordRule(rule)).toBe(true);
    for (const other of ['', 'hunter2', 5, null]) expect(isPasswordRule(other)).toBe(false);
  });
});
