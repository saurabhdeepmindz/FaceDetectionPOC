/**
 * @file     src/features/console/components/ConsoleLayoutRoute/ConsoleLayoutRoute.test.tsx
 * @module   Console
 * @description
 *   Tests of the console layout route.
 *   In plain words: menu by role, ended session, unanswered lookup, Sign out.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-021
 * @subtask  ST-LGN01-021-FE-12
 */
import { act, fireEvent, render, screen, waitFor } from '@testing-library/react';
import { afterEach, describe, expect, it, vi } from 'vitest';

import { sessionStore } from '../../../../store/sessionStore';
import { ConsoleLayoutRoute } from './ConsoleLayoutRoute';

afterEach(() => sessionStore.clear());

const me = (status: number, body: unknown = undefined) => vi.fn(async () => ({ status, body }));

describe('ConsoleLayoutRoute', () => {
  it('asks the role once and shows the menu of that role (TC-LGN01-021-J01)', async () => {
    const ask = me(200, { role: 'tenant_viewer' });
    render(<ConsoleLayoutRoute path="/dashboard" navigate={vi.fn()} whoAmI={ask}><p>page</p></ConsoleLayoutRoute>);
    expect(await screen.findByRole('link', { name: 'Dashboard' })).toBeTruthy();
    expect(screen.queryByRole('link', { name: 'Tenant Users and Roles' })).toBeNull();
    expect(ask).toHaveBeenCalledTimes(1);
    expect(screen.getByText('page')).toBeTruthy();
  });

  it('does not ask when the screen state already holds the role (TC-LGN01-021-J01)', () => {
    sessionStore.set({ role: 'platform_super_admin' });
    const ask = me(200, { role: 'tenant_viewer' });
    render(<ConsoleLayoutRoute path="/platform/overview" navigate={vi.fn()} whoAmI={ask}>x</ConsoleLayoutRoute>);
    expect(ask).not.toHaveBeenCalled();
    expect(screen.getByRole('link', { name: 'Create Tenant' })).toBeTruthy();
  });

  it('an ended session opens Session ended with this page to return to and shows nothing of the page (TC-LGN01-021-E01)', async () => {
    const navigate = vi.fn();
    render(<ConsoleLayoutRoute path="/audit" navigate={navigate} whoAmI={me(401)}><p>secret page</p></ConsoleLayoutRoute>);
    await waitFor(() => expect(navigate).toHaveBeenCalledWith('/session-ended?return_to=%2Faudit'));
    expect(screen.queryByText('secret page')).toBeNull();
  });

  it('a lookup that cannot be answered still shows the frame without a menu (TC-LGN01-021-E02)', async () => {
    render(<ConsoleLayoutRoute path="/dashboard" navigate={vi.fn()} whoAmI={me(0)}><p>page</p></ConsoleLayoutRoute>);
    expect(await screen.findByText('page')).toBeTruthy();
    expect(screen.queryByRole('link', { name: 'Dashboard' })).toBeNull();
  });

  it('Sign out calls the server, clears the state and opens sign-in even when the call fails (TC-LGN01-021-J01)', async () => {
    sessionStore.set({ role: 'tenant_admin' });
    const navigate = vi.fn();
    const transport = vi.fn(async () => {
      throw new Error('down');
    });
    render(<ConsoleLayoutRoute path="/dashboard" navigate={navigate} transport={transport}>x</ConsoleLayoutRoute>);
    await act(async () => {
      fireEvent.click(screen.getByRole('button', { name: 'Sign out' }));
    });
    expect(transport).toHaveBeenCalledWith('/admin/v1/auth/logout', {});
    expect(sessionStore.get()).toBeNull();
    expect(navigate).toHaveBeenCalledWith('/login');
  });
});
