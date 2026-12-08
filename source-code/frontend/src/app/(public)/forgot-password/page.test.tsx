/**
 * @file     src/app/(public)/forgot-password/page.test.tsx
 * @module   Sign-in
 * @description
 *   Tests of the forgot-password page file.
 *   In plain words: it shows the route inside the public shell and goes back to the login page.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-020
 * @subtask  ST-LGN01-020-FE-01
 */
import { render } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

const push = vi.fn();
let kind: string | null = null;
vi.mock('next/navigation', () => ({ useRouter: () => ({ push }), useSearchParams: () => ({ get: () => kind }) }));
vi.mock('../../../features/auth/components/ForgotPasswordRoute', () => ({
  ForgotPasswordRoute: ({ onBack, initialKind }: { onBack: () => void; initialKind?: string }) => <button data-testid="route" data-kind={initialKind ?? ''} onClick={onBack} />,
}));

import ForgotPasswordPage from './page';

describe('forgot-password page file', () => {
  it('shows the route inside the public shell (TC-LGN01-020-J01)', () => {
    const view = render(<ForgotPasswordPage />);
    expect(view.container.querySelector('.lg .lg-brand')).not.toBeNull();
    expect(view.getByTestId('route').getAttribute('data-kind')).toBe('');
  });

  it('reads a known kind from the address and ignores another (TC-LGN01-020-J03)', () => {
    kind = 'second_factor';
    expect(render(<ForgotPasswordPage />).getByTestId('route').getAttribute('data-kind')).toBe('second_factor');
    kind = 'sms';
    expect(render(<ForgotPasswordPage />).getAllByTestId('route').pop()?.getAttribute('data-kind')).toBe('');
  });

  it('goes back to the login page (TC-LGN01-020-J04)', () => {
    render(<ForgotPasswordPage />).getAllByTestId('route')[0].click();
    expect(push).toHaveBeenCalledWith('/login');
  });
});
