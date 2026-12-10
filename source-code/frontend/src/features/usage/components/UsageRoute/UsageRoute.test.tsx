/**
 * @file     src/features/usage/components/UsageRoute/UsageRoute.test.tsx
 * @module   Tenant usage
 * @description
 *   Tests of the usage route.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-08
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN08-001, US-TEN08-002
 * @subtask  ST-TEN08-001-FE-07
 * @contract C-TEN08-01, C-TEN08-02
 */
import { fireEvent, render, screen, waitFor } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

import { UsageRoute } from './UsageRoute';

const REPORT = { month: '2026-12', allowance: 10, checks_used: 1, photos: 1, share_percent: 10, limit_reached: false, warning_80: false, empty: false, oldest_month: '2026-10', days: [{ day: '2026-12-08', checks: 1, photos: 1 }] };

describe('UsageRoute (TC-TEN08-001-J22)', () => {
  it('shows the page, exports and hands the file to the saver', async () => {
    const service = { report: vi.fn().mockResolvedValue({ kind: 'ok', report: REPORT }), exportCsv: vi.fn().mockResolvedValue({ kind: 'ok', text: 'day,checks,photos\r\n', filename: 'f.csv' }) };
    const save = vi.fn();
    render(<UsageRoute isViewer={false} onSessionEnded={vi.fn()} service={service} save={save} />);
    await screen.findByTestId('usage-used');
    fireEvent.click(screen.getByRole('button', { name: 'Export CSV' }));
    await waitFor(() => expect(save).toHaveBeenCalledWith('day,checks,photos\r\n', 'f.csv'));
  });
  it('tells the page when the session has ended', async () => {
    const ended = vi.fn();
    render(<UsageRoute isViewer={false} onSessionEnded={ended} service={{ report: vi.fn().mockResolvedValue({ kind: 'session_ended' }), exportCsv: vi.fn() }} />);
    await waitFor(() => expect(ended).toHaveBeenCalled());
  });
});
