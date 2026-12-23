/**
 * @file     src/features/policy/components/MatchPolicyRoute/MatchPolicyRoute.test.tsx
 * @module   Match policy
 * @description
 *   Tests of the Match Strictness and Policy route.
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
import { fireEvent, render, screen, waitFor } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

import { MatchPolicyRoute } from './MatchPolicyRoute';

const RANGES = { match_threshold: { min: 0.3, max: 0.6 }, min_face_px: { min: 40, max: 300 }, max_head_angle_deg: { min: 5, max: 45 }, liveness_threshold: { min: 0.45, max: 0.95 }, min_face_height_percent: { min: 5, max: 60 }, max_centre_offset_percent: { min: 10, max: 50 }, max_yaw_deg: { min: 5, max: 45 }, max_pitch_deg: { min: 5, max: 45 }, max_roll_deg: { min: 5, max: 45 } };
const DEFAULTS = { match_threshold: 0.42, min_face_px: 80, max_head_angle_deg: 25, liveness_threshold: 0.85, min_face_height_percent: 20, max_centre_offset_percent: 25, max_yaw_deg: 25, max_pitch_deg: 20, max_roll_deg: 20 };
const VIEW = { policy: DEFAULTS, defaults: DEFAULTS, ranges: RANGES, is_default: true, last_change: null };

const STD = { min_height_pct: 18, min_height_px: 80, max_centre_offset_pct: 32, max_yaw: 22, max_pitch: 22, max_roll: 20, dominance_ratio: 1.8, min_confidence: 0.72 };
const NO_GROUPS = { read: vi.fn().mockResolvedValue({ kind: 'ok', view: { groups: [], standard: STD, ranges: Object.fromEntries(Object.keys(STD).map((k) => [k, { min: 1, max: 100 }])) } }), save: vi.fn(), reset: vi.fn() };

describe('MatchPolicyRoute (TC-TEN06-005-J22)', () => {
  it('shows the gate limits for each group below the policy once the policy is loaded (TC-API04-003-J10)', async () => {
    render(<MatchPolicyRoute onSessionEnded={vi.fn()} service={{ read: vi.fn().mockResolvedValue({ kind: 'ok', view: VIEW }), request: vi.fn() }} groupLimits={NO_GROUPS} />);
    expect(await screen.findByTestId('group-limits')).toBeTruthy();
    expect(await screen.findByText(/No group has limits of its own/)).toBeTruthy();
  });
  it('shows the page, asks for a changed value with a reason and says it was sent for approval', async () => {
    const service = { read: vi.fn().mockResolvedValue({ kind: 'ok', view: VIEW }), request: vi.fn().mockResolvedValue({ kind: 'ok', asked: ['min_face_px'] }) };
    render(<MatchPolicyRoute onSessionEnded={vi.fn()} service={service} groupLimits={NO_GROUPS} />);
    const input = await screen.findByLabelText('Minimum face size (pixels)', { exact: true });
    fireEvent.change(input, { target: { value: '90' } });
    fireEvent.change(screen.getByTestId('policy-reason'), { target: { value: 'Poor cameras at the gate' } });
    fireEvent.click(screen.getByRole('button', { name: 'Ask for approval' }));
    await waitFor(() => expect(screen.getByTestId('policy-note').textContent).toContain('Asked for approval'));
    expect(service.request).toHaveBeenCalledWith({ min_face_px: 90 }, 'Poor cameras at the gate');
  });
  it('tells the page when the session has ended', async () => {
    const ended = vi.fn();
    render(<MatchPolicyRoute onSessionEnded={ended} service={{ read: vi.fn().mockResolvedValue({ kind: 'session_ended' }), request: vi.fn() }} groupLimits={NO_GROUPS} />);
    await waitFor(() => expect(ended).toHaveBeenCalled());
  });
});
