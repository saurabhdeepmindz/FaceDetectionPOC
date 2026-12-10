/**
 * @file     src/features/monitoring/components/PolicyChangesSection/PolicyChangesSection.test.tsx
 * @module   Audit log
 * @description
 *   Tests of the policy-change section.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-06
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN06-004
 * @subtask  ST-TEN06-004-FE-05
 */
import { fireEvent, render, screen, waitFor } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

import { PolicyChangesSection } from './PolicyChangesSection';

const ROW = { at: '2026-12-08T09:30:00+00:00', by: 'asha@example.com', field: 'match_threshold', old: '0.6', new: '0.7' };
const svc = (r: unknown) => ({ list: vi.fn().mockResolvedValue(r) }) as never;

describe('PolicyChangesSection (TC-TEN06-004-F03)', () => {
  it('shows who changed which value, from what to what, and when', async () => {
    render(<PolicyChangesSection onSessionEnded={vi.fn()} service={svc({ kind: 'ok', list: { months: 12, items: [ROW, { ...ROW, by: null, field: 'unknown_field', old: null }] } })} />);
    await waitFor(() => expect(screen.getAllByTestId('policy-change-row').length).toBe(2));
    const first = screen.getAllByTestId('policy-change-row')[0].textContent;
    expect(first).toContain('2026-12-08 09:30');
    expect(first).toContain('asha@example.com');
    expect(first).toContain('Match strictness');
    expect(first).toContain('0.6');
    expect(first).toContain('0.7');
    const second = screen.getAllByTestId('policy-change-row')[1].textContent;
    expect(second).toContain('An account that no longer exists');
    expect(second).toContain('unknown_field');
  });
  it('says so when nothing was changed', async () => {
    render(<PolicyChangesSection onSessionEnded={vi.fn()} service={svc({ kind: 'ok', list: { months: 12, items: [] } })} />);
    expect((await screen.findByTestId('policy-changes-empty')).textContent).toContain('last 12 months');
  });
  it('says forbidden, and offers Try again after a failure', async () => {
    const { unmount } = render(<PolicyChangesSection onSessionEnded={vi.fn()} service={svc({ kind: 'forbidden' })} />);
    expect(await screen.findByTestId('policy-changes-forbidden')).toBeTruthy();
    unmount();
    const list = vi.fn().mockResolvedValueOnce({ kind: 'failed' }).mockResolvedValue({ kind: 'ok', list: { months: 12, items: [] } });
    render(<PolicyChangesSection onSessionEnded={vi.fn()} service={{ list } as never} />);
    fireEvent.click(await screen.findByRole('button', { name: 'Try again' }));
    expect(await screen.findByTestId('policy-changes-empty')).toBeTruthy();
  });
  it('tells the page when the session ended', async () => {
    const ended = vi.fn();
    render(<PolicyChangesSection onSessionEnded={ended} service={svc({ kind: 'session_ended' })} />);
    await waitFor(() => expect(ended).toHaveBeenCalled());
  });
});
