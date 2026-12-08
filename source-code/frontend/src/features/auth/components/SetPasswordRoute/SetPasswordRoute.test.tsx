/**
 * @file     src/features/auth/components/SetPasswordRoute/SetPasswordRoute.test.tsx
 * @module   Sign-in
 * @description
 *   Tests of the set-password route.
 *   In plain words: link check first, then form or notice; the way on after the password.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-018
 * @subtask  ST-LGN01-018-FE-01
 */
import { fireEvent, render, screen, waitFor } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

import { SetPasswordRoute } from './SetPasswordRoute';

const TOKEN = 'A'.repeat(43);
const GOOD = 'a-long-new-pass-phrase-7';

function transport(checkBody: unknown, checkStatus = 200, setBody: unknown = { next_step: 'set_up_app' }, setStatus = 200) {
  return vi.fn(async (path: string) =>
    path.endsWith('/link/check') ? { status: checkStatus, body: checkBody } : { status: setStatus, body: setBody },
  );
}

function fill(value: string) {
  fireEvent.change(screen.getByLabelText(/New password/), { target: { value } });
  fireEvent.change(screen.getByLabelText(/Repeat the new password/), { target: { value } });
}

describe('SetPasswordRoute', () => {
  it('checks the link once and shows the form for an open invitation (TC-LGN01-018-J01)', async () => {
    const t = transport({ purpose: 'invitation', next_step: 'set_password' });
    render(<SetPasswordRoute onDone={vi.fn()} transport={t} readToken={() => TOKEN} />);
    expect(await screen.findByTestId('set-password-form')).toBeTruthy();
    expect(t.mock.calls.filter(([p]) => p.endsWith('/link/check')).length).toBe(1);
  });

  it('shows the one notice for a link the server refuses (TC-LGN01-018-J02)', async () => {
    render(<SetPasswordRoute onDone={vi.fn()} transport={transport({}, 410)} readToken={() => TOKEN} />);
    expect(await screen.findByTestId('link-invalid')).toBeTruthy();
    expect(screen.queryByTestId('set-password-form')).toBeNull();
  });

  it('shows the notice without a call when the address has no usable value (TC-LGN01-018-E01)', async () => {
    const t = transport({});
    render(<SetPasswordRoute onDone={vi.fn()} transport={t} readToken={() => null} />);
    expect(await screen.findByTestId('link-invalid')).toBeTruthy();
    expect(t).not.toHaveBeenCalled();
  });

  it('goes to the app step after an invitation password (TC-LGN01-018-J03)', async () => {
    const done = vi.fn();
    render(<SetPasswordRoute onDone={done} transport={transport({ purpose: 'invitation', next_step: 'set_password' })} readToken={() => TOKEN} />);
    await screen.findByTestId('set-password-form');
    fill(GOOD);
    fireEvent.submit(screen.getByTestId('set-password-form'));
    await waitFor(() => expect(done).toHaveBeenCalledWith('/set-up-app'));
  });

  it('goes to sign-in after a password reset (TC-LGN01-018-J03)', async () => {
    const done = vi.fn();
    render(<SetPasswordRoute onDone={done} transport={transport({ purpose: 'reset', next_step: 'set_password' }, 200, { next_step: 'sign_in' })} readToken={() => TOKEN} />);
    await screen.findByTestId('set-password-form');
    fill(GOOD);
    fireEvent.submit(screen.getByTestId('set-password-form'));
    await waitFor(() => expect(done).toHaveBeenCalledWith('/login'));
  });

  it('shows the notice when the link ran out while the person typed (TC-LGN01-018-E02)', async () => {
    render(<SetPasswordRoute onDone={vi.fn()} transport={transport({ purpose: 'reset', next_step: 'set_password' }, 200, {}, 410)} readToken={() => TOKEN} />);
    await screen.findByTestId('set-password-form');
    fill(GOOD);
    fireEvent.submit(screen.getByTestId('set-password-form'));
    expect(await screen.findByTestId('link-invalid')).toBeTruthy();
  });
});
