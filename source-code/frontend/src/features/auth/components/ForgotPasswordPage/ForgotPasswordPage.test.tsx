/**
 * @file     src/features/auth/components/ForgotPasswordPage/ForgotPasswordPage.test.tsx
 * @module   Sign-in
 * @description
 *   Tests of the forgot-password page.
 *   In plain words: the wording, the choice, the confirmation and the buttons.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-020
 * @subtask  ST-LGN01-020-FE-02
 */
import { fireEvent, render, screen } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

import { ForgotPasswordPage } from './ForgotPasswordPage';

const base = { busy: false, state: { kind: 'idle' } as const, onSubmit: vi.fn(), onBack: vi.fn() };

describe('ForgotPasswordPage', () => {
  it('shows the HF wording, who approves it and no address field (TC-LGN01-020-J01)', () => {
    render(<ForgotPasswordPage {...base} />);
    expect(screen.getByRole('heading', { name: 'Forgot your password?' })).toBeTruthy();
    expect(screen.getByText(/approved by an administrator/)).toBeTruthy();
    expect(screen.getByTestId('forgot-who').textContent).toContain('Platform Super Administrator');
    expect(screen.getAllByRole('textbox')).toHaveLength(1);
    expect(screen.getByRole('button', { name: 'Ask for a reset' }).className).toContain('btn-primary');
  });

  it('gives the username and the chosen kind to onSubmit (TC-LGN01-020-J02)', () => {
    const onSubmit = vi.fn();
    render(<ForgotPasswordPage {...base} onSubmit={onSubmit} />);
    fireEvent.change(screen.getByLabelText(/Username/), { target: { value: 'meera@abc.example' } });
    fireEvent.change(screen.getByLabelText('What do you need to reset?'), { target: { value: 'both' } });
    fireEvent.click(screen.getByRole('button', { name: 'Ask for a reset' }));
    expect(onSubmit).toHaveBeenCalledWith('meera@abc.example', 'both');
  });

  it('starts at the app when it is opened from I cannot use my app (TC-LGN01-020-J03)', () => {
    render(<ForgotPasswordPage {...base} initialKind="second_factor" />);
    expect((screen.getByLabelText('What do you need to reset?') as HTMLSelectElement).value).toBe('second_factor');
  });

  it('says the approver was asked and says nothing of the account (TC-LGN01-020-E02)', () => {
    render(<ForgotPasswordPage {...base} state={{ kind: 'asked' }} />);
    const text = screen.getByTestId('reset-asked').textContent ?? '';
    expect(text).toContain('The approver was asked');
    expect(text).not.toMatch(/no account|not found|unknown|exists/i);
  });

  it('marks an empty username, the limit and a lost connection (TC-LGN01-020-S01)', () => {
    const { rerender } = render(<ForgotPasswordPage {...base} state={{ kind: 'invalid' }} />);
    expect(screen.getByText('Enter your username.')).toBeTruthy();
    rerender(<ForgotPasswordPage {...base} state={{ kind: 'throttled' }} />);
    expect(screen.getByText(/Too many tries/)).toBeTruthy();
    rerender(<ForgotPasswordPage {...base} state={{ kind: 'unreachable' }} />);
    expect(screen.getByText(/could not be reached/)).toBeTruthy();
  });

  it('goes back to sign-in (TC-LGN01-020-J04)', () => {
    const onBack = vi.fn();
    render(<ForgotPasswordPage {...base} onBack={onBack} />);
    fireEvent.click(screen.getByRole('button', { name: 'Back to sign in' }));
    expect(onBack).toHaveBeenCalled();
  });
});
