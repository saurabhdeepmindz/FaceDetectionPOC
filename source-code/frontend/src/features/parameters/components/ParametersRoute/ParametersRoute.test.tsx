/**
 * @file     src/features/parameters/components/ParametersRoute/ParametersRoute.test.tsx
 * @module   Tenant parameters
 * @description
 *   Tests of the Parameters route and page.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-05
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT05-003, US-PLT05-004, US-PLT05-006, US-PLT05-008
 * @subtask  ST-PLT05-003-FE-07
 * @contract C-PLT05-03, C-PLT05-04, C-PLT05-05, C-PLT05-07
 */
import { fireEvent, render, screen, waitFor } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

import { ParametersRoute } from './ParametersRoute';

const REQ = { id: 5, key: 'dashboard_default_days', old_value: 7, new_value: 14, reason: 'Longer view', state: 'waiting', origin: 'tenant', requested_by: 'ab***@x.com', requested_at: '2026-12-08T10:00:00+00:00', decided_by: null, decided_at: null, decision_note: null };
const ITEM = { key: 'dashboard_default_days', name: 'Days shown by the Dashboard at first', unit: 'days', default: 7, min: 1, max: 92, safe: null, value: 7, source: 'default', waiting: null, last_decision: null };
const SAFE = { key: 'export_row_limit', name: 'Rows in one CSV export', unit: 'rows', default: 100000, min: 1000, max: 100000, safe: 'down', value: 100000, source: 'default', waiting: null, last_decision: null };
const STRICT = { key: 'min_face_px', name: 'Smallest face (pixels)', unit: 'pixels', default: 80, min: 40, max: 300, safe: null, value: 80, source: 'default', waiting: null, last_decision: null };

const make = (items: unknown[], readOnly = false, notices: unknown[] = []) => ({
  list: vi.fn().mockResolvedValue({ kind: 'ok', data: { items, read_only: readOnly, notices } }),
  ask: vi.fn().mockResolvedValue({ kind: 'ok', request: REQ }),
  withdraw: vi.fn().mockResolvedValue({ kind: 'ok' }),
  dismiss: vi.fn().mockResolvedValue({ kind: 'ok' }),
});

