/**
 * @file     src/features/policy/components/GroupLimitsPanel/GroupLimitsPanel.test.tsx
 * @module   Match policy
 * @description  Tests of the group limits panel.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-API-04
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-API04-003, US-API04-004
 * @subtask  ST-API04-004-FE-04
 */
import { fireEvent, render, screen, waitFor } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

import { GroupLimitsPanel } from './GroupLimitsPanel';

const STANDARD = { min_height_pct: 18, min_height_px: 80, max_centre_offset_pct: 32, max_yaw: 22, max_pitch: 22, max_roll: 20, dominance_ratio: 1.8, min_confidence: 0.72 };
const RANGES = Object.fromEntries(Object.keys(STANDARD).map((k) => [k, { min: 5, max: 45 }]));
const view = (groups: unknown[]) => ({ kind: 'ok', view: { groups, standard: STANDARD, ranges: RANGES } });
const GATE = { group_id: 'gate-a', limits: { max_yaw: 30 }, updated_by: 'user-1234567', updated_at: '2026-12-11T10:00:00+00:00' };
const make = (over: Record<string, unknown> = {}) => ({
  read: vi.fn().mockResolvedValue(view([GATE])),
  save: vi.fn().mockResolvedValue({ kind: 'ok' }),
  reset: vi.fn().mockResolvedValue({ kind: 'ok' }),
  ...over,
});

describe('GroupLimitsPanel (TC-API04-003-F11)', () => {
  it('lists the groups with their own limits and shows the standard value and range for each box', async () => {
    render(<GroupLimitsPanel onSessionEnded={vi.fn()} service={make()} />);
    expect((await screen.findByTestId('group-limits-row')).textContent).toContain('gate-a');
    expect(screen.getAllByText(/Standard 22/).length).toBeGreaterThan(0);
    expect(screen.getAllByText(/Allowed 5 to 45/).length).toBe(8);
  });
  it('says so when no group has limits', async () => {
    render(<GroupLimitsPanel onSessionEnded={vi.fn()} service={make({ read: vi.fn().mockResolvedValue(view([])) })} />);
    expect(await screen.findByText(/No group has limits of its own/)).toBeTruthy();
  });
  it('saves only the boxes that are filled in, then reloads', async () => {
    const service = make();
    render(<GroupLimitsPanel onSessionEnded={vi.fn()} service={service} />);
    await screen.findByTestId('group-limits-row');
    fireEvent.change(screen.getByLabelText(/Group \(as used/), { target: { value: 'gate-b' } });
    fireEvent.change(screen.getByLabelText(/Head turned left or right/), { target: { value: '28' } });
    fireEvent.click(screen.getByRole('button', { name: 'Save limits' }));
    await waitFor(() => expect(service.save).toHaveBeenCalledWith('gate-b', { max_yaw: 28 }));
    await waitFor(() => expect(service.read).toHaveBeenCalledTimes(2));
    expect(screen.getByTestId('group-limits-note').textContent).toContain('gate-b');
  });
  it('does not call the server with nothing entered, and keeps Save off for a bad group name', async () => {
    const service = make();
    render(<GroupLimitsPanel onSessionEnded={vi.fn()} service={service} />);
    await screen.findByTestId('group-limits-row');
    const save = screen.getByRole('button', { name: 'Save limits' }) as HTMLButtonElement;
    expect(save.disabled).toBe(true);
    fireEvent.change(screen.getByLabelText(/Group \(as used/), { target: { value: 'gate-b' } });
    fireEvent.click(save);
    await waitFor(() => expect(screen.getByTestId('group-limits-error').textContent).toContain('at least one limit'));
    expect(service.save).not.toHaveBeenCalled();
  });
  it('fills the boxes from a group to edit it, and resets a group to the standard values', async () => {
    const service = make();
    render(<GroupLimitsPanel onSessionEnded={vi.fn()} service={service} />);
    await screen.findByTestId('group-limits-row');
    fireEvent.click(screen.getByRole('button', { name: 'Edit' }));
    expect((screen.getByLabelText(/Head turned left or right/) as HTMLInputElement).value).toBe('30');
    fireEvent.click(screen.getByRole('button', { name: 'Use the standard values' }));
    await waitFor(() => expect(service.reset).toHaveBeenCalledWith('gate-a'));
    await waitFor(() => expect(screen.getByTestId('group-limits-note').textContent).toContain('standard values again'));
  });
  it('shows a refused value as text that points at the ranges, and ends the session on 401', async () => {
    const onSessionEnded = vi.fn();
    const service = make({ save: vi.fn().mockResolvedValue({ kind: 'invalid' }) });
    const { unmount } = render(<GroupLimitsPanel onSessionEnded={onSessionEnded} service={service} />);
    await screen.findByTestId('group-limits-row');
    fireEvent.change(screen.getByLabelText(/Group \(as used/), { target: { value: 'g' } });
    fireEvent.change(screen.getByLabelText(/Head turned left or right/), { target: { value: '90' } });
    fireEvent.click(screen.getByRole('button', { name: 'Save limits' }));
    await waitFor(() => expect(screen.getByTestId('group-limits-error').textContent).toContain('Nothing was saved'));
    unmount();
    render(<GroupLimitsPanel onSessionEnded={onSessionEnded} service={make({ read: vi.fn().mockResolvedValue({ kind: 'session_ended' }) })} />);
    await waitFor(() => expect(onSessionEnded).toHaveBeenCalled());
  });
});
