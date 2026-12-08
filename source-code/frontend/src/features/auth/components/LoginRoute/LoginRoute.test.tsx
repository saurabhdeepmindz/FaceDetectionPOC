/**
 * @file     src/features/auth/components/LoginRoute/LoginRoute.test.tsx
 * @module   Sign-in
 * @description
 *   Tests of LoginRoute.
 *   In plain words: chooses the password step or the code step, in the public shell.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-015
 * @subtask  ST-LGN01-015-FE-14
 */
import { fireEvent, render, screen, waitFor } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

import type { AuthTransport } from '../../hooks/useSignIn';
import { LoginRoute, selectState } from './LoginRoute';

function fill(user = 'meera', pass = 'pw-long-1') {
  fireEvent.change(screen.getByLabelText(/Username/), { target: { value: user } });
  fireEvent.change(screen.getByLabelText(/Password/), { target: { value: pass } });
  fireEvent.click(screen.getByRole('button', { name: 'Continue' }));
}

describe('LoginRoute', () => {
  it('selects the code step only after a clear code_needed (TC-LGN01-015-J01)', () => {
    expect(selectState({ kind: 'code_needed' })).toBe('code');
    for (const kind of ['idle', 'invalid', 'refused', 'throttled', 'unreachable'] as const) {
      expect(selectState(kind === 'refused' ? { kind, attemptsLeft: 1 } : { kind })).toBe('password');
    }
  });

  it('opens on the password step inside the public shell (TC-LGN01-015-J03)', () => {
    render(<LoginRoute onForgot={vi.fn()} />);
    expect(screen.getByTestId('public-shell')).toBeTruthy();
    expect(screen.getByRole('heading', { name: 'Sign in' })).toBeTruthy();
  });

  it('shows the refusal and stays on step 1 after a wrong pair (TC-LGN01-015-E01, TC-LGN01-015-J02)', async () => {
    const transport: AuthTransport = vi.fn(async () => ({ status: 401, body: { attempts_left: 4 } }));
    render(<LoginRoute onForgot={vi.fn()} transport={transport} />);
    fill();
    await waitFor(() => expect(screen.getByTestId('sign-in-error')).toBeTruthy());
    expect(screen.getByTestId('attempts-left').textContent).toContain('4 attempts left');
    expect(screen.getByRole('heading', { name: 'Sign in' })).toBeTruthy();
  });

  it('hands over to the code step after a right pair (TC-LGN01-015-J01, TC-LGN01-015-E02)', async () => {
    const transport: AuthTransport = vi.fn(async () => ({ status: 200, body: { mfa_required: true } }));
    render(<LoginRoute onForgot={vi.fn()} transport={transport} />);
    fill();
    await waitFor(() => expect(screen.getByRole('heading', { name: 'Enter your code' })).toBeTruthy());
    expect(screen.queryByLabelText(/Password/)).toBeNull();
  });

  it('forwards Forgot password to the caller (TC-LGN01-015-J01)', () => {
    const onForgot = vi.fn();
    render(<LoginRoute onForgot={onForgot} />);
    fireEvent.click(screen.getByRole('button', { name: 'Forgot password?' }));
    expect(onForgot).toHaveBeenCalledTimes(1);
  });

  const codeTransport = (second: { status: number; body: unknown }): AuthTransport =>
    vi.fn(async (path: string) => (path.endsWith('/login') ? { status: 200, body: { mfa_required: true } } : second));
  const enterCode = (code = '123456') => {
    fireEvent.change(screen.getByLabelText(/Six-digit code/), { target: { value: code } });
    fireEvent.click(screen.getByRole('button', { name: 'Sign in' }));
  };

  it('opens the page the server names after a right code (TC-LGN01-016-J01)', async () => {
    const onSignedIn = vi.fn();
    render(<LoginRoute onForgot={vi.fn()} onSignedIn={onSignedIn} transport={codeTransport({ status: 200, body: { role: 'tenant_admin', redirect_to: '/dashboard' } })} />);
    fill();
    await waitFor(() => screen.getByLabelText(/Six-digit code/));
    enterCode();
    await waitFor(() => expect(onSignedIn).toHaveBeenCalledWith('/dashboard'));
  });

  it('stays on the code step after a wrong code (TC-LGN01-016-E02)', async () => {
    render(<LoginRoute onForgot={vi.fn()} transport={codeTransport({ status: 401, body: { code: 'INVALID_CODE', attempts_left: 2 } })} />);
    fill();
    await waitFor(() => screen.getByLabelText(/Six-digit code/));
    enterCode();
    await waitFor(() => expect(screen.getByTestId('code-error')).toBeTruthy());
    expect(screen.getByTestId('attempts-left').textContent).toContain('2 attempts left');
  });

  it('goes back to step 1 with Back, and with a notice when the step-1 pass ran out (TC-LGN01-016-E03)', async () => {
    render(<LoginRoute onForgot={vi.fn()} transport={codeTransport({ status: 401, body: { code: 'INVALID_CREDENTIALS' } })} />);
    fill();
    await waitFor(() => screen.getByLabelText(/Six-digit code/));
    enterCode();
    await waitFor(() => expect(screen.getByText(/ran out/)).toBeTruthy());
    expect(screen.getByRole('heading', { name: 'Sign in' })).toBeTruthy();
  });

  it('returns to step 1 on Back (TC-LGN01-016-J02)', async () => {
    render(<LoginRoute onForgot={vi.fn()} transport={codeTransport({ status: 200, body: {} })} />);
    fill();
    await waitFor(() => screen.getByLabelText(/Six-digit code/));
    fireEvent.click(screen.getByRole('button', { name: 'Back' }));
    expect(screen.getByRole('heading', { name: 'Sign in' })).toBeTruthy();
  });
});
