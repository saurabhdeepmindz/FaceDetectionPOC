/**
 * @file     src/app/(public)/set-up-app/page.test.tsx
 * @module   Sign-in
 * @description
 *   Test of the /set-up-app page file.
 *   In plain words: inside the public shell; replaces the page with the one named.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-019
 * @subtask  ST-LGN01-019-FE-01
 */
import { render } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

const replace = vi.fn();
vi.mock('next/navigation', () => ({ useRouter: () => ({ replace }) }));
vi.mock('../../../features/auth/components/SecondFactorSetupRoute', () => ({
  SecondFactorSetupRoute: ({ onDone }: { onDone: (to: string) => void }) => <button data-testid="route" onClick={() => onDone('/tenant/dashboard')} />,
}));

import SetUpAppPage from './page';

describe('set-up-app page file', () => {
  it('shows the route inside the public shell (TC-LGN01-019-J01)', () => {
    const view = render(<SetUpAppPage />);
    expect(view.container.querySelector('.lg .lg-brand')).not.toBeNull();
    expect(view.getByTestId('route')).toBeTruthy();
  });

  it('replaces the page with the one the server named (TC-LGN01-019-J01)', () => {
    const view = render(<SetUpAppPage />);
    view.getByTestId('route').click();
    expect(replace).toHaveBeenCalledWith('/tenant/dashboard');
  });
});
