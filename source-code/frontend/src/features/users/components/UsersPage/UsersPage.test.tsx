/**
 * @file     src/features/users/components/UsersPage/UsersPage.test.tsx
 * @module   Users
 * @description
 *   Tests of UsersPage.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-003
 * @subtask  ST-LGN01-003-FE-04
 * @contract C-LGN01-03
 */
import { fireEvent, render, screen } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

import { UsersPage } from './UsersPage';
import type { UsersPageProps } from './UsersPage';

const ID = '11111111-1111-4111-8111-111111111111';
const ROW = {
  id: ID,
  username: 'v@a.example',
  role: 'tenant_viewer',
  status: 'active',
  locked: true,
};
const props = (over: Partial<UsersPageProps> = {}): UsersPageProps => ({
  variant: 'tenant',
  state: { kind: 'ready', items: [ROW] },
  unlocks: {},
  changes: {},
  onUnlock: vi.fn(),
  onDisable: vi.fn(),
  onEnable: vi.fn(),
  invite: { kind: 'idle' },
  onInvite: vi.fn(),
  onChangeRole: vi.fn(),
  onResend: vi.fn(),
  onCancelInvitation: vi.fn(),
  onRetry: vi.fn(),
  onRemove: vi.fn(),
  onResetFactor: vi.fn(),
  removed: null,
  ...over,
});

