/**
 * @file     src/features/usage/types/usage.types.test.ts
 * @module   Tenant usage
 * @description
 *   Tests of the usage reader and the month choices.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-08
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN08-001, US-TEN08-002
 * @subtask  ST-TEN08-001-FE-07
 * @contract C-TEN08-01, C-TEN08-02
 */
import { describe, expect, it } from 'vitest';

import { monthChoices, readUsageReport } from './usage.types';

const GOOD = { month: '2026-12', allowance: 300000, checks_used: 186400, photos: 190000, share_percent: 62, limit_reached: false, warning_80: false, empty: false, oldest_month: '2026-09', days: [{ day: '2026-12-08', checks: 5, photos: 6 }] };

describe('readUsageReport (TC-TEN08-001-F01)', () => {
  it('reads a good answer', () => {
    expect(readUsageReport(GOOD)?.days).toEqual([{ day: '2026-12-08', checks: 5, photos: 6 }]);
  });
  it('refuses a missing, negative, fractional or wrongly typed figure', () => {
    for (const bad of [{ ...GOOD, month: '2026-13' }, { ...GOOD, allowance: -1 }, { ...GOOD, checks_used: 1.5 }, { ...GOOD, warning_80: 'no' }, { ...GOOD, days: 'x' }, { ...GOOD, days: [{ day: 'today', checks: 1, photos: 1 }] }, { ...GOOD, days: [{ day: '2026-12-08', checks: '1', photos: 1 }] }, null, [], 'x']) {
      expect(readUsageReport(bad)).toBeNull();
    }
  });
});

describe('monthChoices (TC-TEN08-001-F02)', () => {
  it('goes from this month back to the oldest kept month, across a year', () => {
    expect(monthChoices('2026-12', '2026-09')).toEqual(['2026-12', '2026-11', '2026-10', '2026-09']);
    expect(monthChoices('2027-01', '2026-11')).toEqual(['2027-01', '2026-12', '2026-11']);
  });
});
