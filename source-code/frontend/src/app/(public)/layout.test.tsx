/**
 * @file     src/app/(public)/layout.test.tsx
 * @module   Front-end shared pieces
 * @description
 *   Tests of PublicLayout.
 *   In plain words: children in one main area, nothing of the console around them.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-015
 * @subtask  ST-LGN01-015-FE-02
 */
import { render, screen } from '@testing-library/react';
import { describe, expect, it } from 'vitest';

import { sessionStore } from '../../store/sessionStore';
import PublicLayout from './layout';

describe('PublicLayout', () => {
  it('shows its children inside one main area (TC-LGN01-015-J03)', () => {
    render(<PublicLayout><p>hello</p></PublicLayout>);
    expect(screen.getAllByRole('main')).toHaveLength(1);
    expect(screen.getByTestId('public-main').textContent).toBe('hello');
  });

  it('shows no menu, no navigation and no user name (TC-LGN01-015-E03)', () => {
    const { container } = render(<PublicLayout><p>x</p></PublicLayout>);
    expect(container.querySelector('nav, aside, header, [role="navigation"]')).toBeNull();
  });

  it('does not touch the session store (TC-LGN01-015-E03)', () => {
    sessionStore.clear();
    render(<PublicLayout><p>x</p></PublicLayout>);
    expect(sessionStore.get()).toBeNull();
  });
});
