/**
 * @file     src/app/(console)/layout.test.tsx
 * @module   Console
 * @description
 *   Test of the console group layout.
 *   In plain words: the layout hands the path and a replace to the layout route.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-021
 * @subtask  ST-LGN01-021-FE-12
 */
import { render } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

const replace = vi.fn();
vi.mock('next/navigation', () => ({ useRouter: () => ({ replace }), usePathname: () => '/audit' }));
vi.mock('../../features/console', () => ({
  ConsoleLayoutRoute: ({ path, navigate, children }: { path: string; navigate: (to: string) => void; children: React.ReactNode }) => (
    <div data-testid="route" data-path={path} onClick={() => navigate('/login')}>
      {children}
    </div>
  ),
}));

import ConsoleLayout from './layout';

describe('console group layout', () => {
  it('gives the open path to the route and the page inside (TC-LGN01-021-J01)', () => {
    const view = render(<ConsoleLayout><p>page</p></ConsoleLayout>);
    expect(view.getByTestId('route').getAttribute('data-path')).toBe('/audit');
    expect(view.getByText('page')).toBeTruthy();
  });

  it('replaces the page when the route navigates (TC-LGN01-021-J01)', () => {
    const view = render(<ConsoleLayout>x</ConsoleLayout>);
    view.getByTestId('route').click();
    expect(replace).toHaveBeenCalledWith('/login');
  });
});