describe('UsersPage', () => {
  it('has its own title for each list (TC-LGN01-003-J26)', () => {
    const a = render(<UsersPage {...props()} />);
    expect(screen.getByRole('heading', { level: 1 }).textContent).toBe('Tenant Users and Roles');
    a.unmount();
    render(<UsersPage {...props({ variant: 'platform' })} />);
    expect(screen.getByRole('heading', { level: 1 }).textContent).toBe('Platform Administrator Users');
  });

  it('the tenant list says what each role may do and the platform list does not (TC-TEN09-014-J01)', () => {
    const a = render(<UsersPage {...props()} />);
    expect(screen.getByTestId('roles-note').textContent).toBe('Roles: Administrator changes settings. Viewer reads Dashboard, Usage, Audit log and Accuracy and speed, and changes nothing; the other menu items are hidden for a Viewer (T-D9).');
    a.unmount();
    render(<UsersPage {...props({ variant: 'platform' })} />);
    expect(screen.queryByTestId('roles-note')).toBeNull();
  });

  it('shows person, role and a Locked mark, and Unlock gives the id (TC-LGN01-003-J27)', () => {
    const p = props();
    render(<UsersPage {...p} />);
    const row = screen.getByTestId('user-row');
    expect(row.textContent).toContain('v@a.example');
    expect(row.textContent).toContain('Tenant Viewer');
    expect(screen.getByText('Locked')).toBeTruthy();
    expect(screen.getAllByRole('columnheader')).toHaveLength(4);
    fireEvent.click(screen.getByRole('button', { name: 'Unlock' }));
    expect(p.onUnlock).toHaveBeenCalledWith(ID);
  });

  it('a person who is not locked has no Unlock and shows the state (TC-LGN01-003-J28)', () => {
    render(
      <UsersPage
        {...props({
          state: { kind: 'ready', items: [{ ...ROW, locked: false }] },
        })}
      />,
    );
    expect(screen.queryByRole('button', { name: 'Unlock' })).toBeNull();
    expect(screen.getByText('Active')).toBeTruthy();
  });

  it('after an unlock the mark and the button go and a note says so (TC-LGN01-003-J29)', () => {
    render(<UsersPage {...props({ unlocks: { [ID]: { kind: 'unlocked' } } })} />);
    expect(screen.queryByText('Locked')).toBeNull();
    expect(screen.queryByRole('button', { name: 'Unlock' })).toBeNull();
    expect(screen.getByTestId('unlock-unlocked').textContent).toContain('Unlocked');
  });

  it('shows a refusal and a busy button (TC-LGN01-003-E27)', () => {
    const a = render(<UsersPage {...props({ unlocks: { [ID]: { kind: 'forbidden' } } })} />);
    expect(screen.getByTestId('unlock-forbidden')).toBeTruthy();
    a.unmount();
    render(<UsersPage {...props({ unlocks: { [ID]: { kind: 'unlocking' } } })} />);
    expect(screen.getByRole('button', { name: 'Unlocking…' })).toBeTruthy();
  });

  it('shows the empty card, loading and a failure with Try again (TC-LGN01-003-E28)', () => {
    const a = render(<UsersPage {...props({ state: { kind: 'ready', items: [] } })} />);
    expect(screen.getByTestId('empty')).toBeTruthy();
    a.unmount();
    const b = render(<UsersPage {...props({ state: { kind: 'loading' } })} />);
    expect(screen.getByTestId('loading')).toBeTruthy();
    b.unmount();
    const p = props({ state: { kind: 'failed' } });
    render(<UsersPage {...p} />);
    fireEvent.click(screen.getByRole('button', { name: 'Try again' }));
    expect(p.onRetry).toHaveBeenCalled();
  });

  it('shows a name as text, never as markup (TC-LGN01-003-S21)', () => {
    render(
      <UsersPage
        {...props({
          state: {
            kind: 'ready',
            items: [{ ...ROW, username: '<img src=x onerror=alert(1)>' }],
          },
        })}
      />,
    );
    expect(document.querySelector('img')).toBeNull();
  });

  it('an active person has Disable that gives the id, and a disabled one has Enable instead (TC-LGN01-004-J20)', () => {
    const p = props({
      state: { kind: 'ready', items: [{ ...ROW, locked: false }] },
    });
    const a = render(<UsersPage {...p} />);
    fireEvent.click(screen.getByRole('button', { name: 'Disable' }));
    expect(p.onDisable).toHaveBeenCalledWith(ID);
    a.unmount();
    const q = props({
      state: {
        kind: 'ready',
        items: [{ ...ROW, locked: false, status: 'disabled' }],
      },
    });
    render(<UsersPage {...q} />);
    expect(screen.getByText('Disabled')).toBeTruthy();
    expect(screen.queryByRole('button', { name: 'Disable' })).toBeNull();
    fireEvent.click(screen.getByRole('button', { name: 'Enable' }));
    expect(q.onEnable).toHaveBeenCalledWith(ID);
  });

  it('a disabled person shows no Locked mark and no Unlock even when a lock is left (TC-LGN01-004-J21)', () => {
    render(
      <UsersPage
        {...props({
          state: { kind: 'ready', items: [{ ...ROW, status: 'disabled' }] },
        })}
      />,
    );
    expect(screen.queryByText('Locked')).toBeNull();
    expect(screen.queryByRole('button', { name: 'Unlock' })).toBeNull();
  });

  it('shows the note of a change and a busy button (TC-LGN01-004-E20)', () => {
    const a = render(<UsersPage {...props({ changes: { [ID]: { kind: 'disabled' } } })} />);
    expect(screen.getByTestId('change-disabled').textContent).toContain('signed out');
    a.unmount();
    const b = render(<UsersPage {...props({ changes: { [ID]: { kind: 'forbidden' } } })} />);
    expect(screen.getByRole('alert').textContent).toContain('may not change');
    b.unmount();
    render(<UsersPage {...props({ changes: { [ID]: { kind: 'working' } } })} />);
    expect(screen.getByRole('button', { name: 'Working…' })).toBeTruthy();
  });

  it('the invite form sends the typed address and the chosen role and shows its note (TC-TEN09-002-J24)', () => {
    const p = props();
    const a = render(<UsersPage {...p} />);
    fireEvent.change(screen.getByLabelText(/E-mail address/), {
      target: { value: ' n@a.example ' },
    });
    fireEvent.click(screen.getByRole('button', { name: 'Send invitation' }));
    expect(p.onInvite).toHaveBeenCalledWith('n@a.example', 'tenant_viewer');
    a.unmount();
    const b = render(<UsersPage {...props({ invite: { kind: 'invited', username: 'n@a.example' } })} />);
    expect(screen.getByTestId('invite-invited').textContent).toContain('n@a.example');
    b.unmount();
    const c = render(<UsersPage {...props({ invite: { kind: 'conflict' } })} />);
    expect(screen.getByRole('alert').textContent).toContain('already has an account');
    c.unmount();
    render(<UsersPage {...props({ invite: { kind: 'inviting' } })} />);
    expect(screen.getByRole('button', { name: 'Sending…' })).toBeTruthy();
  });

  it('an empty address sends nothing and the platform list offers its own roles (TC-TEN09-002-E24)', () => {
    const p = props({ variant: 'platform' });
    render(<UsersPage {...p} />);
    fireEvent.click(screen.getByRole('button', { name: 'Send invitation' }));
    expect(p.onInvite).not.toHaveBeenCalled();
    const options = Array.from(document.querySelectorAll('#invite-role option')).map((o) => o.textContent);
    expect(options).toEqual(['Platform Support', 'Platform Super Administrator']);
  });

  it('a role select per row gives the id and the new role and offers the roles of the same side (TC-TEN09-002-J25)', () => {
    const p = props({
      state: {
        kind: 'ready',
        items: [
          { ...ROW, locked: false },
          {
            ...ROW,
            id: '22222222-2222-4222-8222-222222222222',
            username: 'p@a.example',
            role: 'platform_support',
            locked: false,
          },
        ],
      },
    });
    render(<UsersPage {...p} />);
    const viewerSelect = screen.getByLabelText('Role of v@a.example');
    expect(Array.from(viewerSelect.querySelectorAll('option')).map((o) => o.textContent)).toEqual(['Tenant Viewer', 'Tenant Administrator']);
    fireEvent.change(viewerSelect, { target: { value: 'tenant_admin' } });
    expect(p.onChangeRole).toHaveBeenCalledWith(ID, 'tenant_admin');
    expect(Array.from(screen.getByLabelText('Role of p@a.example').querySelectorAll('option')).map((o) => o.textContent)).toEqual(['Platform Support', 'Platform Super Administrator']);
  });

  it('the note of a role change is a status note (TC-TEN09-002-J26)', () => {
    render(<UsersPage {...props({ changes: { [ID]: { kind: 'role_changed' } } })} />);
    expect(screen.getByTestId('change-role_changed').textContent).toContain('Role changed');
  });

  it('an invited person has Send again and Cancel invitation instead of Disable, and the buttons give the id (TC-TEN09-003-J22)', () => {
    const p = props({
      state: {
        kind: 'ready',
        items: [{ ...ROW, locked: false, status: 'invited' }],
      },
    });
    render(<UsersPage {...p} />);
    expect(screen.getByText('Invited')).toBeTruthy();
    expect(screen.queryByRole('button', { name: 'Disable' })).toBeNull();
    fireEvent.click(screen.getByRole('button', { name: 'Send again' }));
    expect(p.onResend).toHaveBeenCalledWith(ID);
    fireEvent.click(screen.getByRole('button', { name: 'Cancel invitation' }));
    expect(p.onCancelInvitation).toHaveBeenCalledWith(ID);
  });

  it('a tenant administrator who is invited can only be sent again (TC-TEN09-004-J20)', () => {
    render(
      <UsersPage
        {...props({
          state: {
            kind: 'ready',
            items: [
              {
                ...ROW,
                locked: false,
                status: 'invited',
                role: 'tenant_admin',
              },
            ],
          },
        })}
      />,
    );
    expect(screen.getByRole('button', { name: 'Send again' })).toBeTruthy();
    expect(screen.queryByRole('button', { name: 'Cancel invitation' })).toBeNull();
  });

  it('after a cancel the row reads Cancelled with a note and no buttons; the other notes show too (TC-TEN09-004-J21)', () => {
    const items = [{ ...ROW, locked: false, status: 'invited' }];
    const a = render(
      <UsersPage
        {...props({
          state: { kind: 'ready', items },
          changes: { [ID]: { kind: 'cancelled' } },
        })}
      />,
    );
    expect(screen.getByText('Cancelled')).toBeTruthy();
    expect(screen.getByTestId('change-cancelled').textContent).toContain('removed');
    expect(screen.queryByRole('button', { name: 'Send again' })).toBeNull();
    a.unmount();
    const b = render(
      <UsersPage
        {...props({
          state: { kind: 'ready', items },
          changes: { [ID]: { kind: 'sent' } },
        })}
      />,
    );
    expect(screen.getByTestId('change-sent').textContent).toContain('earlier link no longer works');
    b.unmount();
    render(
      <UsersPage
        {...props({
          state: { kind: 'ready', items },
          changes: { [ID]: { kind: 'mail_failed' } },
        })}
      />,
    );
    expect(screen.getByRole('alert').textContent).toContain('earlier link still works');
  });
});

