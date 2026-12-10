/**
 * @file     src/features/users/components/UsersRoute/UsersRoute.test.tsx
 * @module   Users
 * @description
 *   Tests of UsersRoute.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-003
 * @subtask  ST-LGN01-003-FE-05
 * @contract C-LGN01-03
 */
import { fireEvent, render, screen, waitFor } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

import { UsersRoute } from './UsersRoute';

const ID = '11111111-1111-4111-8111-111111111111';
const ROW = {
  id: ID,
  username: 'v@a.example',
  role: 'tenant_viewer',
  status: 'active',
  locked: true,
};

describe('UsersRoute', () => {
  it('loads the list and unlocks on a click (TC-LGN01-003-J30)', async () => {
    const service = {
      list: vi.fn(async () => ({ kind: 'ok' as const, items: [ROW] })),
      unlock: vi.fn(async () => ({ kind: 'unlocked' as const })),
      change: vi.fn(),
      invite: vi.fn(),
      setRole: vi.fn(),
      invitation: vi.fn(),
      remove: vi.fn(),
      resetFactor: vi.fn(),
    };
    render(<UsersRoute variant="tenant" onSessionEnded={vi.fn()} service={service} />);
    await waitFor(() => expect(screen.getByTestId('user-row')).toBeTruthy());
    fireEvent.click(screen.getByRole('button', { name: 'Unlock' }));
    await waitFor(() => expect(screen.getByTestId('unlock-unlocked')).toBeTruthy());
    expect(service.unlock).toHaveBeenCalledWith(ID);
  });

  it('passes an ended session on (TC-LGN01-003-E29)', async () => {
    const ended = vi.fn();
    render(
      <UsersRoute
        variant="platform"
        onSessionEnded={ended}
        service={{
          list: vi.fn(async () => ({ kind: 'session_ended' as const })),
          unlock: vi.fn(),
          change: vi.fn(),
          invite: vi.fn(),
          setRole: vi.fn(),
          invitation: vi.fn(),
          remove: vi.fn(),
          resetFactor: vi.fn(),
        }}
      />,
    );
    await waitFor(() => expect(ended).toHaveBeenCalled());
  });

  it('disables on a click, shows the new state and then Enable (TC-LGN01-004-J22)', async () => {
    const service = {
      list: vi.fn(async () => ({
        kind: 'ok' as const,
        items: [{ ...ROW, locked: false }],
      })),
      unlock: vi.fn(),
      invite: vi.fn(),
      setRole: vi.fn(),
      invitation: vi.fn(),
      remove: vi.fn(),
      resetFactor: vi.fn(),
      change: vi.fn(async () => ({
        kind: 'changed' as const,
        status: 'disabled',
      })),
    };
    render(<UsersRoute variant="tenant" onSessionEnded={vi.fn()} service={service} />);
    await waitFor(() => expect(screen.getByTestId('user-row')).toBeTruthy());
    fireEvent.click(screen.getByRole('button', { name: 'Disable' }));
    await waitFor(() => expect(screen.getByTestId('change-disabled')).toBeTruthy());
    expect(service.change).toHaveBeenCalledWith(ID, 'disable');
    expect(screen.getByRole('button', { name: 'Enable' })).toBeTruthy();
  });

  it('invites from the form and the new person shows in the list (TC-TEN09-002-J27)', async () => {
    const person = {
      id: '22222222-2222-4222-8222-222222222222',
      username: 'n@a.example',
      role: 'tenant_viewer',
      status: 'invited',
      locked: false,
    };
    const service = {
      list: vi.fn(async () => ({
        kind: 'ok' as const,
        items: [{ ...ROW, locked: false }],
      })),
      unlock: vi.fn(),
      change: vi.fn(),
      setRole: vi.fn(),
      invitation: vi.fn(),
      remove: vi.fn(),
      resetFactor: vi.fn(),
      invite: vi.fn(async () => ({ kind: 'invited' as const, person })),
    };
    render(<UsersRoute variant="tenant" onSessionEnded={vi.fn()} service={service} />);
    await waitFor(() => expect(screen.getByTestId('invite-form')).toBeTruthy());
    fireEvent.change(screen.getByLabelText(/E-mail address/), {
      target: { value: 'n@a.example' },
    });
    fireEvent.click(screen.getByRole('button', { name: 'Send invitation' }));
    await waitFor(() => expect(screen.getAllByTestId('user-row')).toHaveLength(2));
    expect(service.invite).toHaveBeenCalledWith('n@a.example', 'tenant_viewer');
    expect(screen.getByTestId('invite-invited')).toBeTruthy();
  });

  it('send again calls the service for that person (TC-TEN09-003-J23)', async () => {
    const service = {
      list: vi.fn(async () => ({
        kind: 'ok' as const,
        items: [{ ...ROW, locked: false, status: 'invited' }],
      })),
      unlock: vi.fn(),
      change: vi.fn(),
      setRole: vi.fn(),
      invite: vi.fn(),
      invitation: vi.fn(async () => ({ kind: 'done' as const })),
      remove: vi.fn(),
      resetFactor: vi.fn(),
    };
    render(<UsersRoute variant="tenant" onSessionEnded={vi.fn()} service={service} />);
    await waitFor(() => expect(screen.getByRole('button', { name: 'Send again' })).toBeTruthy());
    fireEvent.click(screen.getByRole('button', { name: 'Send again' }));
    await waitFor(() => expect(screen.getByTestId('change-sent')).toBeTruthy());
    expect(service.invitation).toHaveBeenCalledWith(ID, 'resend');
  });
});
