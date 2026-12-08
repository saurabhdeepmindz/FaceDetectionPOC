/**
 * @file     src/features/tenants/types/tenant-limits.types.test.ts
 * @module   Tenant limits
 * @description
 *   Tests of the readers of the switches and the allowance.
 *   In plain words: only an exact reply is read.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-02
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT02-009
 * @subtask  ST-PLT02-009-FE-05
 * @contract C-PLT02-03
 */
import { describe, expect, it } from 'vitest';

import { readAllowance, readFeatures } from './tenant-limits.types';

const ALLOWANCE = { month: '2026-12-01', monthly_allowance: 1000, used: 800, percent: 80, warned: true };

describe('readFeatures (TC-PLT02-009-J01)', () => {
  it('reads both switches', () => {
    expect(readFeatures({ features: { infrared: true, standalone_liveness: false } })).toEqual({ infrared: true, standalone_liveness: false });
  });
  it('refuses a missing switch, a value that is not true or false and a wrong shape', () => {
    for (const bad of [{ features: { infrared: true } }, { features: { infrared: 'yes', standalone_liveness: false } }, { features: [] }, { infrared: true }, null, 'x', undefined]) expect(readFeatures(bad)).toBeNull();
  });
});

describe('readAllowance (TC-PLT02-010-J01)', () => {
  it('reads the figures as the server sent them', () => {
    expect(readAllowance(ALLOWANCE)).toEqual(ALLOWANCE);
  });
  it('refuses a missing figure, a decimal, a negative number, a bad month and a wrong flag', () => {
    for (const over of [{ used: 1.5 }, { used: -1 }, { percent: '80' }, { month: 'December' }, { warned: 'yes' }, { monthly_allowance: undefined }]) expect(readAllowance({ ...ALLOWANCE, ...over })).toBeNull();
    expect(readAllowance(null)).toBeNull();
  });
});
