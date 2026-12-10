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

const RANGES = { match_threshold: { min: 0.3, max: 0.6 }, min_face_px: { min: 40, max: 300 }, max_head_angle_deg: { min: 5, max: 45 }, liveness_threshold: { min: 0.5, max: 0.95 } };
const DEFAULTS = { match_threshold: 0.42, min_face_px: 80, max_head_angle_deg: 25, liveness_threshold: 0.85 };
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
