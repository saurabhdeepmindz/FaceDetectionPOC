/**
 * @file     src/features/console/components/ComingSoonPage/ComingSoonPage.test.tsx
 * @module   Console
 * @description
 *   Test of the coming-soon page.
 *   In plain words: title and sentence, no data.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-021
 * @subtask  ST-LGN01-021-FE-12
 */
import { render, screen } from '@testing-library/react';
import { describe, expect, it } from 'vitest';

import { ComingSoonPage } from './ComingSoonPage';

describe('ComingSoonPage', () => {
  it('shows the title and says the page is built later, with no table or figure (TC-LGN01-021-J01)', () => {
    render(<ComingSoonPage title="Platform Overview" />);
    expect(screen.getByRole('heading', { name: 'Platform Overview' })).toBeTruthy();
    expect(screen.getByText('This page is built in a later release')).toBeTruthy();
    expect(screen.queryByRole('table')).toBeNull();
  });
});
