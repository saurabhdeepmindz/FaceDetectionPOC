/**
 * @file     src/features/reports/components/ReportJobsPanel/ReportJobsPanel.test.tsx
 * @module   Reports
 * @description  Tests of the report jobs panel.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-API-06
 * @pseudo-source none
 * @lld-synced v0.2
 * @status   built
 * @story    US-API06-013
 * @subtask  ST-API06-013-FE-03
 */
import { fireEvent, render, screen, waitFor } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

import { ReportJobsPanel } from './ReportJobsPanel';

const ID = '3f2b8c1e-5a4d-4e6f-9b0a-1c2d3e4f5a6b';
const job = (state: string) => ({ id: ID, type: 'summary', from: '2026-12-01', to: '2026-12-07', gate: null, state, expires_at: null, rows: 2, scheduled: false, failure: null });
const choice = { type: 'summary', from: '', to: '', gate: '' };
const make = (over: Record<string, unknown> = {}) => ({
  request: vi.fn().mockResolvedValue({ kind: 'ok' }),
  list: vi.fn().mockResolvedValue({ kind: 'ok', jobs: [job('done')] }),
  fetchFile: vi.fn().mockResolvedValue({ kind: 'ok', text: 'Period,x', filename: 'r.csv' }),
  addSchedule: vi.fn().mockResolvedValue({ kind: 'ok' }),
  schedules: vi.fn().mockResolvedValue({ kind: 'ok', schedules: [{ id: ID, type: 'summary', gate: null, every: 'daily', days: 7, next_run: '2026-12-12T20:30:00Z' }] }),
  removeSchedule: vi.fn().mockResolvedValue({ kind: 'ok' }),
  ...over,
});

describe('ReportJobsPanel (TC-API06-013-F02)', () => {
  it('lists jobs and hands a finished report to the saver', async () => {
    const save = vi.fn();
    render(<ReportJobsPanel choice={choice} onSessionEnded={vi.fn()} service={make()} save={save} />);
    expect(await screen.findByTestId('report-job-row')).toBeTruthy();
    fireEvent.click(screen.getByRole('button', { name: 'Download' }));
    await waitFor(() => expect(save).toHaveBeenCalledWith('Period,x', 'r.csv'));
  });
  it('asks for the chosen report to be made later and reloads the list', async () => {
    const service = make();
    render(<ReportJobsPanel choice={choice} onSessionEnded={vi.fn()} service={service} save={vi.fn()} />);
    await screen.findByTestId('report-job-row');
    fireEvent.click(screen.getByRole('button', { name: 'Make this report later' }));
    await waitFor(() => expect(service.request).toHaveBeenCalledWith('summary', '', '', ''));
    await waitFor(() => expect(service.list).toHaveBeenCalledTimes(2));
    expect(screen.getByTestId('report-jobs-note').textContent).toContain('was asked for');
  });
  it('shows too many waiting reports as text and a gone report as text', async () => {
    const service = make({ request: vi.fn().mockResolvedValue({ kind: 'too_many' }), fetchFile: vi.fn().mockResolvedValue({ kind: 'gone' }) });
    render(<ReportJobsPanel choice={choice} onSessionEnded={vi.fn()} service={service} save={vi.fn()} />);
    await screen.findByTestId('report-job-row');
    fireEvent.click(screen.getByRole('button', { name: 'Make this report later' }));
    await waitFor(() => expect(screen.getByTestId('report-jobs-error').textContent).toContain('Too many waiting'));
    fireEvent.click(screen.getByRole('button', { name: 'Download' }));
    await waitFor(() => expect(screen.getByTestId('report-jobs-error').textContent).toContain('no longer available'));
  });
  it('adds and removes a schedule', async () => {
    const service = make();
    render(<ReportJobsPanel choice={choice} onSessionEnded={vi.fn()} service={service} save={vi.fn()} />);
    await screen.findByTestId('report-schedule-row');
    fireEvent.change(screen.getByLabelText('Every'), { target: { value: 'weekly' } });
    fireEvent.change(screen.getByLabelText('Days covered'), { target: { value: '14' } });
    fireEvent.click(screen.getByRole('button', { name: 'Add schedule' }));
    await waitFor(() => expect(service.addSchedule).toHaveBeenCalledWith('summary', 'weekly', 14, ''));
    fireEvent.click(screen.getByRole('button', { name: 'Remove' }));
    await waitFor(() => expect(service.removeSchedule).toHaveBeenCalledWith(ID));
  });
  it('tells the page when the session has ended', async () => {
    const ended = vi.fn();
    render(<ReportJobsPanel choice={choice} onSessionEnded={ended} service={make({ list: vi.fn().mockResolvedValue({ kind: 'session_ended' }) })} save={vi.fn()} />);
    await waitFor(() => expect(ended).toHaveBeenCalled());
  });
});
