/**
 * @file     src/features/parameters/constants/parameters.constants.test.ts
 * @module   Tenant parameters
 * @description
 *   Tests of the words and helpers of the parameter screens.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-05
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT05-003, US-PLT05-004, US-PLT05-006, US-PLT05-008
 * @subtask  ST-PLT05-003-FE-07
 * @contract C-PLT05-03, C-PLT05-04, C-PLT05-05, C-PLT05-07
 */
import { describe, expect, it } from 'vitest';

import { PARAMETER_NAMES, STRICTNESS_KEYS, showValue } from './parameters.constants';

describe('constants (TC-PLT05-003-C01)', () => {
  it('shows the thresholds as decimals and everything else as it is', () => {
    expect(showValue('match_threshold_pct', 42)).toBe('0.42');
    expect(showValue('liveness_threshold_pct', 85)).toBe('0.85');
    expect(showValue('export_row_limit', 5000)).toBe('5000');
  });
  it('names every strictness key', () => {
    for (const k of STRICTNESS_KEYS) expect(PARAMETER_NAMES[k]).toBeTruthy();
  });
});
