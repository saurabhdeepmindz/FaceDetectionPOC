/**
 * @file     src/features/api-keys/components/KeysPage/KeysPage.test.tsx
 * @module   ApiKeys
 * @description
 *   Tests of KeysPage.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-05
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN05-001, US-TEN05-002, US-TEN05-003
 * @subtask  ST-TEN05-001-FE-04
 * @contract C-TEN05-01
 */
import { fireEvent, render, screen, waitFor } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

import { KeysPage } from './KeysPage';
import type { KeysPageProps } from './KeysPage';

const ID = 'fdk_abcdefgh1234';
const ROW = { key_id: ID, label: 'Gate <b>1</b>', scopes: ['enroll', 'recognize'], status: 'active', created_at: '2026-12-08T10:00:00Z', last_used_at: null, revoked_at: null };
const MADE = { key_id: ID, key: `${ID}.secretpart`, label: 'Gate', scopes: ['enroll'] };
const props = (over: Partial<KeysPageProps> = {}): KeysPageProps => ({ state: { kind: 'ready', items: [ROW] }, createOutcome: { kind: 'idle' }, created: null, revokes: {}, onCreate: vi.fn(), onRevoke: vi.fn(), onCloseSecret: vi.fn(), onRetry: vi.fn(), ...over });

describe('KeysPage', () => {
  it('shows the list with the label as text and no key (TC-TEN05-001-J23)', () => {
    render(<KeysPage {...props()} />);
    const row = screen.getByTestId('key-row');
    expect(row.textContent).toContain('Gate <b>1</b>');
    expect(row.querySelector('b')).toBeNull();
    expect(row.textContent).toContain(ID);
    expect(row.textContent).toContain('Enrolment, Recognition');
    expect(row.textContent).toContain('Never');
    expect(screen.getAllByRole('columnheader')).toHaveLength(7);
  });

  it('shows the empty, loading and failed states (TC-TEN05-001-E23)', () => {
    const a = render(<KeysPage {...props({ state: { kind: 'ready', items: [] } })} />);
    expect(screen.getByTestId('empty')).toBeTruthy();
    a.unmount();
    const b = render(<KeysPage {...props({ state: { kind: 'loading' } })} />);
    expect(screen.getByTestId('loading')).toBeTruthy();
    b.unmount();
    const p = props({ state: { kind: 'failed' } });
    const c = render(<KeysPage {...p} />);
    fireEvent.click(screen.getByRole('button', { name: 'Try again' }));
    expect(p.onRetry).toHaveBeenCalled();
    c.unmount();
    render(<KeysPage {...props({ state: { kind: 'forbidden' } })} />);
    expect(screen.getByTestId('keys-forbidden')).toBeTruthy();
  });

  it('makes a key from the label and the chosen scopes (TC-TEN05-002-J23)', () => {
    const p = props();
    render(<KeysPage {...p} />);
    fireEvent.change(screen.getByLabelText(/^Label/), { target: { value: '  Gate  ' } });
    fireEvent.click(screen.getByLabelText('Recognition'));
    fireEvent.click(screen.getByRole('button', { name: 'Make key' }));
    expect(p.onCreate).toHaveBeenCalledWith('Gate', ['enroll']);
  });

  it('sends nothing without a label or without a scope (TC-TEN05-002-E24)', () => {
    const p = props();
    render(<KeysPage {...p} />);
    fireEvent.click(screen.getByRole('button', { name: 'Make key' }));
    fireEvent.change(screen.getByLabelText(/^Label/), { target: { value: 'Gate' } });
    fireEvent.click(screen.getByLabelText('Enrolment'));
    fireEvent.click(screen.getByLabelText('Recognition'));
    fireEvent.click(screen.getByRole('button', { name: 'Make key' }));
    expect(p.onCreate).not.toHaveBeenCalled();
  });

  it.each(['invalid', 'forbidden', 'failed'] as const)('shows a refused make: %s (TC-TEN05-002-E25)', (kind) => {
    render(<KeysPage {...props({ createOutcome: { kind } })} />);
    expect(screen.getByTestId(`key-${kind}`)).toBeTruthy();
  });

  it('shows the whole key once with its warning and closes on I have saved it (TC-TEN05-002-J24)', () => {
    const p = props({ created: MADE });
    render(<KeysPage {...p} />);
    expect(screen.getByTestId('new-key').textContent).toBe(MADE.key);
    expect(screen.getByTestId('key-secret-warning').textContent).toContain('only once');
    fireEvent.click(screen.getByRole('button', { name: 'I have saved it' }));
    expect(p.onCloseSecret).toHaveBeenCalled();
  });

  it('copies the key and says so, or says the copy failed (TC-TEN05-002-J25)', async () => {
    const writeText = vi.fn(async () => undefined);
    Object.assign(navigator, { clipboard: { writeText } });
    const a = render(<KeysPage {...props({ created: MADE })} />);
    fireEvent.click(screen.getByRole('button', { name: 'Copy key' }));
    await waitFor(() => expect(screen.getByRole('button', { name: 'Copied' })).toBeTruthy());
    expect(writeText).toHaveBeenCalledWith(MADE.key);
    a.unmount();
    Object.assign(navigator, { clipboard: { writeText: vi.fn(async () => { throw new Error('no'); }) } });
    render(<KeysPage {...props({ created: MADE })} />);
    fireEvent.click(screen.getByRole('button', { name: 'Copy key' }));
    await waitFor(() => expect(screen.getByTestId('key-copy-failed')).toBeTruthy());
  });

  it('asks before it revokes, and Keep it asks nothing of the server (TC-TEN05-003-J23)', () => {
    const p = props();
    render(<KeysPage {...p} />);
    fireEvent.click(screen.getByRole('button', { name: 'Revoke' }));
    expect(p.onRevoke).not.toHaveBeenCalled();
    fireEvent.click(screen.getByRole('button', { name: 'Keep it' }));
    expect(screen.getByRole('button', { name: 'Revoke' })).toBeTruthy();
    fireEvent.click(screen.getByRole('button', { name: 'Revoke' }));
    fireEvent.click(screen.getByRole('button', { name: 'Yes, revoke' }));
    expect(p.onRevoke).toHaveBeenCalledWith(ID);
  });

  it('a revoked key has no Revoke and shows its state (TC-TEN05-003-J24)', () => {
    render(<KeysPage {...props({ state: { kind: 'ready', items: [{ ...ROW, status: 'revoked', revoked_at: '2026-12-08T11:00:00Z' }] } })} />);
    expect(screen.queryByRole('button', { name: 'Revoke' })).toBeNull();
    expect(screen.getByText('Revoked')).toBeTruthy();
  });

  it.each([['revoked', 'revoke-revoked'], ['forbidden', 'revoke-forbidden'], ['conflict', 'revoke-conflict'], ['failed', 'revoke-failed']] as const)('shows the revoke outcome %s (TC-TEN05-003-E24)', (kind, id) => {
    render(<KeysPage {...props({ revokes: { [ID]: { kind } } })} />);
    expect(screen.getByTestId(id)).toBeTruthy();
  });
});
