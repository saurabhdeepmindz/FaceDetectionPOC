/**
 * @file     src/features/monitoring/services/kpis.service.test.ts
 * @module   Tenant dashboard
 * @description
 *   Tests of the dashboard service.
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
import { describe, expect, it, vi } from 'vitest';

import { KpisService } from './kpis.service';
import { EMPTY_KPI_FILTER } from '../types/kpis.types';

const SUMMARY = {
  from: '2026-12-02', to: '2026-12-08', gate: null,
  tiles: { checks: 90, spoofs_blocked: 3, refused: 10, refused_percent: 10, latency_p95_ms: 180.5, latency_avg_ms: 120, target_ms: 250 },
  outcome_mix: [{ outcome: 'matched', count: 60, share_percent: 60 }, { outcome: 'not_matched', count: 30, share_percent: 30 }, { outcome: 'refused', count: 7, share_percent: 7 }, { outcome: 'spoof', count: 3, share_percent: 3 }],
  reasons: [{ reason: 'FACE_TOO_SMALL', count: 5, share_percent: 50 }, { reason: 'SPOOF_SUSPECTED', count: 3, share_percent: 30 }],
  allowance: { limit: 1000, used: 850, percent: 85 }, has_data: true, tenant_status: 'active',
  gates: [{ id: 'grp_a', name: 'Main gate' }], data_to: '2026-12-08T10:00:00+00:00',
};
const SERIES = { step: 'hour', from: '2026-12-02', to: '2026-12-08', gate: null, target_ms: 250, points: [{ at: '2026-12-08T14:00', checks: 12, avg_ms: 110, p95_ms: 200 }, { at: '2026-12-08T15:00', checks: 8, avg_ms: null, p95_ms: null }], data_to: '2026-12-08T10:00:00+00:00' };
const svc = (status: number, body: unknown) => {
  const t = vi.fn().mockResolvedValue({ status, body });
  return { service: new KpisService(t), t };
};

describe('KpisService (TC-TEN01-003-F02)', () => {
  it('reads the summary and the series with no filter and with every filter; sends no tenant', async () => {
    const a = svc(200, SUMMARY);
    expect((await a.service.summary(EMPTY_KPI_FILTER)).kind).toBe('ok');
    expect(a.t).toHaveBeenCalledWith('/admin/v1/kpis', 'json');
    await a.service.summary({ from: '2026-12-01', to: '2026-12-08', gate: 'grp_a' });
    expect(a.t).toHaveBeenLastCalledWith('/admin/v1/kpis?from=2026-12-01&to=2026-12-08&gate=grp_a', 'json');
    const b = svc(200, SERIES);
    expect((await b.service.series(EMPTY_KPI_FILTER)).kind).toBe('ok');
    expect(b.t).toHaveBeenCalledWith('/admin/v1/kpis/series', 'json');
  });
  it('refuses a badly written filter or metric without a call', async () => {
    const a = svc(200, SUMMARY);
    expect(await a.service.summary({ ...EMPTY_KPI_FILTER, from: '8 Dec' })).toEqual({ kind: 'invalid' });
    expect(await a.service.series({ ...EMPTY_KPI_FILTER, gate: 'a b' })).toEqual({ kind: 'invalid' });
    expect(await a.service.exportCsv('errors' as never, EMPTY_KPI_FILTER)).toEqual({ kind: 'invalid' });
    expect(a.t).not.toHaveBeenCalled();
  });
  it('turns each status into its own kind', async () => {
    for (const [status, kind] of [[400, 'invalid'], [401, 'session_ended'], [403, 'forbidden'], [429, 'rate_limited'], [500, 'failed'], [0, 'failed']] as const) {
      expect((await svc(status, undefined).service.summary(EMPTY_KPI_FILTER)).kind).toBe(kind);
      expect((await svc(status, undefined).service.series(EMPTY_KPI_FILTER)).kind).toBe(kind);
    }
    expect((await svc(200, { nonsense: true }).service.summary(EMPTY_KPI_FILTER)).kind).toBe('failed');
    expect((await svc(200, { nonsense: true }).service.series(EMPTY_KPI_FILTER)).kind).toBe('failed');
  });
  it('asks for the csv of a panel, keeps the BOM and names the file', async () => {
    const a = svc(200, 'Outcome,Count,Share %\r\n');
    expect(await a.service.exportCsv('outcome', { ...EMPTY_KPI_FILTER, from: '2026-12-01', to: '2026-12-08' })).toEqual({ kind: 'ok', text: '\uFEFFOutcome,Count,Share %\r\n', filename: 'dashboard-outcome-2026-12-01-2026-12-08.csv' });
    expect(a.t).toHaveBeenCalledWith('/admin/v1/kpis/series?from=2026-12-01&to=2026-12-08&metric=outcome&format=csv', 'csv');
    expect((await svc(200, 'x').service.exportCsv('reason', EMPTY_KPI_FILTER) as { filename: string }).filename).toBe('dashboard-reason-last-7-days.csv');
    expect((await svc(200, '').service.exportCsv('reason', EMPTY_KPI_FILTER)).kind).toBe('failed');
    for (const [status, kind] of [[429, 'rate_limited'], [403, 'forbidden'], [401, 'session_ended']] as const) expect((await svc(status, undefined).service.exportCsv('checks', EMPTY_KPI_FILTER)).kind).toBe(kind);
  });
});
