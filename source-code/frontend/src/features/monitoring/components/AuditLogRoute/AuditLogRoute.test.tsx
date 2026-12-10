/**
 * @file     src/features/monitoring/components/AuditLogRoute/AuditLogRoute.test.tsx
 * @module   Audit log
 * @description
 *   Tests of the Audit Log Viewer route.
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
import { fireEvent, render, screen, waitFor } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

import { AuditLogRoute } from './AuditLogRoute';

const ROW = { check_id: 'req-1', time: '2026-12-08T10:00:00+00:00', key_prefix: 'fdk_a', group: 'g1', call: 'verify', outcome: 'matched', reason_code: null, total_ms: 1, photos: 1 };
const PAGE = { kind: 'ok', page: { rows: [ROW], next_cursor: null, from: '2026-12-02', to: '2026-12-08', retention_days: 92, empty: false } };

describe('AuditLogRoute (TC-TEN07-002-J22)', () => {
  it('shows the rows, opens a check and hands the CSV to the saver', async () => {
    const service = { page: vi.fn().mockResolvedValue(PAGE), detail: vi.fn().mockResolvedValue({ kind: 'ok', detail: { ...ROW, steps: { detect: 4 }, strictness: 'medium', liveness_pass_mark: 0.5 } }), exportCsv: vi.fn().mockResolvedValue({ kind: 'ok', text: 'Time (IST)\r\n', filename: 'f.csv' }) };
    const save = vi.fn();
    render(<AuditLogRoute isViewer={false} onSessionEnded={vi.fn()} service={service} save={save} />);
    fireEvent.click(await screen.findByRole('button', { name: 'Open check req-1' }));
    await screen.findByTestId('log-detail-steps');
    fireEvent.click(screen.getByRole('button', { name: 'Export CSV' }));
    await waitFor(() => expect(save).toHaveBeenCalledWith('Time (IST)\r\n', 'f.csv'));
  });
  it('tells the page when the session has ended', async () => {
    const ended = vi.fn();
    render(<AuditLogRoute isViewer={false} onSessionEnded={ended} service={{ page: vi.fn().mockResolvedValue({ kind: 'session_ended' }), detail: vi.fn(), exportCsv: vi.fn() }} />);
    await waitFor(() => expect(ended).toHaveBeenCalled());
  });
});
