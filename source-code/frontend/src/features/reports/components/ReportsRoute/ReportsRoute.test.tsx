/**
 * @file     src/features/reports/components/ReportsRoute/ReportsRoute.test.tsx
 * @module   Reports
 * @description
 *   Tests of the reports route.
 *   In plain words: tests only.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-API-06
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-API06-001
 * @subtask  ST-API06-001-FE-05
 * @contract C-API06-01
 */
import { fireEvent, render, screen, waitFor } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

import { ReportsRoute } from './ReportsRoute';

describe('ReportsRoute (TC-API06-001-F02)', () => {
  it('asks with the chosen type and period and hands the file to the saver', async () => {
    const download = vi.fn().mockResolvedValue({ kind: 'ok', text: 'Period,x\r\n', filename: 'r.csv' });
    const save = vi.fn();
    render(<ReportsRoute onSessionEnded={vi.fn()} service={{ download, gates: vi.fn().mockResolvedValue([{ id: 'grp_aaa', name: 'Main gate' }]) }} save={save} />);
    fireEvent.change(screen.getByLabelText('Report'), { target: { value: 'refusals_by_reason' } });
    fireEvent.change(screen.getByLabelText('From'), { target: { value: '2026-12-01' } });
    await screen.findByRole('option', { name: 'Main gate' });
    fireEvent.change(screen.getByLabelText('Gate'), { target: { value: 'grp_aaa' } });
    fireEvent.click(screen.getByRole('button', { name: 'Download CSV' }));
    await waitFor(() => expect(save).toHaveBeenCalledWith('Period,x\r\n', 'r.csv'));
    expect(download).toHaveBeenCalledWith('refusals_by_reason', '2026-12-01', '', 'grp_aaa');
    expect(screen.getByTestId('reports-note').textContent).toContain('The report was downloaded.');
  });
  it('shows each refusal as text and saves nothing', async () => {
    const save = vi.fn();
    for (const [kind, text] of [['rate_limited', 'Too many reports'], ['forbidden', 'for the tenant Administrator'], ['invalid', 'at most 31 days'], ['failed', 'could not be made']] as const) {
      const { unmount } = render(<ReportsRoute onSessionEnded={vi.fn()} service={{ download: vi.fn().mockResolvedValue({ kind }), gates: vi.fn().mockResolvedValue([]) }} save={save} />);
      fireEvent.click(screen.getByRole('button', { name: 'Download CSV' }));
      await waitFor(() => expect(screen.getByTestId('reports-note').textContent).toContain(text));
      unmount();
    }
    expect(save).not.toHaveBeenCalled();
  });
  it('tells the page when the session has ended', async () => {
    const ended = vi.fn();
    render(<ReportsRoute onSessionEnded={ended} service={{ download: vi.fn().mockResolvedValue({ kind: 'session_ended' }), gates: vi.fn().mockResolvedValue([]) }} />);
    fireEvent.click(screen.getByRole('button', { name: 'Download CSV' }));
    await waitFor(() => expect(ended).toHaveBeenCalled());
  });
});
