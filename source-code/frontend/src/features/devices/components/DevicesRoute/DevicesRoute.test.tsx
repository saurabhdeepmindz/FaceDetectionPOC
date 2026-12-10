/**
 * @file     src/features/devices/components/DevicesRoute/DevicesRoute.test.tsx
 * @module   Device registry
 * @description Tests of the Devices screen with a fake service.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-API-10
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-API10-003, US-API10-005
 * @subtask  ST-API10-003-FE-09
 * @contract C-API10-03
 */
import { fireEvent, render, screen, waitFor } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

import { clock, limitOk, nameOk } from '../../constants/devices.constants';
import { DevicesRoute } from './DevicesRoute';

const dev = (over: Record<string, unknown> = {}) => ({ id: 'a', name: 'Front desk', type: 'usb_camera', type_name: 'USB camera on a PC', status: 'pending', created_by: 'ab', created_at: '2026-12-09T10:00:00+00:00', paired_at: null, last_seen_at: null, key_id: null, pairing_expires_at: null, rate_limit_per_minute: null, ...over });
const TYPES = [{ key: 'usb_camera', name: 'USB camera on a PC', tier: 2, photos: 3, infrared: false, credential: 'device_key' }, { key: 'mobile', name: 'Mobile phone', tier: 1, photos: 1, infrared: false, credential: 'device_key' }];
const answer = (items: unknown[], read_only = false) => ({ kind: 'ok', data: { items, types: TYPES, read_only } });
const issued = { kind: 'ok', issued: { device: dev(), code: 'ABCD-2345', expires: '2026-12-09T10:15:00+00:00' } };
const make = (items: unknown[] = [dev()], read_only = false) => ({
  list: vi.fn().mockResolvedValue(answer(items, read_only)),
  register: vi.fn().mockResolvedValue(issued),
  rename: vi.fn().mockResolvedValue({ kind: 'ok', device: dev({ name: 'Gate' }) }),
  revoke: vi.fn().mockResolvedValue({ kind: 'ok', device: dev({ status: 'revoked' }) }),
  newCode: vi.fn().mockResolvedValue(issued),
  setLimit: vi.fn().mockResolvedValue({ kind: 'ok', device: dev({ rate_limit_per_minute: 60 }) }),
});

describe('helpers (TC-API10-003-H01)', () => {
  it('checks names and shows IST', () => {
    expect([nameOk('ab'), nameOk(' a '), nameOk('x'.repeat(81)), nameOk('x'.repeat(80))]).toEqual([true, false, false, true]);
    expect(clock('2026-12-09T10:00:00+00:00')).toBe('2026-12-09 15:30 (IST)');
    expect(clock(null)).toBe('\u2014');
  });
});

describe('limit helper (TC-API10-008-H01)', () => {
  it('accepts whole numbers from 1 to 100000 only', () => {
    expect(['1', ' 60 ', '100000', '0', '100001', '1.5', '-3', 'abc', '', '1e3'].map(limitOk)).toEqual([true, true, true, false, false, false, false, false, false, false]);
  });
});

