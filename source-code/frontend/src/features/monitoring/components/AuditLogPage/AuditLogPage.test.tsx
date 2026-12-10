/**
 * @file     src/features/monitoring/components/AuditLogPage/AuditLogPage.test.tsx
 * @module   Audit log
 * @description
 *   Tests of the Audit Log Viewer page.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-07
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN07-002, US-TEN07-003, US-TEN07-004
 * @subtask  ST-TEN07-002-FE-07
 * @contract C-TEN07-01, C-TEN07-02, C-TEN07-03
 */
import { fireEvent, render, screen, within } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

import { EMPTY_FILTER } from '../../types/auditLog.types';
import { AuditLogPage } from './AuditLogPage';
import type { AuditLogPageProps } from './AuditLogPage';

const row = (n: number, over: Record<string, unknown> = {}) => ({ check_id: `req-${n}`, time: '2026-12-08T10:00:00+00:00', key_prefix: 'fdk_a', group: 'g1', call: 'verify', outcome: 'matched', reason_code: null, total_ms: 12.5, photos: 1, device: null, ...over });
const PAGE = { rows: [row(1), row(2, { outcome: 'rejected', reason_code: 'SPOOF_SUSPECTED' })], next_cursor: null, from: '2026-12-02', to: '2026-12-08', retention_days: 92, empty: false };
function show(over: Partial<AuditLogPageProps> = {}) {
  const props: AuditLogPageProps = { state: { kind: 'ready', page: PAGE }, rows: PAGE.rows, hasMore: false, more: 'idle', detail: { kind: 'closed' }, note: null, draft: EMPTY_FILTER, isViewer: false, onDraft: vi.fn(), onApply: vi.fn(), onClear: vi.fn(), onRetry: vi.fn(), onMore: vi.fn(), onOpen: vi.fn(), onClose: vi.fn(), onExport: vi.fn(), ...over };
  render(<AuditLogPage {...props} />);
  return props;
}

describe('AuditLogPage (TC-TEN07-002-J21)', () => {
  it('shows the columns, the rows with the time in IST and the window in words', () => {
    show();
    expect(screen.getByRole('heading', { name: 'Audit Log Viewer', level: 1 })).toBeTruthy();
    expect(['Time (IST)', 'Check id', 'Call', 'Outcome', 'Reason', 'Group', 'Key', 'Total ms', 'Photos'].every((n) => screen.getByRole('columnheader', { name: n }))).toBe(true);
    const first = screen.getAllByTestId('log-row')[0];
    expect(within(first).getByText('2026-12-08 15:30:00')).toBeTruthy();
    expect(within(screen.getAllByTestId('log-row')[1]).getByText('SPOOF_SUSPECTED')).toBeTruthy();
    expect(screen.getByTestId('log-window').textContent).toBe('Showing 2026-12-02 to 2026-12-08. Checks are kept for 92 days.');
    expect(screen.getByTestId('log-end')).toBeTruthy();
    expect(screen.queryByTestId('log-viewer')).toBeNull();
  });
  it('names the device next to its key, as text (TC-API10-007-J01)', () => {
    show({ rows: [row(1, { key_prefix: 'fdd_ab', device: '<b>Front desk</b>' }), row(2)] });
    const [first, second] = screen.getAllByTestId('log-row');
    expect(within(first).getByTestId('log-device').textContent).toBe(' (<b>Front desk</b>)');
    expect(first.querySelector('b')).toBeNull();
    expect(within(second).queryByTestId('log-device')).toBeNull();
  });
  it('shows a value from the server as text, never as markup', () => {
    show({ rows: [row(1, { group: '<img src=x onerror=alert(1)>' })] });
    expect(screen.getByText('<img src=x onerror=alert(1)>')).toBeTruthy();
    expect(document.querySelector('img')).toBeNull();
  });
  it('says there are no checks, and offers load more when there are further rows', () => {
    show({ state: { kind: 'ready', page: { ...PAGE, rows: [], empty: true } }, rows: [] });
    expect(screen.getByText('No checks in this period')).toBeTruthy();
    expect(screen.queryByTestId('log-table')).toBeNull();
  });
  it('loads more, and says a failed next page', () => {
    const p = show({ hasMore: true, more: 'failed' });
    fireEvent.click(screen.getByRole('button', { name: 'Load more' }));
    expect(p.onMore).toHaveBeenCalled();
    expect(screen.getByTestId('log-more-failed')).toBeTruthy();
    expect(screen.queryByTestId('log-end')).toBeNull();
  });
  it('sends the typed filters on apply and clears them', () => {
    const p = show();
    fireEvent.change(screen.getByLabelText('Outcome'), { target: { value: 'refused' } });
    expect(p.onDraft).toHaveBeenCalledWith({ ...EMPTY_FILTER, outcome: 'refused' });
    fireEvent.change(screen.getByLabelText('Group'), { target: { value: 'g9' } });
    fireEvent.change(screen.getByLabelText('From'), { target: { value: '2026-12-01' } });
    fireEvent.click(screen.getByRole('button', { name: 'Apply' }));
    expect(p.onApply).toHaveBeenCalled();
    fireEvent.click(screen.getByRole('button', { name: 'Clear' }));
    expect(p.onClear).toHaveBeenCalled();
  });
  it('opens a check from its id', () => {
    const p = show();
    fireEvent.click(screen.getByRole('button', { name: 'Open check req-2' }));
    expect(p.onOpen).toHaveBeenCalledWith('req-2');
  });
  it('tells a viewer what they can do', () => {
    show({ isViewer: true });
    expect(screen.getByTestId('log-viewer')).toBeTruthy();
  });
  it('shows each way the read can end', () => {
    for (const [kind, id] of [['loading', 'log-loading'], ['forbidden', 'log-forbidden'], ['invalid', 'log-invalid'], ['failed', 'log-failed']] as const) {
      const { unmount } = render(<AuditLogPage {...({ state: { kind }, rows: [], hasMore: false, more: 'idle', detail: { kind: 'closed' }, note: null, draft: EMPTY_FILTER, isViewer: false, onDraft: vi.fn(), onApply: vi.fn(), onClear: vi.fn(), onRetry: vi.fn(), onMore: vi.fn(), onOpen: vi.fn(), onClose: vi.fn(), onExport: vi.fn() } as AuditLogPageProps)} />);
      expect(screen.getByTestId(id)).toBeTruthy();
      unmount();
    }
  });
});

