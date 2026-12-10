/**
 * @file     src/features/monitoring/components/AccuracyRoute/AccuracyRoute.test.tsx
 * @module   Accuracy and speed dashboard
 * @description
 *   Tests of the Accuracy and Speed Dashboard: service answers, statuses, panels, export and refusals.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-10
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN10-001, US-TEN10-009, US-TEN10-010, US-TEN10-012, US-TEN10-013, US-TEN10-014
 * @subtask  ST-TEN10-009-FE-08
 * @contract C-TEN10-01, C-TEN10-02, C-TEN10-03, C-TEN10-04
 */
import { fireEvent, render, screen, waitFor } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

import { AccuracyService } from '../../services/accuracy.service';
import { readEvaluations, readParameters, readSteps } from '../../types/accuracy.types';
import { AccuracyRoute } from './AccuracyRoute';

const SOURCE = { run_id: 1, run_date: '2026-11-10', dataset: '200 labelled pictures', model_version: 'm1', genuine_trials: 200, impostor_trials: 800, attack_trials: 100, bona_fide_trials: 200 };
const ROW = (key: string, status: string, value: number | null = 1) => ({ key, name: key.toUpperCase(), value, unit: '%', target: 'below 3%', status, source: 'measured' });
const PARAMS = { source_line: SOURCE, parameters: [ROW('far', 'met', 0.05), ROW('frr', 'close_to_limit', 2.5), ROW('apcer', 'not_met', 2), ROW('p95_ms', 'not_available', null)], older_than_90_days: false, live_from: '2026-12-02', live_to: '2026-12-08' };
const EVALS = { threshold_curve: [{ x: 0.3, far: 1, frr: 0.5 }, { x: 0.5, far: 0.1, frr: 2 }], spoof_curve: [{ x: 0.4, apcer: 2, bpcer: 1 }], chosen_threshold: 0.42, source_line: SOURCE };
const STEPS = { steps: [{ step: 'capture', avg_ms: 40 }], total_ms: 190 };
const ok = <T,>(data: T) => ({ kind: 'ok' as const, data });
const make = (over: Record<string, unknown> = {}) => ({ parameters: vi.fn().mockResolvedValue(ok(PARAMS)), evaluations: vi.fn().mockResolvedValue(ok(EVALS)), steps: vi.fn().mockResolvedValue(ok(STEPS)), exportCsv: vi.fn().mockResolvedValue({ kind: 'ok', text: 'a\r\n', filename: 'accuracy-steps.csv' }), ...over });

describe('accuracy readers', () => {
  it('accept the full answers and refuse anything else', () => {
    expect(readParameters(PARAMS)?.parameters).toHaveLength(4);
    expect(readParameters({ ...PARAMS, parameters: [{ ...ROW('far', 'bogus') }] })).toBeNull();
    expect(readParameters({ ...PARAMS, source_line: 5 })).toBeNull();
    expect(readParameters({ ...PARAMS, source_line: null })?.source_line).toBeNull();
    expect(readEvaluations(EVALS)?.chosen_threshold).toBe(0.42);
    expect(readEvaluations({ ...EVALS, spoof_curve: [{ x: 1 }] })).toBeNull();
    expect(readSteps(STEPS)?.total_ms).toBe(190);
    expect(readSteps({ steps: [{ step: 1 }], total_ms: 1 })).toBeNull();
  });
});

describe('AccuracyService', () => {
  it('maps answers and refusals, and refuses an unknown panel before any call', async () => {
    const transport = vi.fn().mockResolvedValueOnce({ status: 200, body: PARAMS }).mockResolvedValueOnce({ status: 401, body: null }).mockResolvedValueOnce({ status: 403, body: null }).mockResolvedValueOnce({ status: 200, body: { nope: 1 } }).mockResolvedValueOnce({ status: 429, body: null });
    const s = new AccuracyService(transport);
    expect((await s.parameters()).kind).toBe('ok');
    expect((await s.evaluations()).kind).toBe('session_ended');
    expect((await s.steps()).kind).toBe('forbidden');
    expect((await s.parameters()).kind).toBe('failed');
    expect((await s.exportCsv('steps')).kind).toBe('rate_limited');
    expect((await s.exportCsv('bogus' as never)).kind).toBe('failed');
    expect(transport).toHaveBeenCalledTimes(5);
  });
  it('adds the byte-order mark once and names the file by panel', async () => {
    const s = new AccuracyService(vi.fn().mockResolvedValue({ status: 200, body: '\uFEFFa\r\n' }));
    expect(await s.exportCsv('spoof')).toEqual({ kind: 'ok', text: '\uFEFFa\r\n', filename: 'accuracy-spoof.csv' });
  });
});

