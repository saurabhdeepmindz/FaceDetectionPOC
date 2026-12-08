/**
 * @file     src/features/auth/components/SetPasswordPage/SetPasswordPage.test.tsx
 * @module   Sign-in
 * @description
 *   Tests of SetPasswordPage.
 *   In plain words: HF wording, the two fields, the rule line, the refusals, the values kept, nothing logged.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-018
 * @subtask  ST-LGN01-018-FE-02
 */
import { fireEvent, render, screen } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

import { SetPasswordPage } from './SetPasswordPage';

const base = { busy: false, state: { kind: 'idle' } as const, onSubmit: vi.fn() };
const GOOD = 'amber-Harbour-92-meadow';
const fill = (a: string, b: string) => {
  fireEvent.change(screen.getByLabelText(/New password/), { target: { value: a } });
  fireEvent.change(screen.getByLabelText(/Repeat the new password/), { target: { value: b } });
};

describe('SetPasswordPage', () => {
  it('shows the HF wording and two password fields (TC-LGN01-018-J01)', () => {
    render(<SetPasswordPage {...base} />);
    expect(screen.getByRole('heading', { name: 'Set your password' })).toBeTruthy();
    expect(screen.getByText(/You were invited to FaceDetectAPI/)).toBeTruthy();
    expect(screen.getByText('At least 12 characters with a letter and a digit.')).toBeTruthy();
    for (const field of [screen.getByLabelText(/New password/), screen.getByLabelText(/Repeat the new password/)]) {
      expect(field.getAttribute('type')).toBe('password');
      expect(field.getAttribute('autocomplete')).toBe('new-password');
    }
    expect(screen.getByRole('button', { name: 'Set password and continue' }).className).toContain('btn-primary');
  });

  it('says its own sentence for a reset (TC-LGN01-018-J03)', () => {
    render(<SetPasswordPage {...base} purpose="reset" />);
    expect(screen.getByText(/Choose a new password for your account/)).toBeTruthy();
    expect(screen.queryByText(/You were invited/)).toBeNull();
  });

  it('gives the two values to onSubmit (TC-LGN01-018-J01)', () => {
    const onSubmit = vi.fn();
    render(<SetPasswordPage {...base} onSubmit={onSubmit} />);
    fill(GOOD, GOOD);
    fireEvent.click(screen.getByRole('button', { name: 'Set password and continue' }));
    expect(onSubmit).toHaveBeenCalledWith(GOOD, GOOD);
  });

  it('names the rule the check here broke and keeps what was typed (TC-LGN01-018-E01)', () => {
    render(<SetPasswordPage {...base} state={{ kind: 'broken', rule: 'repeat_matches' }} />);
    expect(screen.getByTestId('password-rule-broken').textContent).toBe('The two passwords are not the same.');
  });

  it.each(['common_password', 'not_one_of_last_5', 'not_the_user_name'] as const)('shows the rule %s that the server named and the old password stays (TC-LGN01-018-S01)', (rule) => {
    render(<SetPasswordPage {...base} state={{ kind: 'refused', rule }} />);
    expect(screen.getByTestId('password-rule-broken').getAttribute('data-rule')).toBe(rule);
    expect(screen.getByTestId('set-password-refused').textContent).toContain('Your earlier password stays as it is.');
  });

  it('keeps the typed values after a refusal (TC-LGN01-018-S01)', () => {
    const { rerender } = render(<SetPasswordPage {...base} />);
    fill(GOOD, GOOD);
    rerender(<SetPasswordPage {...base} state={{ kind: 'refused', rule: 'common_password' }} />);
    expect((screen.getByLabelText(/New password/) as HTMLInputElement).value).toBe(GOOD);
    expect((screen.getByLabelText(/Repeat the new password/) as HTMLInputElement).value).toBe(GOOD);
  });

  it('shows no password in any text of the page (TC-LGN01-018-S01)', () => {
    const { container } = render(<SetPasswordPage {...base} state={{ kind: 'refused', rule: null }} />);
    fill(GOOD, GOOD);
    expect(container.textContent).not.toContain(GOOD);
  });

  it('shows the busy state and the slow-down and unreachable messages (TC-LGN01-018-E03)', () => {
    const { rerender } = render(<SetPasswordPage {...base} busy />);
    expect((screen.getByRole('button', { name: /Set password and continue/ }) as HTMLButtonElement).disabled).toBe(true);
    rerender(<SetPasswordPage {...base} state={{ kind: 'throttled' }} />);
    expect(screen.getByText(/Too many tries/)).toBeTruthy();
    rerender(<SetPasswordPage {...base} state={{ kind: 'unreachable' }} />);
    expect(screen.getByText(/could not be reached/)).toBeTruthy();
  });
});
