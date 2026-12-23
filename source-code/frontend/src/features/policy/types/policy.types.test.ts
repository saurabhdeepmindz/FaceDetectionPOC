/**
 * @file     src/features/policy/types/policy.types.test.ts
 * @module   Match policy
 * @description
 *   Tests of the policy reader.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-06
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN06-001, US-TEN06-002, US-TEN06-005, US-TEN06-007, US-TEN06-008
 * @subtask  ST-TEN06-005-FE-07
 * @contract C-TEN06-01, C-TEN06-02
 */
import { describe, expect, it } from 'vitest';

import { readPolicy } from './policy.types';

const RANGES = { match_threshold: { min: 0.3, max: 0.6 }, min_face_px: { min: 40, max: 300 }, max_head_angle_deg: { min: 5, max: 45 }, liveness_threshold: { min: 0.45, max: 0.95 }, min_face_height_percent: { min: 5, max: 60 }, max_centre_offset_percent: { min: 10, max: 50 }, max_yaw_deg: { min: 5, max: 45 }, max_pitch_deg: { min: 5, max: 45 }, max_roll_deg: { min: 5, max: 45 } };
const DEFAULTS = { match_threshold: 0.42, min_face_px: 80, max_head_angle_deg: 25, liveness_threshold: 0.85, min_face_height_percent: 20, max_centre_offset_percent: 25, max_yaw_deg: 25, max_pitch_deg: 20, max_roll_deg: 20 };
const VIEW = { policy: DEFAULTS, defaults: DEFAULTS, ranges: RANGES, is_default: true, last_change: null };

describe('readPolicy (TC-TEN06-001-F01)', () => {
  it('reads a good answer with and without a last change and a changed list', () => {
    expect(readPolicy(VIEW)?.policy.match_threshold).toBe(0.42);
    expect(readPolicy({ ...VIEW, is_default: false, last_change: { by: 'u-1', at: '2026-12-08T10:00:00+00:00' }, changed: ['min_face_px'] })?.changed).toEqual(['min_face_px']);
  });
  it('refuses anything missing or of the wrong kind', () => {
    const bad = [null, 'x', {}, { ...VIEW, policy: { ...DEFAULTS, min_face_px: '80' } }, { ...VIEW, is_default: 'yes' }, { ...VIEW, ranges: { ...RANGES, min_face_px: { min: 300, max: 40 } } }, { ...VIEW, ranges: { ...RANGES, min_face_px: undefined } }, { ...VIEW, last_change: { by: 1, at: 'x' } }, { ...VIEW, defaults: { ...DEFAULTS, match_threshold: NaN } }];
    for (const b of bad) expect(readPolicy(b)).toBeNull();
  });
});

describe('readPolicy with the five gate limits (TC-TEN06-014-F01)', () => {
  it('reads nine values, defaults and ranges', () => {
    const v = readPolicy({ ...VIEW, policy: { ...DEFAULTS, max_pitch_deg: 35 } });
    expect(v?.policy.max_pitch_deg).toBe(35);
    expect(v?.ranges.liveness_threshold.min).toBe(0.45);
    expect(Object.keys(v?.ranges ?? {})).toHaveLength(9);
  });
  it('refuses an answer that lacks a gate limit or a range of one', () => {
    const { max_pitch_deg: _gone, ...fewer } = DEFAULTS;
    const { max_roll_deg: _goneRange, ...fewerRanges } = RANGES;
    expect(readPolicy({ ...VIEW, policy: fewer })).toBeNull();
    expect(readPolicy({ ...VIEW, ranges: fewerRanges })).toBeNull();
  });
  it('maps each gate limit to its catalogue key in whole numbers', async () => {
    const { PARAMETER_KEY } = await import('./policy.types');
    expect(PARAMETER_KEY.min_face_height_percent).toEqual({ key: 'min_face_height_percent', scale: 1 });
    expect(PARAMETER_KEY.max_pitch_deg).toEqual({ key: 'max_pitch_deg', scale: 1 });
    expect(PARAMETER_KEY.liveness_threshold).toEqual({ key: 'liveness_threshold_pct', scale: 100 });
  });
});
