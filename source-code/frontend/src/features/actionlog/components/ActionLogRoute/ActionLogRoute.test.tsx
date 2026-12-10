/**
 * @file     src/features/actionlog/components/ActionLogRoute/ActionLogRoute.test.tsx
 * @module   Platform action log
 * @description
 *   Tests of the Action Log route, page and hook.
 * * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-04
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT04-007
 * @subtask  ST-PLT04-007-FE-01
 * @contract C-PLT04-07
 */
import { fireEvent, render, screen, waitFor } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

import { filterOk } from '../../hooks/useActionLog';
import { ActionLogRoute } from './ActionLogRoute';

const ROW = { id: 9, at: '2026-12-08T10:00:00+00:00', by: 'ab***@x.com', action: 'role_changed', target: 'cd***@y.com', result: 'success' };
const page = (items: unknown[], next: number | null = null) => ({ kind: 'ok', page: { items, next_before: next } });
const make = (items: unknown[] = [ROW], next: number | null = null) => ({ read: vi.fn().mockResolvedValue(page(items, next)) });

describe('filterOk (TC-PLT04-007-H01)', () => {
  it('accepts empty and well-formed dates in order only', () => {
    expect(filterOk({})).toBe(true);
    expect(filterOk({ from: '2026-12-01', to: '2026-12-08' })).toBe(true);
    expect(filterOk({ from: '2026-12-09', to: '2026-12-08' })).toBe(false);
    expect(filterOk({ from: '1 Dec' })).toBe(false);
  });
});

describe('ActionLogRoute (TC-PLT04-007-J01)', () => {
  it('shows who did what to whom and when in IST, as text', async () => {
    render(<ActionLogRoute isSupport={false} onSessionEnded={vi.fn()} service={make([{ ...ROW, action: '<b>role</b>' }]) as never} />);
    const row = await screen.findByTestId('action-log-row');
    expect(row.textContent).toContain('2026-12-08 15:30 (IST)');
    expect(row.textContent).toContain('ab***@x.com');
    expect(row.textContent).toContain('<b>role</b>');
    expect(row.querySelector('b')).toBeNull();
    expect(screen.queryByTestId('action-log-readonly')).toBeNull();
  });
  it('tells Support that the log is read only', async () => {
    render(<ActionLogRoute isSupport onSessionEnded={vi.fn()} service={make() as never} />);
    expect(await screen.findByTestId('action-log-readonly')).toBeTruthy();
  });
  it('applies a filter, refuses a badly ordered one in the browser, and shows an empty period', async () => {
    const service = make();
    render(<ActionLogRoute isSupport={false} onSessionEnded={vi.fn()} service={service as never} />);
    await screen.findByTestId('action-log-row');
    fireEvent.change(screen.getByTestId('al-from'), { target: { value: '2026-12-09' } });
    fireEvent.change(screen.getByTestId('al-to'), { target: { value: '2026-12-01' } });
    fireEvent.click(screen.getByRole('button', { name: 'Show' }));
    expect(await screen.findByTestId('action-log-bad-filter')).toBeTruthy();
    expect(service.read).toHaveBeenCalledTimes(1);
    service.read.mockResolvedValue(page([]));
    fireEvent.change(screen.getByTestId('al-from'), { target: { value: '2026-12-01' } });
    fireEvent.change(screen.getByTestId('al-to'), { target: { value: '2026-12-08' } });
    fireEvent.click(screen.getByRole('button', { name: 'Show' }));
    expect(await screen.findByTestId('action-log-empty')).toBeTruthy();
    expect(service.read).toHaveBeenLastCalledWith({ from: '2026-12-01', to: '2026-12-08' });
  });
  it('adds the next page after the rows already shown', async () => {
    const service = make([ROW], 9);
    render(<ActionLogRoute isSupport={false} onSessionEnded={vi.fn()} service={service as never} />);
    await screen.findByTestId('action-log-row');
    service.read.mockResolvedValue(page([{ ...ROW, id: 8 }]));
    fireEvent.click(screen.getByRole('button', { name: 'Show more' }));
    await waitFor(() => expect(screen.getAllByTestId('action-log-row')).toHaveLength(2));
    expect(service.read).toHaveBeenLastCalledWith({}, 9);
  });
  it('shows each way the read can end, retries, and tells the page when the session has ended', async () => {
    for (const [kind, id] of [['forbidden', 'action-log-forbidden'], ['invalid', 'action-log-refused'], ['failed', 'action-log-failed']] as const) {
      const { unmount } = render(<ActionLogRoute isSupport={false} onSessionEnded={vi.fn()} service={{ read: vi.fn().mockResolvedValue({ kind }) } as never} />);
      expect(await screen.findByTestId(id)).toBeTruthy();
      unmount();
    }
    const thrown = { read: vi.fn().mockRejectedValueOnce(new Error('x')).mockResolvedValue(page([ROW])) };
    render(<ActionLogRoute isSupport={false} onSessionEnded={vi.fn()} service={thrown as never} />);
    fireEvent.click(await screen.findByRole('button', { name: 'Try again' }));
    expect(await screen.findByTestId('action-log-row')).toBeTruthy();
    const ended = vi.fn();
    render(<ActionLogRoute isSupport={false} onSessionEnded={ended} service={{ read: vi.fn().mockResolvedValue({ kind: 'session_ended' }) } as never} />);
    await waitFor(() => expect(ended).toHaveBeenCalled());
  });
});
