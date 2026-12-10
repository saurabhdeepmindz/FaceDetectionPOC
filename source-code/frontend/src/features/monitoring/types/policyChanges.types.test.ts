/**
 * @file     src/features/monitoring/types/policyChanges.types.test.ts
 * @module   Audit log
 * @description
 *   Tests of the policy-change reader.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-06
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN06-004
 * @subtask  ST-TEN06-004-FE-05
 */
import { describe, expect, it } from 'vitest';

import { readPolicyChanges } from './policyChanges.types';

const GOOD = { months: 12, items: [{ at: '2026-12-08T09:30:00+00:00', by: 'asha@example.com', field: 'match_threshold', old: '0.6', new: '0.7' }] };

describe('readPolicyChanges (TC-TEN06-004-F01)', () => {
  it('reads a good answer and a null person or value', () => {
    expect(readPolicyChanges(GOOD)?.items[0].field).toBe('match_threshold');
    expect(readPolicyChanges({ months: 12, items: [{ ...GOOD.items[0], by: null, old: null }] })?.items[0].by).toBeNull();
    expect(readPolicyChanges({ months: 12, items: [] })?.items).toEqual([]);
  });
  it('gives null for anything of the wrong kind', () => {
    for (const bad of [null, 'x', {}, { months: 'a', items: [] }, { months: 12, items: 'x' }, { months: 12, items: [null] }, { months: 12, items: [{ ...GOOD.items[0], at: 5 }] }, { months: 12, items: [{ ...GOOD.items[0], old: 3 }] }]) {
      expect(readPolicyChanges(bad)).toBeNull();
    }
  });
});
