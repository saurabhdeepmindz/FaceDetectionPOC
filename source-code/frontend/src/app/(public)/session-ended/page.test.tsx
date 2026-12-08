/**
 * @file     src/app/(public)/session-ended/page.test.tsx
 * @module   Session
 * @description
 *   Tests of the session-ended page.
 *   In plain words: the notice, the idle figure from the address, and the sign-in link with the page to return to.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-021
 * @subtask  ST-LGN01-021-FE-01
 */
import { fireEvent, render, screen } from '@testing-library/react';
import { beforeEach, describe, expect, it, vi } from 'vitest';

const router = { push: vi.fn(), replace: vi.fn() };
let query = '';
vi.mock('next/navigation', () => ({ useRouter: () => router, useSearchParams: () => new URLSearchParams(query) }));

import SessionEndedPage from './page';

describe('session-ended page', () => {
  beforeEach(() => {
    router.push.mockClear();
    router.replace.mockClear();
    query = '';
  });

  it('shows the notice with the idle figure and signs in again with the page to return to (TC-LGN01-021-J01)', () => {
    query = 'idle_minutes=15&return_to=%2Fplatform%2Ftenants';
    render(<SessionEndedPage />);
    expect(screen.getByText('You were signed out after 15 minutes of inactivity')).toBeTruthy();
    fireEvent.click(screen.getByRole('button', { name: 'Sign in again' }));
    expect(router.replace).toHaveBeenCalledWith('/login?return_to=%2Fplatform%2Ftenants');
  });

  it('drops a return page that leaves the console and a figure that is not a number (TC-LGN01-021-E03)', () => {
    query = 'idle_minutes=abc&return_to=https%3A%2F%2Fevil.example';
    render(<SessionEndedPage />);
    expect(screen.getByText('You were signed out after a period of inactivity')).toBeTruthy();
    fireEvent.click(screen.getByRole('button', { name: 'Sign in again' }));
    expect(router.replace).toHaveBeenCalledWith('/login');
  });
});