describe('ParametersRoute (TC-PLT05-003-J01)', () => {
  it('lists the catalogue without the four strictness values and points to their page', async () => {
    render(<ParametersRoute onSessionEnded={vi.fn()} service={make([ITEM, SAFE, STRICT]) as never} />);
    expect(await screen.findByTestId('parameter-dashboard_default_days')).toBeTruthy();
    expect(screen.getByTestId('parameter-export_row_limit')).toBeTruthy();
    expect(screen.queryByTestId('parameter-min_face_px')).toBeNull();
    expect(screen.getByText(/Match Strictness and Policy page/)).toBeTruthy();
  });
  it('asks for a change only when the value is good and the reason has 3 characters', async () => {
    const service = make([ITEM]);
    render(<ParametersRoute onSessionEnded={vi.fn()} service={service as never} />);
    fireEvent.click(await screen.findByRole('button', { name: 'Ask for a change' }));
    const send = screen.getByRole('button', { name: 'Send for approval' }) as HTMLButtonElement;
    expect(send.disabled).toBe(true);
    fireEvent.change(screen.getByTestId('value-dashboard_default_days'), { target: { value: '200' } });
    expect(screen.getByTestId('value-error-dashboard_default_days').textContent).toBe('Choose a value from 1 to 92.');
    fireEvent.change(screen.getByTestId('value-dashboard_default_days'), { target: { value: '14' } });
    fireEvent.change(screen.getByTestId('reason-dashboard_default_days'), { target: { value: 'ab' } });
    expect(send.disabled).toBe(true);
    fireEvent.change(screen.getByTestId('reason-dashboard_default_days'), { target: { value: 'Longer view' } });
    expect(send.disabled).toBe(false);
    fireEvent.click(send);
    await waitFor(() => expect(service.ask).toHaveBeenCalledWith('dashboard_default_days', 14, 'Longer view'));
    await waitFor(() => expect(screen.getByTestId('note-dashboard_default_days').textContent).toContain('The request was sent'));
  });
  it('shows a waiting request with its reason as text and withdraws it', async () => {
    const service = make([{ ...ITEM, waiting: { ...REQ, reason: '<b>Longer</b> view' } }]);
    render(<ParametersRoute onSessionEnded={vi.fn()} service={service as never} />);
    const waiting = await screen.findByTestId('waiting-dashboard_default_days');
    expect(waiting.textContent).toContain('<b>Longer</b> view');
    expect(waiting.querySelector('b')).toBeNull();
    expect(screen.queryByRole('button', { name: 'Ask for a change' })).toBeNull();
    fireEvent.click(screen.getByRole('button', { name: 'Withdraw' }));
    await waitFor(() => expect(service.withdraw).toHaveBeenCalledWith(5));
  });
  it('shows the last decision with the note of the platform administrator', async () => {
    const decided = { ...REQ, state: 'rejected', decided_by: 'Platform administrator', decided_at: '2026-12-08T12:00:00+00:00', decision_note: 'Not now' };
    render(<ParametersRoute onSessionEnded={vi.fn()} service={make([{ ...ITEM, last_decision: decided }]) as never} />);
    const text = (await screen.findByTestId('decision-dashboard_default_days')).textContent ?? '';
    expect(text).toContain('Last decision: rejected (14)');
    expect(text).toContain('Not now');
  });
  it('lets a Viewer read but not ask or withdraw', async () => {
    render(<ParametersRoute onSessionEnded={vi.fn()} service={make([{ ...ITEM, waiting: REQ }, SAFE], true) as never} />);
    expect(await screen.findByTestId('parameters-viewer')).toBeTruthy();
    expect(screen.queryByRole('button', { name: 'Ask for a change' })).toBeNull();
    expect(screen.queryByRole('button', { name: 'Withdraw' })).toBeNull();
  });
  it('shows a refused request in words', async () => {
    const service = { ...make([ITEM]), ask: vi.fn().mockResolvedValue({ kind: 'conflict' }) };
    render(<ParametersRoute onSessionEnded={vi.fn()} service={service as never} />);
    fireEvent.click(await screen.findByRole('button', { name: 'Ask for a change' }));
    fireEvent.change(screen.getByTestId('value-dashboard_default_days'), { target: { value: '14' } });
    fireEvent.change(screen.getByTestId('reason-dashboard_default_days'), { target: { value: 'Longer view' } });
    fireEvent.click(screen.getByRole('button', { name: 'Send for approval' }));
    await waitFor(() => expect(screen.getByTestId('note-dashboard_default_days').textContent).toContain('already waiting'));
  });
  it('shows each way the read can end and tells the page when the session has ended', async () => {
    for (const [kind, id] of [['forbidden', 'parameters-forbidden'], ['failed', 'parameters-failed']] as const) {
      const { unmount } = render(<ParametersRoute onSessionEnded={vi.fn()} service={{ ...make([]), list: vi.fn().mockResolvedValue({ kind }) } as never} />);
      expect(await screen.findByTestId(id)).toBeTruthy();
      unmount();
    }
    const ended = vi.fn();
    render(<ParametersRoute onSessionEnded={ended} service={{ ...make([]), list: vi.fn().mockResolvedValue({ kind: 'session_ended' }) } as never} />);
    await waitFor(() => expect(ended).toHaveBeenCalled());
  });

  it('shows the decision on a request as a notice with the note, and dismisses it (TC-PLT05-009-J10)', async () => {
    const decided = { ...REQ, state: 'rejected', decided_by: 'Platform administrator', decided_at: '2026-12-09T10:00:00+00:00', decision_note: 'Not now <b>x</b>' };
    const service = make([ITEM], false, [decided]);
    render(<ParametersRoute onSessionEnded={vi.fn()} service={service as never} />);
    const notice = await screen.findByTestId('parameters-notice');
    expect(notice.textContent).toContain('was rejected on 2026-12-09 15:30 (IST) by Platform administrator');
    expect(notice.textContent).toContain('Not now <b>x</b>');
    expect(notice.querySelector('b')).toBeNull();
    fireEvent.click(screen.getByRole('button', { name: 'Got it' }));
    await waitFor(() => expect(service.dismiss).toHaveBeenCalledWith(5));
  });
  it('says an expired request ran out and shows no notice when there is none (TC-PLT05-009-J11)', async () => {
    const service = make([ITEM], false, [{ ...REQ, state: 'expired', decided_by: null, decided_at: '2026-12-09T10:00:00+00:00' }]);
    const { unmount } = render(<ParametersRoute onSessionEnded={vi.fn()} service={service as never} />);
    expect((await screen.findByTestId('parameters-notice')).textContent).toContain('it ran out after 14 days without a decision');
    unmount();
    render(<ParametersRoute onSessionEnded={vi.fn()} service={make([ITEM]) as never} />);
    await screen.findByTestId('parameter-dashboard_default_days');
    expect(screen.queryByTestId('parameters-notices')).toBeNull();
  });
});
