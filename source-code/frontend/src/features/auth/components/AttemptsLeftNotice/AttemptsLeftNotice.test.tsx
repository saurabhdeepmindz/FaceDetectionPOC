/**
 * @file     src/features/auth/components/AttemptsLeftNotice/AttemptsLeftNotice.test.tsx
 * @module   Sign-in
 * @description
 *   Tests of AttemptsLeftNotice.
 *   In plain words: shown only when there is a number.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-015
 * @subtask  ST-LGN01-015-FE-16
 */
import { render, screen } from '@testing-library/react';
import { describe, expect, it } from 'vitest';

import { AttemptsLeftNotice } from './AttemptsLeftNotice';

describe('AttemptsLeftNotice', () => {
  it('says how many attempts are left (TC-LGN01-015-J02)', () => {
    render(<AttemptsLeftNotice attemptsLeft={3} />);
    expect(screen.getByTestId('attempts-left').textContent).toBe('3 attempts left before the account locks.');
  });

  it('is a warning for the last attempt (TC-LGN01-015-E02)', () => {
    render(<AttemptsLeftNotice attemptsLeft={1} />);
    expect(screen.getByRole('alert').className).toBe('alert warning');
  });

  it('shows nothing without a number or with none left, so a locked account is not told (TC-LGN01-015-S01)', () => {
    const { container, rerender } = render(<AttemptsLeftNotice attemptsLeft={null} />);
    expect(container.firstChild).toBeNull();
    rerender(<AttemptsLeftNotice attemptsLeft={0} />);
    expect(container.firstChild).toBeNull();
  });
});
