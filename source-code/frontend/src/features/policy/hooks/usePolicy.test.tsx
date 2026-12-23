/**
 * @file     src/features/policy/hooks/usePolicy.test.tsx
 * @module   Match policy
 * @description
 *   Tests of the policy hook.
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
import { act, renderHook, waitFor } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

import { fieldError, usePolicy } from './usePolicy';

const RANGES = { match_threshold: { min: 0.3, max: 0.6 }, min_face_px: { min: 40, max: 300 }, max_head_angle_deg: { min: 5, max: 45 }, liveness_threshold: { min: 0.45, max: 0.95 }, min_face_height_percent: { min: 5, max: 60 }, max_centre_offset_percent: { min: 10, max: 50 }, max_yaw_deg: { min: 5, max: 45 }, max_pitch_deg: { min: 5, max: 45 }, max_roll_deg: { min: 5, max: 45 } };
const DEFAULTS = { match_threshold: 0.42, min_face_px: 80, max_head_angle_deg: 25, liveness_threshold: 0.85, min_face_height_percent: 20, max_centre_offset_percent: 25, max_yaw_deg: 25, max_pitch_deg: 20, max_roll_deg: 20 };
const VIEW = { policy: DEFAULTS, defaults: DEFAULTS, ranges: RANGES, is_default: true, last_change: null };
const make = (over: Record<string, unknown> = {}) => ({
  read: vi.fn().mockResolvedValue({ kind: 'ok', view: VIEW }),
  request: vi.fn().mockResolvedValue({ kind: 'ok', asked: ['min_face_px'] }),
  ...over,
});
const hook = (service: ReturnType<typeof make>) => renderHook(() => usePolicy(service as never));

describe('fieldError (TC-TEN06-008-H01)', () => {
  it('says not a number, not whole and outside the range, and nothing for a good value', () => {
    expect(fieldError('match_threshold', '', VIEW as never)).toBe('Enter a number.');
    expect(fieldError('match_threshold', 'abc', VIEW as never)).toBe('Enter a number.');
    expect(fieldError('min_face_px', '90.5', VIEW as never)).toBe('Enter a whole number.');
    expect(fieldError('match_threshold', '0.72', VIEW as never)).toBe('Value outside the allowed range. Choose a value from 0.3 to 0.6.');
    expect(fieldError('max_head_angle_deg', '4', VIEW as never)).toContain('5 to 45');
    expect(fieldError('liveness_threshold', '0.9', VIEW as never)).toBeNull();
  });
});

describe('usePolicy (TC-TEN06-005-H01)', () => {
  it('reads the policy and starts with no change', async () => {
    const { result } = hook(make());
    await waitFor(() => expect(result.current.state.kind).toBe('ready'));
    expect(result.current.draft?.match_threshold).toBe('0.42');
    expect(result.current.changed).toBe(false);
    expect(result.current.valid).toBe(false); // no reason typed yet
  });
  it('a typed value changes the draft; a value outside the range blocks the request; cancel goes back', async () => {
    const service = make();
    const { result } = hook(service);
    await waitFor(() => expect(result.current.state.kind).toBe('ready'));
    act(() => result.current.edit('match_threshold', '0.72'));
    act(() => result.current.setReason('Because we want it'));
    expect(result.current.changed).toBe(true);
    expect(result.current.valid).toBe(false);
    await act(async () => result.current.save());
    expect(service.request).not.toHaveBeenCalled();
    act(() => result.current.cancel());
    expect(result.current.draft?.match_threshold).toBe('0.42');
    expect(result.current.changed).toBe(false);
  });
  it('needs a reason of 3 to 300 characters before it asks', async () => {
    const service = make();
    const { result } = hook(service);
    await waitFor(() => expect(result.current.state.kind).toBe('ready'));
    act(() => result.current.edit('min_face_px', '90'));
    expect(result.current.valid).toBe(false);
    act(() => result.current.setReason('ab'));
    expect(result.current.valid).toBe(false);
    act(() => result.current.setReason('x'.repeat(301)));
    expect(result.current.valid).toBe(false);
    await act(async () => result.current.save());
    expect(service.request).not.toHaveBeenCalled();
    act(() => result.current.setReason('Poor cameras'));
    expect(result.current.valid).toBe(true);
  });
  it('asks only for the changed values with the reason, then reads the page again', async () => {
    const service = make();
    const { result } = hook(service);
    await waitFor(() => expect(result.current.state.kind).toBe('ready'));
    act(() => result.current.edit('min_face_px', '90'));
    act(() => result.current.edit('match_threshold', '0.5'));
    act(() => result.current.setReason('Poor cameras'));
    await act(async () => result.current.save());
    expect(service.request).toHaveBeenCalledWith({ min_face_px: 90, match_threshold: 0.5 }, 'Poor cameras');
    expect(result.current.note).toEqual({ kind: 'saved', changed: ['min_face_px'] });
    await waitFor(() => expect(service.read).toHaveBeenCalledTimes(2));
    expect(result.current.reason).toBe('');
  });
  it('does not ask when nothing changed', async () => {
    const service = make();
    const { result } = hook(service);
    await waitFor(() => expect(result.current.state.kind).toBe('ready'));
    act(() => result.current.setReason('Poor cameras'));
    await act(async () => result.current.save());
    expect(service.request).not.toHaveBeenCalled();
  });
  it('shows a refusal, reads the ranges again after a 400, and follows an ended session', async () => {
    const refused = make({ request: vi.fn().mockResolvedValue({ kind: 'invalid', asked: [] }) });
    const a = hook(refused);
    await waitFor(() => expect(a.result.current.state.kind).toBe('ready'));
    act(() => a.result.current.edit('min_face_px', '90'));
    act(() => a.result.current.setReason('Poor cameras'));
    await act(async () => a.result.current.save());
    expect(a.result.current.note).toEqual({ kind: 'error', error: 'invalid' });
    await waitFor(() => expect(refused.read).toHaveBeenCalledTimes(2));
    const forbidden = make({ request: vi.fn().mockResolvedValue({ kind: 'forbidden', asked: [] }) });
    const b = hook(forbidden);
    await waitFor(() => expect(b.result.current.state.kind).toBe('ready'));
    act(() => b.result.current.edit('min_face_px', '90'));
    act(() => b.result.current.setReason('Poor cameras'));
    await act(async () => b.result.current.save());
    expect(b.result.current.note).toEqual({ kind: 'error', error: 'forbidden' });
    const thrown = make({ request: vi.fn().mockRejectedValue(new Error('x')) });
    const c = hook(thrown);
    await waitFor(() => expect(c.result.current.state.kind).toBe('ready'));
    act(() => c.result.current.edit('min_face_px', '90'));
    act(() => c.result.current.setReason('Poor cameras'));
    await act(async () => c.result.current.save());
    expect(c.result.current.note).toEqual({ kind: 'error', error: 'failed' });
    const ended = make({ request: vi.fn().mockResolvedValue({ kind: 'session_ended', asked: [] }) });
    const d = hook(ended);
    await waitFor(() => expect(d.result.current.state.kind).toBe('ready'));
    act(() => d.result.current.edit('min_face_px', '90'));
    act(() => d.result.current.setReason('Poor cameras'));
    await act(async () => d.result.current.save());
    expect(d.result.current.state.kind).toBe('session_ended');
  });
  it('follows a read that is forbidden, ended, invalid, failed or thrown, and reads again on retry', async () => {
    for (const [kind, want] of [['forbidden', 'forbidden'], ['session_ended', 'session_ended'], ['invalid', 'failed'], ['failed', 'failed']] as const) {
      const { result } = hook(make({ read: vi.fn().mockResolvedValue({ kind }) }));
      await waitFor(() => expect(result.current.state.kind).toBe(want));
    }
    const thrown = hook(make({ read: vi.fn().mockRejectedValue(new Error('x')) }));
    await waitFor(() => expect(thrown.result.current.state.kind).toBe('failed'));
    const service = make({ read: vi.fn().mockResolvedValueOnce({ kind: 'failed' }).mockResolvedValue({ kind: 'ok', view: VIEW }) });
    const { result } = hook(service);
    await waitFor(() => expect(result.current.state.kind).toBe('failed'));
    act(() => result.current.retry());
    await waitFor(() => expect(result.current.state.kind).toBe('ready'));
  });
});

describe('the gate limits and the preset (TC-TEN06-020-H01, TC-TEN06-021-H01)', () => {
  it('a gate limit must be a whole number inside its range', () => {
    expect(fieldError('max_pitch_deg', '35', VIEW as never)).toBeNull();
    expect(fieldError('max_pitch_deg', '35.5', VIEW as never)).toBe('Enter a whole number.');
    expect(fieldError('max_pitch_deg', '46', VIEW as never)).toBe('Value outside the allowed range. Choose a value from 5 to 45.');
    expect(fieldError('min_face_height_percent', '4', VIEW as never)).toContain('5 to 60');
  });
  it('the preset fills the whole form, changes nothing on the server and every value is good', async () => {
    const service = make();
    const { result } = hook(service);
    await waitFor(() => expect(result.current.state.kind).toBe('ready'));
    act(() => result.current.preset());
    expect(result.current.draft).toEqual({ match_threshold: '0.5', min_face_px: '60', max_head_angle_deg: '35', liveness_threshold: '0.5', min_face_height_percent: '15', max_centre_offset_percent: '35', max_yaw_deg: '35', max_pitch_deg: '35', max_roll_deg: '25' });
    expect(result.current.changed).toBe(true);
    expect(Object.values(result.current.errors ?? {}).every((e) => e === null)).toBe(true);
    expect(service.request).not.toHaveBeenCalled();
    act(() => result.current.setReason('Phone photos'));
    await act(async () => result.current.save());
    expect(service.request).toHaveBeenCalledWith({ match_threshold: 0.5, min_face_px: 60, max_head_angle_deg: 35, liveness_threshold: 0.5, min_face_height_percent: 15, max_centre_offset_percent: 35, max_yaw_deg: 35, max_pitch_deg: 35, max_roll_deg: 25 }, 'Phone photos');
  });
  it('cancel after the preset goes back to the values in force', async () => {
    const { result } = hook(make());
    await waitFor(() => expect(result.current.state.kind).toBe('ready'));
    act(() => result.current.preset());
    act(() => result.current.cancel());
    expect(result.current.draft?.max_pitch_deg).toBe('20');
    expect(result.current.changed).toBe(false);
  });
});
