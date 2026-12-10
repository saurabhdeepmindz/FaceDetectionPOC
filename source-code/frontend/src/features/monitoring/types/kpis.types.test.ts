/**
 * @file     src/features/monitoring/types/kpis.types.test.ts
 * @module   Tenant dashboard
 * @description
 *   Tests of the dashboard readers.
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
import { describe, expect, it } from 'vitest';

import { readKpiSeries, readKpiSummary } from './kpis.types';

const SUMMARY = {
  from: '2026-12-02', to: '2026-12-08', gate: null,
  tiles: { checks: 90, spoofs_blocked: 3, refused: 10, refused_percent: 10, latency_p95_ms: 180.5, latency_avg_ms: 120, target_ms: 250 },
  outcome_mix: [{ outcome: 'matched', count: 60, share_percent: 60 }, { outcome: 'not_matched', count: 30, share_percent: 30 }, { outcome: 'refused', count: 7, share_percent: 7 }, { outcome: 'spoof', count: 3, share_percent: 3 }],
  reasons: [{ reason: 'FACE_TOO_SMALL', count: 5, share_percent: 50 }, { reason: 'SPOOF_SUSPECTED', count: 3, share_percent: 30 }],
  allowance: { limit: 1000, used: 850, percent: 85 }, has_data: true, tenant_status: 'active',
  gates: [{ id: 'grp_a', name: 'Main gate' }], data_to: '2026-12-08T10:00:00+00:00',
};
const SERIES = { step: 'hour', from: '2026-12-02', to: '2026-12-08', gate: null, target_ms: 250, points: [{ at: '2026-12-08T14:00', checks: 12, avg_ms: 110, p95_ms: 200 }, { at: '2026-12-08T15:00', checks: 8, avg_ms: null, p95_ms: null }], data_to: '2026-12-08T10:00:00+00:00' };

describe('readKpiSummary extras (TC-TEN01-003-F13)', () => {
  const X = { spoof_reasons: [{ reason: 'SPOOF_SUSPECTED', count: 3 }], busiest: { at: '2026-12-08T14:31', checks: 9 }, server_errors: 2 };
  it('reads the extras, none when absent, and none when wrongly shaped', () => {
    expect(readKpiSummary({ ...SUMMARY, extras: X })?.extras).toEqual(X);
    expect(readKpiSummary({ ...SUMMARY, extras: { ...X, busiest: null } })?.extras?.busiest).toBeNull();
    expect(readKpiSummary(SUMMARY)?.extras).toBeNull();
    expect(readKpiSummary({ ...SUMMARY, extras: { ...X, server_errors: 'x' } })?.extras).toBeNull();
    expect(readKpiSummary({ ...SUMMARY, extras: { ...X, busiest: { at: 5, checks: 1 } } })?.extras).toBeNull();
  });
});

describe('readKpiSummary (TC-TEN01-003-F01)', () => {
  it('reads a good answer', () => {
    expect(readKpiSummary(SUMMARY)?.tiles.checks).toBe(90);
    expect(readKpiSummary({ ...SUMMARY, tiles: { ...SUMMARY.tiles, latency_p95_ms: null, latency_avg_ms: null } })?.tiles.latency_p95_ms).toBeNull();
  });
  it('refuses anything missing or of the wrong kind', () => {
    const bad = [null, 'x', {}, { ...SUMMARY, tiles: { ...SUMMARY.tiles, checks: '90' } }, { ...SUMMARY, from: 'monday' }, { ...SUMMARY, has_data: 'yes' }, { ...SUMMARY, outcome_mix: [{ outcome: 'matched', count: -1, share_percent: 1 }] }, { ...SUMMARY, reasons: 'no' }, { ...SUMMARY, gates: [{ id: 1, name: 'x' }] }, { ...SUMMARY, allowance: { limit: 1, used: 'x', percent: 1 } }, { ...SUMMARY, gate: 5 }];
    for (const b of bad) expect(readKpiSummary(b)).toBeNull();
  });
});

describe('readKpiSeries (TC-TEN01-004-F01)', () => {
  it('reads a good answer with missing times', () => {
    expect(readKpiSeries(SERIES)?.points).toHaveLength(2);
  });
  it('refuses a bad step, a bad point or a missing target', () => {
    for (const b of [null, {}, { ...SERIES, step: 'minute' }, { ...SERIES, points: [{ at: 1, checks: 1, avg_ms: null, p95_ms: null }] }, { ...SERIES, target_ms: 'x' }, { ...SERIES, points: [{ at: 'x', checks: 1, avg_ms: 'x', p95_ms: null }] }]) expect(readKpiSeries(b)).toBeNull();
  });
});
