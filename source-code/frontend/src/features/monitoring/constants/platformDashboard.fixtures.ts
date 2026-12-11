/**
 * @file     src/features/monitoring/constants/platformDashboard.fixtures.ts
 * @module   Platform dashboard
 * @description
 *   Sample server answers for the platform dashboard tests.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-03
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT03-020, US-PLT03-021
 * @subtask  ST-PLT03-020-FE-06
 * @contract C-PLT03-20
 */
export const SUMMARY = {
  from: '2026-12-05', to: '2026-12-11', tenant: null,
  tiles: { checks: 90, verified: 80, spoofs_blocked: 2, roaming_filtered: 4, refused: 7, refused_percent: 7, tenants_with_checks: 2, latency_p95_ms: 240, latency_avg_ms: 150, target_ms: 250 },
  outcome_mix: [{ outcome: 'matched', count: 80, share_percent: 82 }, { outcome: 'roaming', count: 4, share_percent: 4 }],
  reasons: [{ reason: 'ROAMING_TOO_FAR', count: 3, share_percent: 60 }],
  busiest: [{ tenant_id: 't1', name: 'Alpha Co', code: 'ALPHA', checks: 60, refused: 4, roaming: 3, spoof: 2, latency_p95_ms: 210 }],
  tenants: [{ id: '00000000-0000-0000-0000-000000000001', name: 'Alpha Co', code: 'ALPHA' }],
  has_data: true, data_to: '2026-12-11T12:00:00+00:00',
};
export const SERIES = { step: 'hour', from: '2026-12-11', to: '2026-12-11', tenant: null, target_ms: 250, points: [{ at: '2026-12-11T10:00', checks: 12, avg_ms: 140, p95_ms: 250 }], data_to: 'x' };
