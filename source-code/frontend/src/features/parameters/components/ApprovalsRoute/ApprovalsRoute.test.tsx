/**
 * @file     src/features/parameters/components/ApprovalsRoute/ApprovalsRoute.test.tsx
 * @module   Tenant parameters
 * @description
 *   Tests of the Parameter Approvals route and page.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-05
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT05-006, US-PLT05-007
 * @subtask  ST-PLT05-003-FE-07
 * @contract C-PLT05-03, C-PLT05-04, C-PLT05-05, C-PLT05-07
 */
import { fireEvent, render, screen, waitFor } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

import { ApprovalsRoute } from './ApprovalsRoute';

const REQ = { id: 5, key: 'dashboard_default_days', old_value: 7, new_value: 14, reason: 'Longer view', state: 'waiting', origin: 'tenant', requested_by: 'ab***@x.com', requested_at: '2026-12-08T10:00:00+00:00', decided_by: null, decided_at: null, decision_note: null };
const ITEM = { key: 'dashboard_default_days', name: 'Days shown by the Dashboard at first', unit: 'days', default: 7, min: 1, max: 92, safe: null, value: 7, source: 'default', waiting: null, last_decision: null };
const SAFE = { key: 'export_row_limit', name: 'Rows in one CSV export', unit: 'rows', default: 100000, min: 1000, max: 100000, safe: 'down', value: 100000, source: 'default', waiting: null, last_decision: null };
const STRICT = { key: 'min_face_px', name: 'Smallest face (pixels)', unit: 'pixels', default: 80, min: 40, max: 300, safe: null, value: 80, source: 'default', waiting: null, last_decision: null };

const ROW = { ...REQ, tenant: 'Alpha Co', tenant_id: 't-1', days_waiting: 2 };
const make = (items: unknown[] = [ROW], readOnly = false) => ({
  queue: vi.fn().mockResolvedValue({ kind: 'ok', data: { items, next_before: null, read_only: readOnly } }),
  approve: vi.fn().mockResolvedValue({ kind: 'ok', request: { ...REQ, state: 'approved' } }),
  reject: vi.fn().mockResolvedValue({ kind: 'ok', request: { ...REQ, state: 'rejected' } }),
});

describe('ApprovalsRoute (TC-PLT05-006-J01)', () => {
  it('shows the waiting request with the tenant, the change, the reason and the waiting days', async () => {
    render(<ApprovalsRoute onSessionEnded={vi.fn()} service={make() as never} />);
    const row = await screen.findByTestId('approval-row');
    expect(row.textContent).toContain('Alpha Co');
    expect(row.textContent).toContain('Days shown by the Dashboard at first');
    expect(row.textContent).toContain('7 to 14');
    expect(row.textContent).toContain('Longer view');
    expect(row.textContent).toContain('waiting 2 days');
  });
  it('shows the strictness thresholds as decimals', async () => {
    render(<ApprovalsRoute onSessionEnded={vi.fn()} service={make([{ ...ROW, key: 'match_threshold_pct', old_value: 42, new_value: 50 }]) as never} />);
    expect((await screen.findByTestId('approval-row')).textContent).toContain('0.42 to 0.50');
  });
  it('approves with an optional note', async () => {
    const service = make();
    render(<ApprovalsRoute onSessionEnded={vi.fn()} service={service as never} />);
    fireEvent.change(await screen.findByTestId('note-input-5'), { target: { value: 'fine' } });
    fireEvent.click(screen.getByRole('button', { name: 'Approve' }));
    await waitFor(() => expect(service.approve).toHaveBeenCalledWith(5, 'fine'));
    await waitFor(() => expect(screen.getByTestId('row-note-5').textContent).toContain('Approved'));
  });
  it('rejects only with a reason of 3 characters', async () => {
    const service = make();
    render(<ApprovalsRoute onSessionEnded={vi.fn()} service={service as never} />);
    const reject = (await screen.findByRole('button', { name: 'Reject' })) as HTMLButtonElement;
    expect(reject.disabled).toBe(true);
    fireEvent.change(screen.getByTestId('note-input-5'), { target: { value: 'No' } });
    expect(reject.disabled).toBe(true);
    fireEvent.change(screen.getByTestId('note-input-5'), { target: { value: 'Not now' } });
    expect(reject.disabled).toBe(false);
    fireEvent.click(reject);
    await waitFor(() => expect(service.reject).toHaveBeenCalledWith(5, 'Not now'));
  });
  it('shows the refusal of a decision on its row', async () => {
    const service = { ...make(), approve: vi.fn().mockResolvedValue({ kind: 'conflict' }) };
    render(<ApprovalsRoute onSessionEnded={vi.fn()} service={service as never} />);
    fireEvent.click(await screen.findByRole('button', { name: 'Approve' }));
    await waitFor(() => expect(screen.getByTestId('row-error-5').textContent).toContain('already decided'));
  });
  it('lets Support read and hides the buttons', async () => {
    render(<ApprovalsRoute onSessionEnded={vi.fn()} service={make([ROW], true) as never} />);
    expect(await screen.findByTestId('approvals-readonly')).toBeTruthy();
    expect(screen.queryByRole('button', { name: 'Approve' })).toBeNull();
  });
  it('shows a decided request without buttons, an empty list, and the filter choice', async () => {
    const service = make([{ ...ROW, state: 'approved', decided_by: 'Super One', decided_at: '2026-12-08T12:00:00+00:00', decision_note: 'fine' }]);
    render(<ApprovalsRoute onSessionEnded={vi.fn()} service={service as never} />);
    const row = await screen.findByTestId('approval-row');
    expect(row.textContent).toContain('Approved');
    expect(row.textContent).toContain('Super One');
    expect(screen.queryByRole('button', { name: 'Approve' })).toBeNull();
    service.queue.mockResolvedValue({ kind: 'ok', data: { items: [], next_before: null, read_only: false } });
    fireEvent.change(screen.getByTestId('approvals-filter'), { target: { value: 'rejected' } });
    await waitFor(() => expect(service.queue).toHaveBeenCalledWith('rejected'));
    expect(await screen.findByTestId('approvals-empty')).toBeTruthy();
  });
  it('shows each way the read can end and tells the page when the session has ended', async () => {
    for (const [kind, id] of [['forbidden', 'approvals-forbidden'], ['failed', 'approvals-failed']] as const) {
      const { unmount } = render(<ApprovalsRoute onSessionEnded={vi.fn()} service={{ ...make(), queue: vi.fn().mockResolvedValue({ kind }) } as never} />);
      expect(await screen.findByTestId(id)).toBeTruthy();
      unmount();
    }
    const ended = vi.fn();
    render(<ApprovalsRoute onSessionEnded={ended} service={{ ...make(), queue: vi.fn().mockResolvedValue({ kind: 'session_ended' }) } as never} />);
    await waitFor(() => expect(ended).toHaveBeenCalled());
  });
});
