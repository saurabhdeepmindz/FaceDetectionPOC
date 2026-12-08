/**
 * @file     src/features/auth/components/SessionExpiredNotice/SessionExpiredNotice.test.tsx
 * @module   Session
 * @description
 *   Tests of SessionExpiredNotice.
 *   In plain words: the ended-session page text and button.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-021
 * @subtask  ST-LGN01-021-FE-01
 */
import { fireEvent, render, screen } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

import { SessionExpiredNotice } from './SessionExpiredNotice';

describe('SessionExpiredNotice', () => {
  it('says the session ended and after how many minutes (TC-LGN01-021-J01)', () => {
    render(<SessionExpiredNotice idleMinutes={15} onSignInAgain={vi.fn()} />);
    expect(screen.getByRole('heading', { name: 'Your session ended' })).toBeTruthy();
    expect(screen.getByText('You were signed out after 15 minutes of inactivity')).toBeTruthy();
    expect(screen.getByText(/return to the page you were on/)).toBeTruthy();
  });

  it('does not invent a figure when the server gave none (TC-LGN01-021-E01)', () => {
    for (const v of [null, 0, -3, 2.5, Number.NaN]) {
      const { unmount } = render(<SessionExpiredNotice idleMinutes={v} onSignInAgain={vi.fn()} />);
      expect(screen.getByText('You were signed out after a period of inactivity')).toBeTruthy();
      unmount();
    }
  });

  it('warns that unsaved input is lost (TC-LGN01-021-E02)', () => {
    render(<SessionExpiredNotice idleMinutes={15} onSignInAgain={vi.fn()} />);
    expect(screen.getByText(/not saved is lost/)).toBeTruthy();
  });

  it('calls onSignInAgain from the button (TC-LGN01-021-J01)', () => {
    const onSignInAgain = vi.fn();
    render(<SessionExpiredNotice idleMinutes={15} onSignInAgain={onSignInAgain} />);
    fireEvent.click(screen.getByRole('button', { name: 'Sign in again' }));
    expect(onSignInAgain).toHaveBeenCalledTimes(1);
  });

  it('shows no demo account and no page name of the person (TC-LGN01-021-S01)', () => {
    const { container } = render(<SessionExpiredNotice idleMinutes={15} onSignInAgain={vi.fn()} />);
    expect(container.textContent).not.toMatch(/demo|Audit Log|Anita|123456/i);
  });
});