describe('DevicesRoute (TC-API10-003-J10)', () => {
  it('lists devices as text with their status', async () => {
    render(<DevicesRoute onSessionEnded={vi.fn()} service={make([dev({ name: '<b>x</b>' })]) as never} />);
    const row = await screen.findByTestId('devices-row');
    expect(row.textContent).toContain('<b>x</b>');
    expect(row.querySelector('b')).toBeNull();
    expect(row.textContent).toContain('Waiting to be paired');
    expect(screen.queryByTestId('devices-readonly')).toBeNull();
  });
  it('shows when a device was last seen, in IST, or a dash (TC-API10-006-J10)', async () => {
    render(<DevicesRoute onSessionEnded={vi.fn()} service={make([dev({ status: 'active', last_seen_at: '2026-12-09T10:00:00+00:00' }), dev({ id: 'b' })]) as never} />);
    const seen = await screen.findAllByTestId('devices-last-seen');
    expect(seen.map((c) => c.textContent)).toEqual(['2026-12-09 15:30 (IST)', '—']);
  });
  it('adds a device, shows the code once and forgets it when dismissed', async () => {
    const service = make();
    render(<DevicesRoute onSessionEnded={vi.fn()} service={service as never} />);
    await screen.findByTestId('devices-row');
    fireEvent.change(screen.getByLabelText(/Device name/), { target: { value: 'Gate camera' } });
    fireEvent.click(screen.getByRole('button', { name: 'Add device' }));
    expect((await screen.findByTestId('devices-code')).textContent).toBe('ABCD-2345');
    expect(service.register).toHaveBeenCalledWith('Gate camera', 'usb_camera');
    fireEvent.click(screen.getByRole('button', { name: 'I have noted the code' }));
    expect(screen.queryByTestId('devices-code')).toBeNull();
  });
  it('refuses a short name in the browser without a call', async () => {
    const service = make([]);
    render(<DevicesRoute onSessionEnded={vi.fn()} service={service as never} />);
    expect(await screen.findByTestId('devices-empty')).toBeTruthy();
    fireEvent.change(screen.getByLabelText(/Device name/), { target: { value: 'x' } });
    fireEvent.click(screen.getByRole('button', { name: 'Add device' }));
    expect(await screen.findByText('The name must be 2 to 80 characters.')).toBeTruthy();
    expect(service.register).not.toHaveBeenCalled();
  });
  it('renames, asks a new code, and revokes only after a second click', async () => {
    const service = make();
    render(<DevicesRoute onSessionEnded={vi.fn()} service={service as never} />);
    await screen.findByTestId('devices-row');
    fireEvent.click(screen.getByRole('button', { name: 'Rename' }));
    fireEvent.change(screen.getByTestId('devices-rename-input'), { target: { value: 'Gate' } });
    fireEvent.click(screen.getByRole('button', { name: 'Save' }));
    await waitFor(() => expect(service.rename).toHaveBeenCalledWith('a', 'Gate'));
    fireEvent.click(screen.getByRole('button', { name: 'New code' }));
    await waitFor(() => expect(service.newCode).toHaveBeenCalledWith('a'));
    fireEvent.click(screen.getByRole('button', { name: 'Revoke' }));
    expect(service.revoke).not.toHaveBeenCalled();
    fireEvent.click(screen.getByRole('button', { name: 'Yes, revoke' }));
    await waitFor(() => expect(service.revoke).toHaveBeenCalledWith('a'));
  });
  it('shows a Viewer the table only, and no buttons for a revoked device', async () => {
    render(<DevicesRoute onSessionEnded={vi.fn()} service={make([dev({ status: 'revoked' })], true) as never} />);
    expect(await screen.findByTestId('devices-readonly')).toBeTruthy();
    expect(screen.queryByTestId('devices-add')).toBeNull();
    expect(screen.queryByRole('button', { name: 'Revoke' })).toBeNull();
  });
  it('names a refusal and refreshes when the device is gone', async () => {
    const service = make();
    service.revoke.mockResolvedValue({ kind: 'not_found' });
    render(<DevicesRoute onSessionEnded={vi.fn()} service={service as never} />);
    await screen.findByTestId('devices-row');
    fireEvent.click(screen.getByRole('button', { name: 'Revoke' }));
    fireEvent.click(screen.getByRole('button', { name: 'Yes, revoke' }));
    expect(await screen.findByTestId('devices-problem')).toBeTruthy();
    await waitFor(() => expect(service.list).toHaveBeenCalledTimes(2));
  });
  it('shows forbidden, failed with retry, and tells the page when the session ended', async () => {
    const a = make();
    a.list.mockResolvedValue({ kind: 'forbidden' });
    const r1 = render(<DevicesRoute onSessionEnded={vi.fn()} service={a as never} />);
    expect(await screen.findByTestId('devices-forbidden')).toBeTruthy();
    r1.unmount();
    const b = make();
    b.list.mockResolvedValueOnce({ kind: 'failed' });
    const r2 = render(<DevicesRoute onSessionEnded={vi.fn()} service={b as never} />);
    fireEvent.click(await screen.findByRole('button', { name: 'Try again' }));
    expect(await screen.findByTestId('devices-row')).toBeTruthy();
    r2.unmount();
    const ended = vi.fn();
    const c = make();
    c.list.mockResolvedValue({ kind: 'session_ended' });
    render(<DevicesRoute onSessionEnded={ended} service={c as never} />);
    await waitFor(() => expect(ended).toHaveBeenCalled());
  });
  it('shows the limit of a device or that it follows the account (TC-API10-008-J10)', async () => {
    render(<DevicesRoute onSessionEnded={vi.fn()} service={make([dev({ status: 'active', rate_limit_per_minute: 90 }), dev({ id: 'b', status: 'active' })]) as never} />);
    const cells = await screen.findAllByTestId('devices-limit');
    expect(cells.map((c) => c.textContent)).toEqual(['90 a minute', 'Same as the account']);
  });
  it('sets a limit, refuses a bad number and goes back to the account limit (TC-API10-008-J11)', async () => {
    const service = make([dev({ status: 'active' })]);
    render(<DevicesRoute onSessionEnded={vi.fn()} service={service as never} />);
    fireEvent.click(await screen.findByRole('button', { name: 'Limit' }));
    fireEvent.change(screen.getByTestId('devices-limit-input'), { target: { value: '0' } });
    fireEvent.click(screen.getByRole('button', { name: 'Save' }));
    expect(service.setLimit).not.toHaveBeenCalled();
    expect(await screen.findByText('Enter a whole number from 1 to 100000.')).toBeTruthy();
    fireEvent.change(screen.getByTestId('devices-limit-input'), { target: { value: '60' } });
    fireEvent.click(screen.getByRole('button', { name: 'Save' }));
    await waitFor(() => expect(service.setLimit).toHaveBeenCalledWith('a', 60));
    fireEvent.click(await screen.findByRole('button', { name: 'Limit' }));
    fireEvent.click(screen.getByRole('button', { name: 'Use the account limit' }));
    await waitFor(() => expect(service.setLimit).toHaveBeenLastCalledWith('a', null));
  });
  it('shows no limit button to a Viewer (TC-API10-008-S10)', async () => {
    render(<DevicesRoute onSessionEnded={vi.fn()} service={make([dev({ status: 'active' })], true) as never} />);
    await screen.findByTestId('devices-row');
    expect(screen.queryByRole('button', { name: 'Limit' })).toBeNull();
  });
});

