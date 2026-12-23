/**
 * @file     src/features/policy/services/policy.service.test.ts
 * @module   Match policy
 * @description
 *   Tests of the policy service.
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
import { describe, expect, it, vi } from 'vitest';

import { PolicyService } from './policy.service';

const RANGES = { match_threshold: { min: 0.3, max: 0.6 }, min_face_px: { min: 40, max: 300 }, max_head_angle_deg: { min: 5, max: 45 }, liveness_threshold: { min: 0.45, max: 0.95 }, min_face_height_percent: { min: 5, max: 60 }, max_centre_offset_percent: { min: 10, max: 50 }, max_yaw_deg: { min: 5, max: 45 }, max_pitch_deg: { min: 5, max: 45 }, max_roll_deg: { min: 5, max: 45 } };
const DEFAULTS = { match_threshold: 0.42, min_face_px: 80, max_head_angle_deg: 25, liveness_threshold: 0.85, min_face_height_percent: 20, max_centre_offset_percent: 25, max_yaw_deg: 25, max_pitch_deg: 20, max_roll_deg: 20 };
const VIEW = { policy: DEFAULTS, defaults: DEFAULTS, ranges: RANGES, is_default: true, last_change: null };
const svc = (status: number, body: unknown) => {
  const t = vi.fn().mockResolvedValue({ status, body });
  return { service: new PolicyService(t), t };
};
const PARAMS = {
  items: [
    { key: 'min_face_px', waiting: { id: 7, new_value: 90 } },
    { key: 'match_threshold_pct', waiting: { id: 8, new_value: 50 } },
    { key: 'liveness_threshold_pct', waiting: null },
    { key: 'export_row_limit', waiting: { id: 9, new_value: 5000 } },
  ],
};
const both = (policy: unknown, parameters: unknown, parametersStatus = 200) =>
  vi.fn().mockImplementation(async (_m: string, path: string) => (path === '/admin/v1/policy' ? { status: 200, body: policy } : { status: parametersStatus, body: parameters }));

describe('PolicyService (TC-TEN06-001-F02, TC-PLT05-020-F01)', () => {
  it('reads the policy and the parameters, sends no tenant, and turns the waiting changes into the units of the page', async () => {
    const t = both(VIEW, PARAMS);
    const r = await new PolicyService(t).read();
    expect(t).toHaveBeenCalledWith('GET', '/admin/v1/policy');
    expect(t).toHaveBeenCalledWith('GET', '/admin/v1/parameters');
    expect(r.kind === 'ok' && r.view.waiting).toEqual({ min_face_px: { id: 7, value: 90 }, match_threshold: { id: 8, value: 0.5 } });
  });
  it('still reads the policy when the parameters cannot be read', async () => {
    const r = await new PolicyService(both(VIEW, undefined, 500)).read();
    expect(r.kind === 'ok' && r.view.waiting).toEqual({});
  });
  it('asks for each changed value with POST, the two thresholds in hundredths, the same reason, and no tenant', async () => {
    const t = vi.fn().mockResolvedValue({ status: 201, body: {} });
    const r = await new PolicyService(t).request({ match_threshold: 0.5, min_face_px: 90 }, '  Poor cameras  ');
    expect(r).toEqual({ kind: 'ok', asked: ['match_threshold', 'min_face_px'] });
    expect(t).toHaveBeenNthCalledWith(1, 'POST', '/admin/v1/parameter-requests', { key: 'match_threshold_pct', value: 50, reason: 'Poor cameras' });
    expect(t).toHaveBeenNthCalledWith(2, 'POST', '/admin/v1/parameter-requests', { key: 'min_face_px', value: 90, reason: 'Poor cameras' });
  });
  it('stops at the first refusal and says what was asked before it', async () => {
    const t = vi.fn().mockResolvedValueOnce({ status: 201, body: {} }).mockResolvedValueOnce({ status: 409, body: {} });
    expect(await new PolicyService(t).request({ match_threshold: 0.5, min_face_px: 90 }, 'Poor cameras')).toEqual({ kind: 'conflict', asked: ['match_threshold'] });
    expect(t).toHaveBeenCalledTimes(2);
  });
  it('refuses nothing to ask, a bad reason or a value that is not a finite number without a call', async () => {
    const t = vi.fn();
    const s = new PolicyService(t);
    expect(await s.request({}, 'Poor cameras')).toEqual({ kind: 'invalid', asked: [] });
    expect(await s.request({ min_face_px: 90 }, 'ab')).toEqual({ kind: 'invalid', asked: [] });
    expect(await s.request({ min_face_px: 90 }, 'x'.repeat(301))).toEqual({ kind: 'invalid', asked: [] });
    expect(await s.request({ min_face_px: NaN }, 'Poor cameras')).toEqual({ kind: 'invalid', asked: [] });
    expect(t).not.toHaveBeenCalled();
  });
  it('turns each status into its own kind', async () => {
    for (const [status, kind] of [[400, 'invalid'], [422, 'invalid'], [401, 'session_ended'], [403, 'forbidden'], [409, 'conflict'], [429, 'rate_limited'], [500, 'failed'], [0, 'failed']] as const) {
      expect((await svc(status, undefined).service.read()).kind).toBe(kind === 'conflict' || kind === 'rate_limited' ? kind : kind);
      expect((await svc(status, undefined).service.request({ min_face_px: 90 }, 'Poor cameras')).kind).toBe(kind);
    }
    expect((await svc(200, { nonsense: true }).service.read()).kind).toBe('failed');
  });
  it('asks for the gate limits with their own keys in whole numbers, and shows their waiting changes (TC-TEN06-014-F02)', async () => {
    const t = vi.fn().mockResolvedValue({ status: 201, body: {} });
    const r = await new PolicyService(t).request({ max_pitch_deg: 35, min_face_height_percent: 15 }, 'Phone photos');
    expect(r).toEqual({ kind: 'ok', asked: ['min_face_height_percent', 'max_pitch_deg'] });
    expect(t).toHaveBeenNthCalledWith(1, 'POST', '/admin/v1/parameter-requests', { key: 'min_face_height_percent', value: 15, reason: 'Phone photos' });
    expect(t).toHaveBeenNthCalledWith(2, 'POST', '/admin/v1/parameter-requests', { key: 'max_pitch_deg', value: 35, reason: 'Phone photos' });
    const params = { items: [{ key: 'max_pitch_deg', waiting: { id: 11, new_value: 35 } }] };
    const read = await new PolicyService(both(VIEW, params)).read();
    expect(read.kind === 'ok' && read.view.waiting).toEqual({ max_pitch_deg: { id: 11, value: 35 } });
  });
});
