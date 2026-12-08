/**
 * @file     src/app/(console)/reset-requests/page.test.tsx
 * @module   Approvals
 * @description
 *   Tests of the reset requests page file.
 *   In plain words: it shows the route and sends an ended session to the Session ended page.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-011
 * @subtask  ST-LGN01-011-FE-08
 */
import { render } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

const replace = vi.fn();
vi.mock('next/navigation', () => ({ useRouter: () => ({ replace }) }));
vi.mock('../../../features/approvals', () => ({
  ResetRequestsRoute: ({ onSessionEnded }: { onSessionEnded: () => void }) => <button data-testid="route" onClick={onSessionEnded} />,
}));

import ResetRequestsScreen from './page';

describe('reset-requests page file', () => {
  it('shows the route (TC-LGN01-011-J01)', () => {
    expect(render(<ResetRequestsScreen />).getByTestId('route')).toBeTruthy();
  });

  it('opens the Session ended page with this page to return to (TC-LGN01-011-E03)', () => {
    render(<ResetRequestsScreen />).getByTestId('route').click();
    expect(replace).toHaveBeenCalledWith('/session-ended?return_to=%2Freset-requests');
  });
});
