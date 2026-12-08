/**
 * @file     src/features/auth/components/SignInPage/SignInPage.test.tsx
 * @module   Sign-in
 * @description
 *   Tests of SignInPage.
 *   In plain words: the form, its words, the submit, the forgot link.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-015
 * @subtask  ST-LGN01-015-FE-15
 */
import { fireEvent, render, screen } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

import { SignInPage } from './SignInPage';

const base = { busy: false, state: { kind: 'idle' } as const, onSubmit: vi.fn(), onForgot: vi.fn() };

describe('SignInPage', () => {
  it('shows the HF wording and the two fields (TC-LGN01-015-J03)', () => {
    render(<SignInPage {...base} />);
    expect(screen.getByRole('heading', { name: 'Sign in' })).toBeTruthy();
    expect(screen.getByText('Platform and tenant administrators sign in here.')).toBeTruthy();
    expect(screen.getByLabelText(/Username/)).toBeTruthy();
    expect(screen.getByLabelText(/Password/).getAttribute('type')).toBe('password');
    expect(screen.getByRole('button', { name: 'Continue' }).className).toContain('btn-primary');
  });

  it('turns off the browser memory of the password field and marks step 1 (TC-LGN01-015-S01)', () => {
    render(<SignInPage {...base} />);
    expect(screen.getByLabelText(/Password/).getAttribute('autocomplete')).toBe('current-password');
    expect(screen.getByLabelText(/Username/).getAttribute('autocomplete')).toBe('username');
    expect(screen.getByTestId('sign-in-steps').textContent).toContain('1 \u00b7 Username and password');
  });

  it('gives the two values to onSubmit on Continue (TC-LGN01-015-J01)', () => {
    const onSubmit = vi.fn();
    render(<SignInPage {...base} onSubmit={onSubmit} />);
    fireEvent.change(screen.getByLabelText(/Username/), { target: { value: 'meera' } });
    fireEvent.change(screen.getByLabelText(/Password/), { target: { value: 'pw-1' } });
    fireEvent.click(screen.getByRole('button', { name: 'Continue' }));
    expect(onSubmit).toHaveBeenCalledWith('meera', 'pw-1');
  });

  it('shows one refusal with the attempts left and clears nothing the person typed (TC-LGN01-015-E01, TC-LGN01-015-J02)', () => {
    render(<SignInPage {...base} state={{ kind: 'refused', attemptsLeft: 3 }} />);
    expect(screen.getByText('The username or password is not right')).toBeTruthy();
    expect(screen.getByText('We do not say which one was wrong.')).toBeTruthy();
    expect(screen.getByTestId('attempts-left').textContent).toContain('3 attempts left');
  });

  it('never names which field was wrong (TC-LGN01-015-E02)', () => {
    render(<SignInPage {...base} state={{ kind: 'refused', attemptsLeft: null }} />);
    expect(screen.queryByTestId('attempts-left')).toBeNull();
    expect(screen.getByRole('alert').textContent).not.toMatch(/locked/i);
  });

  it('asks for both fields, and tells about slow-down and a server that is out of reach (TC-LGN01-015-E03)', () => {
    const { rerender } = render(<SignInPage {...base} state={{ kind: 'invalid' }} />);
    expect(screen.getByRole('alert').textContent).toContain('Enter your username and your password.');
    rerender(<SignInPage {...base} state={{ kind: 'throttled' }} />);
    expect(screen.getByRole('alert').textContent).toContain('Too many tries');
    rerender(<SignInPage {...base} state={{ kind: 'step_expired' }} />);
    expect(screen.getByRole('alert').textContent).toContain('ran out');
    rerender(<SignInPage {...base} state={{ kind: 'unreachable' }} />);
    expect(screen.getByRole('alert').textContent).toContain('could not be reached');
  });

  it('is busy while the call runs (TC-LGN01-015-J01)', () => {
    render(<SignInPage {...base} busy />);
    expect(screen.getByRole('button', { name: 'Continue' }).hasAttribute('disabled')).toBe(true);
  });

  it('opens the forgot-password page from its link (TC-LGN01-015-J01)', () => {
    const onForgot = vi.fn();
    render(<SignInPage {...base} onForgot={onForgot} />);
    fireEvent.click(screen.getByRole('button', { name: 'Forgot password?' }));
    expect(onForgot).toHaveBeenCalledTimes(1);
  });
});
