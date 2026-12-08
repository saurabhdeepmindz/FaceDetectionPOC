/**
 * @file     src/features/auth/components/LinkInvalidNotice/LinkInvalidNotice.test.tsx
 * @module   Sign-in
 * @description
 *   Tests of LinkInvalidNotice.
 *   In plain words: one message, no reason named.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-018
 * @subtask  ST-LGN01-018-FE-04
 */
import { render, screen } from '@testing-library/react';
import { describe, expect, it } from 'vitest';

import { LinkInvalidNotice } from './LinkInvalidNotice';

describe('LinkInvalidNotice', () => {
  it('says the link is no longer valid and to ask an administrator to send it again (TC-LGN01-018-J02)', () => {
    render(<LinkInvalidNotice />);
    const box = screen.getByTestId('link-invalid');
    expect(box.textContent).toContain('This link is no longer valid');
    expect(box.textContent).toContain('Ask an administrator to send it again.');
    expect(box.getAttribute('role')).toBe('alert');
    expect(box.className).toContain('warning');
  });

  it('gives one text whatever the reason and has no form or link to use (TC-LGN01-018-E02)', () => {
    render(<LinkInvalidNotice />);
    expect(screen.queryByRole('textbox')).toBeNull();
    expect(screen.queryByRole('link')).toBeNull();
    expect(screen.queryByRole('button')).toBeNull();
  });
});
