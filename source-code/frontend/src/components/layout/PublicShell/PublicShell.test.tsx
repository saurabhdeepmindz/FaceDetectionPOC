/**
 * @file     src/components/layout/PublicShell/PublicShell.test.tsx
 * @module   Layout
 * @description
 *   Tests of PublicShell.
 *   In plain words: brand and children; no menu.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-015
 * @subtask  ST-LGN01-015-FE-10
 */
import { render, screen } from '@testing-library/react';
import { describe, expect, it } from 'vitest';

import { PublicShell } from './PublicShell';

describe('PublicShell', () => {
  it('shows the product name above the page (TC-LGN01-015-J03)', () => {
    render(<PublicShell><p>page</p></PublicShell>);
    expect(screen.getByText('FaceDetectAPI').tagName).toBe('B');
    expect(screen.getByText('Administration console')).toBeTruthy();
    expect(screen.getByText('page')).toBeTruthy();
  });

  it('has no menu, navigation or user name (TC-LGN01-015-E03)', () => {
    const { container } = render(<PublicShell><p>page</p></PublicShell>);
    expect(container.querySelector('nav, aside, [role="navigation"], a')).toBeNull();
  });

  it('hides the logo letters from assistive tools (TC-LGN01-015-E03)', () => {
    const { container } = render(<PublicShell>x</PublicShell>);
    expect(container.querySelector('.lg-logo')?.getAttribute('aria-hidden')).toBe('true');
  });
});
