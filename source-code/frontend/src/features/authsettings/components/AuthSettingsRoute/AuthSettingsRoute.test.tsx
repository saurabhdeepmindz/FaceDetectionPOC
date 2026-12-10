/**
 * @file     src/features/authsettings/components/AuthSettingsRoute/AuthSettingsRoute.test.tsx
 * @module   Sign-in settings
 * @description
 *   Tests of the Sign-in Settings route and page.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-005
 * @subtask  ST-LGN01-005-FE-07
 * @contract C-LGN01-05
 */
import { fireEvent, render, screen, waitFor } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

import { AuthSettingsRoute } from './AuthSettingsRoute';

const LOCK = { name: 'lock_limit', label: 'Wrong tries before an account is locked', value: 5, default: 5, min: 3, max: 20 };
const IDLE = { name: 'idle_minutes', label: 'Idle minutes before a session ends', value: 15, default: 15, min: 5, max: 60 };
const answer = (over: Record<string, unknown> = {}) => ({ kind: 'ok', data: { items: [LOCK, IDLE], read_only: false, changed: [], ...over } });
const make = (read = answer()) => ({ read: vi.fn().mockResolvedValue(read), change: vi.fn().mockResolvedValue(answer({ items: [{ ...LOCK, value: 8 }, IDLE], changed: ['lock_limit'] })) });

describe('AuthSettingsRoute (TC-LGN01-005-J10)', () => {
  it('shows both settings with their ranges and the built-in value', async () => {
    render(<AuthSettingsRoute onSessionEnded={vi.fn()} service={make() as never} />);
    expect(((await screen.findByTestId('auth-setting-lock_limit')) as HTMLInputElement).value).toBe('5');
    expect((screen.getByTestId('auth-setting-idle_minutes') as HTMLInputElement).value).toBe('15');
    expect(screen.getByText('A whole number from 3 to 20. The built-in value is 5.')).toBeTruthy();
  });
  it('sends only the number that changed and says it was saved (TC-LGN01-005-J11)', async () => {
    const service = make();
    render(<AuthSettingsRoute onSessionEnded={vi.fn()} service={service as never} />);
    fireEvent.change(await screen.findByTestId('auth-setting-lock_limit'), { target: { value: '8' } });
    fireEvent.click(screen.getByRole('button', { name: 'Save' }));
    await waitFor(() => expect(service.change).toHaveBeenCalledWith({ lock_limit: 8 }));
    expect((await screen.findByTestId('auth-settings-saved')).textContent).toContain('Saved');
    expect((screen.getByTestId('auth-setting-lock_limit') as HTMLInputElement).value).toBe('8');
  });
  it('refuses a number outside the range before it asks, and asks nothing when nothing changed (TC-LGN01-005-J12)', async () => {
    const service = make();
    render(<AuthSettingsRoute onSessionEnded={vi.fn()} service={service as never} />);
    fireEvent.change(await screen.findByTestId('auth-setting-idle_minutes'), { target: { value: '61' } });
    fireEvent.click(screen.getByRole('button', { name: 'Save' }));
    expect(await screen.findByText('Enter a whole number from 5 to 60.')).toBeTruthy();
    fireEvent.change(screen.getByTestId('auth-setting-idle_minutes'), { target: { value: '15' } });
    fireEvent.click(screen.getByRole('button', { name: 'Save' }));
    expect(service.change).not.toHaveBeenCalled();
  });
  it('puts the built-in values back in the boxes (TC-LGN01-005-J13)', async () => {
    render(<AuthSettingsRoute onSessionEnded={vi.fn()} service={make(answer({ items: [{ ...LOCK, value: 9 }, { ...IDLE, value: 40 }] })) as never} />);
    fireEvent.click(await screen.findByRole('button', { name: 'Back to the built-in values' }));
    expect((screen.getByTestId('auth-setting-lock_limit') as HTMLInputElement).value).toBe('5');
    expect((screen.getByTestId('auth-setting-idle_minutes') as HTMLInputElement).value).toBe('15');
  });
  it('is read only for Support: boxes off and no save button (TC-LGN01-005-S10)', async () => {
    render(<AuthSettingsRoute onSessionEnded={vi.fn()} service={make(answer({ read_only: true })) as never} />);
    expect(((await screen.findByTestId('auth-setting-lock_limit')) as HTMLInputElement).disabled).toBe(true);
    expect(screen.getByTestId('auth-settings-readonly')).toBeTruthy();
    expect(screen.queryByRole('button', { name: 'Save' })).toBeNull();
  });
  it('shows a server refusal and ends the session on 401 (TC-LGN01-005-J14)', async () => {
    const service = make();
    service.change.mockResolvedValue({ kind: 'invalid' });
    const ended = vi.fn();
    render(<AuthSettingsRoute onSessionEnded={ended} service={service as never} />);
    fireEvent.change(await screen.findByTestId('auth-setting-lock_limit'), { target: { value: '9' } });
    fireEvent.click(screen.getByRole('button', { name: 'Save' }));
    expect((await screen.findByTestId('auth-settings-error')).textContent).toContain('did not accept');
    service.change.mockResolvedValue({ kind: 'session_ended' });
    fireEvent.click(screen.getByRole('button', { name: 'Save' }));
    await waitFor(() => expect(ended).toHaveBeenCalled());
  });
  it('shows the failed and forbidden states (TC-LGN01-005-J15)', async () => {
    const { unmount } = render(<AuthSettingsRoute onSessionEnded={vi.fn()} service={make({ kind: 'forbidden' } as never) as never} />);
    expect(await screen.findByTestId('auth-settings-forbidden')).toBeTruthy();
    unmount();
    render(<AuthSettingsRoute onSessionEnded={vi.fn()} service={make({ kind: 'failed' } as never) as never} />);
    expect(await screen.findByTestId('auth-settings-failed')).toBeTruthy();
  });
});
