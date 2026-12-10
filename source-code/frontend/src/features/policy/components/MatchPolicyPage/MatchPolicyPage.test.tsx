/**
 * @file     src/features/policy/components/MatchPolicyPage/MatchPolicyPage.test.tsx
 * @module   Match policy
 * @description
 *   Tests of the Match Strictness and Policy page.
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
import { fireEvent, render, screen } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

import { MatchPolicyPage } from './MatchPolicyPage';
import type { MatchPolicyPageProps } from './MatchPolicyPage';

const RANGES = { match_threshold: { min: 0.3, max: 0.6 }, min_face_px: { min: 40, max: 300 }, max_head_angle_deg: { min: 5, max: 45 }, liveness_threshold: { min: 0.5, max: 0.95 } };
const DEFAULTS = { match_threshold: 0.42, min_face_px: 80, max_head_angle_deg: 25, liveness_threshold: 0.85 };
const VIEW = { policy: DEFAULTS, defaults: DEFAULTS, ranges: RANGES, is_default: true, last_change: null };
const DRAFT = { match_threshold: '0.42', min_face_px: '80', max_head_angle_deg: '25', liveness_threshold: '0.85' };
const NO_ERRORS = { match_threshold: null, min_face_px: null, max_head_angle_deg: null, liveness_threshold: null };
function show(over: Partial<MatchPolicyPageProps> = {}) {
  const props: MatchPolicyPageProps = { state: { kind: 'ready', view: VIEW }, draft: DRAFT, errors: NO_ERRORS, changed: false, valid: true, note: null, reason: '', onReason: vi.fn(), onEdit: vi.fn(), onSave: vi.fn(), onCancel: vi.fn(), onRetry: vi.fn(), ...over };
  render(<MatchPolicyPage {...props} />);
  return props;
}

describe('MatchPolicyPage (TC-TEN06-005-J21)', () => {
  it('shows the four fields with their ranges and the standard-values line', () => {
    show();
    expect(screen.getByRole('heading', { name: 'Match Strictness and Policy', level: 1 })).toBeTruthy();
    for (const label of ['Match strictness', 'Minimum face size (pixels)', 'Largest head angle (degrees)', 'Live-person pass mark']) expect(screen.getByLabelText(label, { exact: true })).toBeTruthy();
    expect(screen.getByText(/Allowed range 0.3 to 0.6, set by the platform administrator/)).toBeTruthy();
    expect(screen.getByTestId('policy-status').textContent).toBe('No change has been saved yet. The standard values are in use.');
    expect(screen.getAllByRole('slider')).toHaveLength(2);
  });
  it('shows the last change in IST once a value was saved', () => {
    show({ state: { kind: 'ready', view: { ...VIEW, is_default: false, last_change: { by: 'u-1', at: '2026-12-08T10:00:00+00:00' } } } });
    expect(screen.getByTestId('policy-status').textContent).toBe('Last changed on 2026-12-08 15:30 (IST).');
  });
  it('sends a typed value and a slider move to onEdit', () => {
    const p = show();
    fireEvent.change(screen.getByLabelText('Minimum face size (pixels)', { exact: true }), { target: { value: '90' } });
    expect(p.onEdit).toHaveBeenCalledWith('min_face_px', '90');
    fireEvent.change(screen.getByLabelText('Match strictness slider'), { target: { value: '0.5' } });
    expect(p.onEdit).toHaveBeenCalledWith('match_threshold', '0.5');
  });
  it('shows a field message and keeps Ask for approval off while a value is bad or nothing changed', () => {
    show({ errors: { ...NO_ERRORS, match_threshold: 'Value outside the allowed range. Choose a value from 0.3 to 0.6.' }, changed: true, valid: false });
    expect(screen.getByTestId('policy-error-match_threshold').textContent).toContain('Value outside the allowed range');
    expect((screen.getByRole('button', { name: 'Ask for approval' }) as HTMLButtonElement).disabled).toBe(true);
  });
  it('asks and cancels when something changed', () => {
    const p = show({ changed: true });
    fireEvent.click(screen.getByRole('button', { name: 'Ask for approval' }));
    fireEvent.click(screen.getByRole('button', { name: 'Cancel' }));
    expect(p.onSave).toHaveBeenCalled();
    expect(p.onCancel).toHaveBeenCalled();
  });
  it('says nothing has changed, the saved note with names, and a refused save in words', () => {
    show();
    expect(screen.getByTestId('policy-unchanged')).toBeTruthy();
  });
  it('shows the saved note with the names of the changed values', () => {
    show({ note: { kind: 'saved', changed: ['min_face_px', 'match_threshold'] } });
    expect(screen.getByTestId('policy-note').textContent).toBe('Asked for approval: Minimum face size (pixels), Match strictness. You can follow it under Parameters and in the parameter history.');
    expect(screen.queryByTestId('policy-unchanged')).toBeNull();
  });
  it('shows a refused request in words', () => {
    show({ note: { kind: 'error', error: 'invalid' }, changed: true });
    expect(screen.getByTestId('policy-note').textContent).toContain('The server refused a value');
  });
  it('disables the button while sending', () => {
    show({ note: { kind: 'saving' }, changed: true });
    expect((screen.getByRole('button', { name: 'Sending…' }) as HTMLButtonElement).disabled).toBe(true);
  });
  it('shows each way the read can end', () => {
    for (const [kind, id] of [['loading', 'policy-loading'], ['forbidden', 'policy-forbidden'], ['failed', 'policy-failed']] as const) {
      const { unmount } = render(<MatchPolicyPage {...({ state: { kind }, draft: null, errors: null, changed: false, valid: false, note: null, reason: '', onReason: vi.fn(), onEdit: vi.fn(), onSave: vi.fn(), onCancel: vi.fn(), onRetry: vi.fn() } as MatchPolicyPageProps)} />);
      expect(screen.getByTestId(id)).toBeTruthy();
      unmount();
    }
  });
  it('has a reason box that sends what is typed', () => {
    const p = show({ changed: true });
    fireEvent.change(screen.getByLabelText('Reason for the change (3 to 300 characters)'), { target: { value: 'Fewer false rejects' } });
    expect(p.onReason).toHaveBeenCalledWith('Fewer false rejects');
  });
  it('shows the value waiting for approval under its field and not under the others', () => {
    show({ state: { kind: 'ready', view: { ...VIEW, waiting: { min_face_px: { id: 7, value: 90 } } } } });
    expect(screen.getByTestId('policy-waiting-min_face_px').textContent).toContain('A change to 90 is waiting for approval');
    expect(screen.queryByTestId('policy-waiting-match_threshold')).toBeNull();
  });
});
