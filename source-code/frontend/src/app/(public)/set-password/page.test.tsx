/**
 * @file     src/app/(public)/set-password/page.test.tsx
 * @module   Sign-in
 * @description
 *   Test of the /set-password page file.
 *   In plain words: the page renders the route and moves on with a replace.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-018
 * @subtask  ST-LGN01-018-FE-01
 */
import { render } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

const replace = vi.fn();
vi.mock('next/navigation', () => ({ useRouter: () => ({ replace }) }));
vi.mock('../../../features/auth/components/SetPasswordRoute', () => ({
  SetPasswordRoute: ({ onDone }: { onDone: (to: string) => void }) => <button data-testid="route" onClick={() => onDone('/login')} />,
}));

import SetPasswordPage from './page';

describe('set-password page file', () => {
  it('shows the route inside the public shell (TC-LGN01-018-J01)', () => {
    const view = render(<SetPasswordPage />);
    expect(view.container.querySelector('.lg .lg-brand')).not.toBeNull();
    expect(view.getByTestId('route')).toBeTruthy();
  });

  it('renders the route and replaces the page with the next one (TC-LGN01-018-J03)', () => {
    const view = render(<SetPasswordPage />);
    view.getByTestId('route').click();
    expect(replace).toHaveBeenCalledWith('/login');
  });
});