describe('AccuracyRoute (TC-TEN10-009-J01)', () => {
  it('shows each status as a word and exports a panel', async () => {
    const service = make();
    const save = vi.fn();
    render(<AccuracyRoute isViewer={false} onSessionEnded={vi.fn()} service={service} save={save} />);
    await screen.findByTestId('accuracy-parameters');
    expect(screen.getByTestId('status-far').textContent).toContain('Met');
    expect(screen.getByTestId('status-frr').textContent).toContain('Close to the limit');
    expect(screen.getByTestId('status-apcer').textContent).toContain('Not met');
    expect(screen.getByTestId('status-p95_ms').textContent).toContain('Not available');
    expect(screen.getByTestId('accuracy-source').textContent).toContain('2026-11-10');
    expect(screen.getByTestId('accuracy-mark')).toBeTruthy();
    expect(screen.getByText('chosen threshold 0.42')).toBeTruthy();
    expect(screen.queryByTestId('accuracy-viewer')).toBeNull();
    fireEvent.click(screen.getByRole('button', { name: 'Export CSV: Speed by step' }));
    await waitFor(() => expect(save).toHaveBeenCalledWith('a\r\n', 'accuracy-steps.csv'));
    expect(service.exportCsv).toHaveBeenCalledWith('steps');
    fireEvent.click(screen.getAllByRole('button', { name: 'Table' })[3]);
    expect(screen.getAllByTestId('accuracy-table-row').length).toBeGreaterThan(0);
  });
  it('shows the empty state, the old-run banner and the viewer line', async () => {
    const none = make({ parameters: vi.fn().mockResolvedValue(ok({ ...PARAMS, source_line: null })), evaluations: vi.fn().mockResolvedValue(ok({ ...EVALS, threshold_curve: [], spoof_curve: [], source_line: null })), steps: vi.fn().mockResolvedValue(ok({ steps: [], total_ms: 0 })) });
    const { unmount } = render(<AccuracyRoute isViewer onSessionEnded={vi.fn()} service={none} />);
    await screen.findByTestId('accuracy-norun');
    expect(screen.getByTestId('accuracy-viewer').textContent).toContain('Viewer');
    expect(screen.getAllByText('No curve yet. It appears with the first evaluation run.')).toHaveLength(2);
    unmount();
    render(<AccuracyRoute isViewer={false} onSessionEnded={vi.fn()} service={make({ parameters: vi.fn().mockResolvedValue(ok({ ...PARAMS, older_than_90_days: true })) })} />);
    expect((await screen.findByTestId('accuracy-old')).textContent).toContain('2026-11-10');
  });
  it('handles a failed read with retry, a refusal and an ended session', async () => {
    const parameters = vi.fn().mockResolvedValueOnce({ kind: 'failed' }).mockResolvedValue(ok(PARAMS));
    render(<AccuracyRoute isViewer={false} onSessionEnded={vi.fn()} service={make({ parameters })} />);
    fireEvent.click(await screen.findByRole('button', { name: 'Try again' }));
    await screen.findByTestId('accuracy-parameters');
    const forbidden = render(<AccuracyRoute isViewer={false} onSessionEnded={vi.fn()} service={make({ steps: vi.fn().mockResolvedValue({ kind: 'forbidden' }) })} />);
    await forbidden.findByTestId('accuracy-forbidden');
    const ended = vi.fn();
    render(<AccuracyRoute isViewer={false} onSessionEnded={ended} service={make({ parameters: vi.fn().mockResolvedValue({ kind: 'session_ended' }) })} />);
    await waitFor(() => expect(ended).toHaveBeenCalled());
  });
  it('shows an export error in the panel that was exported', async () => {
    render(<AccuracyRoute isViewer={false} onSessionEnded={vi.fn()} service={make({ exportCsv: vi.fn().mockResolvedValue({ kind: 'rate_limited' }) })} save={vi.fn()} />);
    await screen.findByTestId('accuracy-parameters');
    fireEvent.click(screen.getByRole('button', { name: 'Export CSV: Parameters against targets' }));
    expect((await screen.findByTestId('accuracy-note-parameters')).textContent).toContain('Too many exports');
    expect(screen.queryByTestId('accuracy-note-steps')).toBeNull();
  });
});
