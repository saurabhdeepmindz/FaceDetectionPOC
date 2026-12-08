/**
 * @file     src/app/(console)/platform/administrators/page.test.tsx
 * @module   Users
 * @description
 *   Tests of the user list page file.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-003
 * @subtask  ST-LGN01-003-FE-06
 * @contract C-LGN01-03
 */
import { render } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

const replace = vi.fn();
vi.mock('next/navigation', () => ({ useRouter: () => ({ replace }) }));
vi.mock('../../../../features/users', () => ({
  PLATFORM_USERS_PATH: '/platform/administrators',
  TENANT_USERS_PATH: '/users',
  UsersRoute: ({ variant, onSessionEnded }: { variant: string; onSessionEnded: () => void }) => <button data-testid="route" data-variant={variant} onClick={onSessionEnded} />,
}));

import UsersScreen from './page';

describe('platform users page file', () => {
  it('shows the route for its own list (TC-LGN01-003-J25)', () => {
    expect(render(<UsersScreen />).getByTestId('route').getAttribute('data-variant')).toBe('platform');
  });

  it('an ended session returns to this page (TC-LGN01-003-E26)', () => {
    render(<UsersScreen />).getByTestId('route').click();
    expect(replace).toHaveBeenCalledWith('/session-ended?return_to=' + encodeURIComponent('/platform/administrators'));
  });
});
