/**
 * @file     src/features/auth/schemas/codeSchema.test.ts
 * @module   Sign-in
 * @description
 *   Tests of codeSchema.
 *   In plain words: six digits and nothing else.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-016
 * @subtask  ST-LGN01-016-FE-03
 */
import { describe, expect, it } from 'vitest';

import { codeSchema, parseCode } from './codeSchema';

describe('codeSchema', () => {
  it('accepts six ASCII digits (TC-LGN01-016-J01)', () => {
    expect(parseCode('123456')).toBe('123456');
    expect(parseCode('000000')).toBe('000000');
    expect(codeSchema.safeParse({ code: '654321' }).success).toBe(true);
  });

  it('refuses anything else, and does not trim (TC-LGN01-016-E01)', () => {
    for (const v of ['', '12345', '1234567', ' 123456', '123456 ', '12 456', 'abcdef', '12345a', '\u0661\u0662\u0663\u0664\u0665\u0666', '123456\n', 123456, null, undefined]) {
      expect(parseCode(v)).toBeNull();
    }
  });

  it('refuses extra fields (TC-LGN01-016-E01)', () => {
    expect(codeSchema.safeParse({ code: '123456', extra: 1 }).success).toBe(false);
  });
});
