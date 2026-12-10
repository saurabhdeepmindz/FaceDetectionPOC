/**
 * @file     src/features/auth/components/AccountLockedNotice/AccountLockedNotice.test.tsx
 * @module   Sign-in
 * @description
 *   Tests of AccountLockedNotice.
 *   In plain words: the locked-account page names who unlocks, per kind of account, and shows nothing from the address.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-017
 * @subtask  ST-LGN01-017-FE-01
 */
import { fireEvent, render, screen } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

import { AccountLockedNotice } from './AccountLockedNotice';

describe('AccountLockedNotice', () => {
  it.each([
    ['tenant_user', 'unlocked by an Administrator of your tenant'],
    ['tenant_admin', 'unlocked by a Platform Super Administrator'],
    ['platform', 'unlocked by another Platform Super Administrator'],
  ])('names who unlocks a %s account (TC-LGN01-017-J03)', (who, text) => {
    render(<AccountLockedNotice who={who} onBack={vi.fn()} />);
    expect(screen.getByRole('heading', { name: 'This account is locked after too many wrong attempts' })).toBeTruthy();
    expect(screen.getAllByText(new RegExp(text)).length).toBeGreaterThan(0);
  });

  it.each([null, '', 'admin', '__proto__', 'constructor'])('shows the general rule only for %s (TC-LGN01-017-J01)', (who) => {
    render(<AccountLockedNotice who={who} onBack={vi.fn()} />);
    expect(screen.queryByTestId('account-locked-rule')).toBeNull();
    expect(screen.getAllByText(/A tenant user is reset by an Administrator/).length).toBeGreaterThan(0);
  });

  it('the button goes back to sign in (TC-LGN01-017-J02)', () => {
    const back = vi.fn();
    render(<AccountLockedNotice who="platform" onBack={back} />);
    fireEvent.click(screen.getByRole('button', { name: 'Back to sign in' }));
    expect(back).toHaveBeenCalledOnce();
  });
});