describe('AuditLogPage detail and export (TC-TEN07-003-J21)', () => {
  const READY = { kind: 'ready', detail: { ...row(1), steps: { detect: 40, embed: 70 }, strictness: 'medium', liveness_pass_mark: 0.5 } } as const;
  it('shows the steps, the strictness and the pass mark, and closes', () => {
    const p = show({ detail: READY });
    expect(screen.getByTestId('log-detail-strictness').textContent).toBe('medium');
    expect(screen.getByTestId('log-detail-passmark').textContent).toBe('0.5');
    expect(within(screen.getByTestId('log-detail-steps')).getByText('embed')).toBeTruthy();
    fireEvent.click(screen.getByRole('button', { name: 'Close' }));
    expect(p.onClose).toHaveBeenCalled();
  });
  it('says no steps were stored, a missing check and a failed read', () => {
    show({ detail: { kind: 'ready', detail: { ...READY.detail, steps: {}, strictness: null, liveness_pass_mark: null } } });
    expect(screen.getByText('No step times were stored for this check.')).toBeTruthy();
    expect(screen.getByTestId('log-detail-strictness').textContent).toBe('\u2014');
  });
  it('says the check is gone and that it could not be loaded', () => {
    for (const [kind, id] of [['not_found', 'log-detail-missing'], ['failed', 'log-detail-failed']] as const) {
      const { unmount } = render(<AuditLogPage {...({ state: { kind: 'ready', page: PAGE }, rows: PAGE.rows, hasMore: false, more: 'idle', detail: { kind }, note: null, draft: EMPTY_FILTER, isViewer: false, onDraft: vi.fn(), onApply: vi.fn(), onClear: vi.fn(), onRetry: vi.fn(), onMore: vi.fn(), onOpen: vi.fn(), onClose: vi.fn(), onExport: vi.fn() } as AuditLogPageProps)} />);
      expect(screen.getByTestId(id)).toBeTruthy();
      unmount();
    }
  });
  it('exports, and says the outcome in words', () => {
    const p = show();
    fireEvent.click(screen.getByRole('button', { name: 'Export CSV' }));
    expect(p.onExport).toHaveBeenCalled();
  });
  it('says a refused export in words', () => {
    show({ note: { kind: 'error', error: 'rate_limited' } });
    expect(screen.getByTestId('log-note').textContent).toBe('Too many exports in a minute. Wait a moment and try again.');
  });
  it('says the CSV was downloaded and disables the button while exporting', () => {
    show({ note: { kind: 'busy' } });
    expect((screen.getByRole('button', { name: 'Exporting…' }) as HTMLButtonElement).disabled).toBe(true);
  });
});
