/**
 * @file     src/features/monitoring/components/DashboardRoute/DashboardRoute.test.tsx
 * @module   Tenant dashboard
 * @description
 *   Tests of the Tenant Dashboard route.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN01-003, US-TEN01-004, US-TEN01-008, US-TEN01-009, US-TEN01-013
 * @subtask  ST-TEN01-008-FE-07
 * @contract C-TEN01-03, C-TEN01-04, C-TEN01-05
 */
import { fireEvent, render, screen, waitFor } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

import { DashboardRoute } from './DashboardRoute';

const SUMMARY = {
  from: '2026-12-02', to: '2026-12-08', gate: null,
  tiles: { checks: 90, spoofs_blocked: 3, refused: 10, refused_percent: 10, latency_p95_ms: 180.5, latency_avg_ms: 120, target_ms: 250 },
  outcome_mix: [{ outcome: 'matched', count: 60, share_percent: 60 }, { outcome: 'not_matched', count: 30, share_percent: 30 }, { outcome: 'refused', count: 7, share_percent: 7 }, { outcome: 'spoof', count: 3, share_percent: 3 }],
  reasons: [{ reason: 'FACE_TOO_SMALL', count: 5, share_percent: 50 }, { reason: 'SPOOF_SUSPECTED', count: 3, share_percent: 30 }],
  allowance: { limit: 1000, used: 850, percent: 85 }, has_data: true, tenant_status: 'active',
  gates: [{ id: 'grp_a', name: 'Main gate' }], data_to: '2026-12-08T10:00:00+00:00',
};
const SERIES = { step: 'hour', from: '2026-12-02', to: '2026-12-08', gate: null, target_ms: 250, points: [{ at: '2026-12-08T14:00', checks: 12, avg_ms: 110, p95_ms: 200 }, { at: '2026-12-08T15:00', checks: 8, avg_ms: null, p95_ms: null }], data_to: '2026-12-08T10:00:00+00:00' };

describe('DashboardRoute (TC-TEN01-008-J22)', () => {
  it('shows the tiles, exports a panel and opens the API Keys page when nothing was checked', async () => {
    const service = { summary: vi.fn().mockResolvedValue({ kind: 'ok', summary: SUMMARY }), series: vi.fn().mockResolvedValue({ kind: 'ok', series: SERIES }), exportCsv: vi.fn().mockResolvedValue({ kind: 'ok', text: 'Outcome\r\n', filename: 'f.csv' }) };
    const save = vi.fn();
    render(<DashboardRoute isViewer={false} onSessionEnded={vi.fn()} onOpenKeys={vi.fn()} service={service} save={save} />);
    await screen.findByTestId('dashboard-tiles');
    fireEvent.click(screen.getByRole('button', { name: 'Export CSV: Outcome mix' }));
    await waitFor(() => expect(save).toHaveBeenCalledWith('Outcome\r\n', 'f.csv'));
    const keys = vi.fn();
    const empty = { ...service, summary: vi.fn().mockResolvedValue({ kind: 'ok', summary: { ...SUMMARY, has_data: false } }) };
    render(<DashboardRoute isViewer={false} onSessionEnded={vi.fn()} onOpenKeys={keys} service={empty} />);
    fireEvent.click(await screen.findByRole('button', { name: 'Go to API Keys' }));
    expect(keys).toHaveBeenCalled();
  });
  it('tells the page when the session has ended', async () => {
    const ended = vi.fn();
    render(<DashboardRoute isViewer={false} onSessionEnded={ended} onOpenKeys={vi.fn()} service={{ summary: vi.fn().mockResolvedValue({ kind: 'session_ended' }), series: vi.fn().mockResolvedValue({ kind: 'session_ended' }), exportCsv: vi.fn() }} />);
    await waitFor(() => expect(ended).toHaveBeenCalled());
  });
});
