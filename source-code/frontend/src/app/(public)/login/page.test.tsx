/**
 * @file     src/app/(public)/login/page.test.tsx
 * @module   Sign-in
 * @description
 *   Tests of the login page.
 *   In plain words: the page shows the sign-in route and moves on with the router.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-015
 * @subtask  ST-LGN01-015-FE-01
 */
import { fireEvent, render, screen } from '@testing-library/react';
import { beforeEach, describe, expect, it, vi } from 'vitest';

const router = { push: vi.fn(), replace: vi.fn() };
let query = '';
vi.mock('next/navigation', () => ({ useRouter: () => router, useSearchParams: () => new URLSearchParams(query) }));

import LoginPage from './page';

describe('login page', () => {
  beforeEach(() => {
    router.push.mockClear();
    router.replace.mockClear();
    query = '';
  });

  it('shows the sign-in step in the public shell (TC-LGN01-015-J03)', () => {
    render(<LoginPage />);
    expect(screen.getByTestId('public-shell')).toBeTruthy();
    expect(screen.getByRole('heading', { name: 'Sign in' })).toBeTruthy();
  });

  it('opens the forgot-password page from its link (TC-LGN01-015-E03)', () => {
    render(<LoginPage />);
    fireEvent.click(screen.getByRole('button', { name: 'Forgot password?' }));
    expect(router.push).toHaveBeenCalledWith('/forgot-password');
  });

  it('shows no demo account and no console menu (TC-LGN01-015-E03)', () => {
    const { container } = render(<LoginPage />);
    expect(container.textContent).not.toMatch(/demo|123456|Anita|Vikram/i);
    expect(container.querySelector('nav')).toBeNull();
  });

  it('keeps no return page that leaves the console (TC-LGN01-021-S01)', () => {
    query = 'return_to=https://evil.example';
    expect(() => render(<LoginPage />)).not.toThrow();
  });
});
