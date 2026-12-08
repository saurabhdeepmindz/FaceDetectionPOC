/**
 * @file     src/features/approvals/components/ResetRequestsPage/ResetRequestsPage.test.tsx
 * @module   Approvals
 * @description
 *   Tests of the reset requests page.
 *   In plain words: the table, the empty card, the locked mark, the row outcomes and text-only names.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-011
 * @subtask  ST-LGN01-011-FE-06
 */
import { fireEvent, render, screen } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

import type { OpenRequest } from '../../types/resetRequests.types';
import { ResetRequestsPage } from './ResetRequestsPage';

const ITEM: OpenRequest = { id: '11111111-1111-4111-8111-111111111111', username: 'v@a.example', role: 'tenant_viewer', kind: 'second_factor', requestedAt: '2026-12-08T09:00:00+00:00', expiresAt: '2026-12-15T09:00:00+00:00', locked: false };
const base = { list: { kind: 'ready', items: [ITEM] } as const, rows: {}, onApprove: vi.fn(), onRetry: vi.fn() };

describe('ResetRequestsPage', () => {
  it('shows a row with person, role, what to reset, the times and Approve (TC-LGN01-011-J02)', () => {
    render(<ResetRequestsPage {...base} />);
    const row = screen.getByTestId('request-row');
    expect(row.textContent).toContain('v@a.example');
    expect(row.textContent).toContain('Tenant Viewer');
    expect(row.textContent).toContain('Authenticator app');
    expect(row.textContent).toContain('2026-12-08 09:00 UTC');
    expect(row.textContent).toContain('2026-12-15 09:00 UTC');
    expect(screen.getAllByRole('columnheader')).toHaveLength(6);
  });

  it('gives the id of the row to onApprove (TC-LGN01-011-J01)', () => {
    const onApprove = vi.fn();
    render(<ResetRequestsPage {...base} onApprove={onApprove} />);
    fireEvent.click(screen.getByRole('button', { name: 'Approve' }));
    expect(onApprove).toHaveBeenCalledWith(ITEM.id);
  });

  it('marks a locked account and says a reset does not unlock (TC-LGN01-011-J04)', () => {
    render(<ResetRequestsPage {...base} list={{ kind: 'ready', items: [{ ...ITEM, locked: true }] }} />);
    expect(screen.getByText('Locked').getAttribute('title')).toContain('does not unlock');
  });

  it('shows the empty card, the loading line and the failure with Try again (TC-LGN01-011-J03)', () => {
    const { rerender } = render(<ResetRequestsPage {...base} list={{ kind: 'ready', items: [] }} />);
    expect(screen.getByTestId('empty').textContent).toContain('No open requests');
    rerender(<ResetRequestsPage {...base} list={{ kind: 'loading' }} />);
    expect(screen.getByTestId('loading')).toBeTruthy();
    const onRetry = vi.fn();
    rerender(<ResetRequestsPage {...base} list={{ kind: 'failed' }} onRetry={onRetry} />);
    fireEvent.click(screen.getByRole('button', { name: 'Try again' }));
    expect(onRetry).toHaveBeenCalled();
  });

  it.each([
    ['approved', 'Approved. The link was sent.'],
    ['forbidden', 'You may not approve this request.'],
    ['already_decided', 'This request was already decided.'],
    ['not_found', 'This request is gone.'],
    ['mail_down', 'The mail did not go, so nothing was approved. Try again later.'],
    ['failed', 'Something went wrong. Nothing was approved.'],
  ] as const)('shows the outcome %s on its row (TC-LGN01-011-E02)', (kind, text) => {
    render(<ResetRequestsPage {...base} rows={{ [ITEM.id]: { kind } }} />);
    expect(screen.getByTestId(`row-${kind}`).textContent).toBe(text);
    expect((screen.getByRole('button', { name: 'Approve' }) as HTMLButtonElement).disabled).toBe(kind === 'approved');
  });

  it('is busy while a call runs and prints a name as text only (TC-LGN01-011-S03)', () => {
    const { container } = render(<ResetRequestsPage {...base} list={{ kind: 'ready', items: [{ ...ITEM, username: '<img src=x onerror=alert(1)>' }] }} rows={{ [ITEM.id]: { kind: 'approving' } }} />);
    expect((screen.getByRole('button', { name: 'Approving…' }) as HTMLButtonElement).disabled).toBe(true);
    expect(container.querySelector('img')).toBeNull();
    expect(container.textContent).toContain('<img src=x');
  });
});

describe('ResetRequestsPage unlock', () => {
  const locked = { ...ITEM, locked: true };
  const withLocked = { ...base, list: { kind: 'ready', items: [locked] } as const };

  it('shows Unlock only for a locked person and gives the id to onUnlock (TC-LGN01-003-J05)', () => {
    const onUnlock = vi.fn();
    const first = render(<ResetRequestsPage {...base} onUnlock={onUnlock} />);
    expect(screen.queryByRole('button', { name: 'Unlock' })).toBeNull();
    first.unmount();
    render(<ResetRequestsPage {...withLocked} onUnlock={onUnlock} />);
    fireEvent.click(screen.getByRole('button', { name: 'Unlock' }));
    expect(onUnlock).toHaveBeenCalledWith(ITEM.id);
  });

  it('after an unlock the Locked mark and the Unlock button go and a note says so (TC-LGN01-003-J06)', () => {
    render(<ResetRequestsPage {...withLocked} onUnlock={vi.fn()} unlocks={{ [ITEM.id]: { kind: 'unlocked' } }} />);
    expect(screen.queryByText('Locked')).toBeNull();
    expect(screen.queryByRole('button', { name: 'Unlock' })).toBeNull();
    expect(screen.getByTestId('unlock-unlocked').textContent).toContain('Unlocked');
  });

  it('shows a refusal and a busy button (TC-LGN01-003-E04)', () => {
    const first = render(<ResetRequestsPage {...withLocked} onUnlock={vi.fn()} unlocks={{ [ITEM.id]: { kind: 'forbidden' } }} />);
    expect(screen.getByTestId('unlock-forbidden')).toBeTruthy();
    first.unmount();
    render(<ResetRequestsPage {...withLocked} onUnlock={vi.fn()} unlocks={{ [ITEM.id]: { kind: 'unlocking' } }} />);
    expect(screen.getByRole('button', { name: 'Unlocking…' })).toBeTruthy();
  });
});