describe('UsersPage remove, reset and read-only', () => {
  const PLATFORM_ROW = { ...ROW, role: 'platform_support', locked: false };

  it('Remove asks first, names the person, and only Yes sends the id and the name (TC-PLT04-013-J22)', () => {
    const onRemove = vi.fn();
    render(<UsersPage {...props({ variant: 'platform', state: { kind: 'ready', items: [PLATFORM_ROW] }, onRemove })} />);
    fireEvent.click(screen.getByRole('button', { name: 'Remove' }));
    expect(onRemove).not.toHaveBeenCalled();
    expect(screen.getByTestId('confirm').textContent).toContain('Remove v@a.example?');
    fireEvent.click(screen.getByRole('button', { name: 'Cancel' }));
    expect(screen.queryByTestId('confirm')).toBeNull();
    fireEvent.click(screen.getByRole('button', { name: 'Remove' }));
    fireEvent.click(screen.getByRole('button', { name: 'Yes, remove' }));
    expect(onRemove).toHaveBeenCalledWith(ID, 'v@a.example');
  });

  it('a tenant list has no Remove, and a tenant viewer has Reset second factor with a confirmation (TC-TEN09-013-J22)', () => {
    const onResetFactor = vi.fn();
    render(<UsersPage {...props({ state: { kind: 'ready', items: [{ ...ROW, locked: false }] }, onResetFactor })} />);
    expect(screen.queryByRole('button', { name: 'Remove' })).toBeNull();
    fireEvent.click(screen.getByRole('button', { name: 'Reset second factor' }));
    expect(screen.getByTestId('confirm').textContent).toContain('sent an e-mail link');
    fireEvent.click(screen.getByRole('button', { name: 'Yes, reset' }));
    expect(onResetFactor).toHaveBeenCalledWith(ID);
  });

  it('an invited or disabled person has no reset and no remove (TC-TEN09-013-J23)', () => {
    render(<UsersPage {...props({ variant: 'platform', state: { kind: 'ready', items: [{ ...PLATFORM_ROW, status: 'invited' }, { ...PLATFORM_ROW, id: '22222222-2222-4222-8222-222222222222', status: 'disabled' }] } })} />);
    expect(screen.queryByRole('button', { name: 'Reset second factor' })).toBeNull();
    expect(screen.getAllByRole('button', { name: 'Remove' })).toHaveLength(1);
  });

  it('View-only Support sees the list and the note and no action, role list or invite form (TC-PLT04-014-J22)', () => {
    render(<UsersPage {...props({ variant: 'platform', state: { kind: 'ready', items: [PLATFORM_ROW], readOnly: true } })} />);
    expect(screen.getByTestId('read-only-note').textContent).toContain('View-only Support');
    expect(screen.getByText('v@a.example')).toBeTruthy();
    expect(screen.queryAllByRole('button')).toHaveLength(0);
    expect(screen.queryAllByRole('combobox')).toHaveLength(0);
    expect(screen.queryByTestId('invite-form')).toBeNull();
  });

  it('says who was removed and the last-Super-Administrator refusal in words (TC-PLT04-013-J23)', () => {
    render(<UsersPage {...props({ variant: 'platform', removed: 'gone@a.example', state: { kind: 'ready', items: [PLATFORM_ROW] }, changes: { [ID]: { kind: 'last_super_admin' } } })} />);
    expect(screen.getByTestId('removed-notice').textContent).toBe('gone@a.example was removed. They can no longer sign in.');
    expect(screen.getByTestId('change-last_super_admin').textContent).toContain('Make another administrator a Super Administrator first');
  });

  it('offers Remove on a tenant Administrator to the platform and explains the last-Administrator refusal (TC-PLT04-017-J10)', () => {
    const TENANT_ADMIN_ROW = { ...ROW, role: 'tenant_admin', locked: false };
    render(<UsersPage {...props({ variant: 'platform', state: { kind: 'ready', items: [TENANT_ADMIN_ROW] }, changes: { [ID]: { kind: 'last_tenant_admin' } } })} />);
    expect(screen.getByRole('button', { name: 'Remove' })).toBeTruthy();
    expect(screen.getByTestId('change-last_tenant_admin').textContent).toContain('Invite another Administrator for this tenant first');
  });
});
