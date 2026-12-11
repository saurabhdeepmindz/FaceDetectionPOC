/**
 * @file     src/features/monitoring/services/platformDashboard.service.test.ts
 * @module   Platform dashboard
 * @description
 *   Tests of the platform dashboard readers and calls.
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
import { describe, expect, it, vi } from 'vitest';

import { readPlatformSeries, readPlatformSummary } from '../types/platformDashboard.types';
import { SERIES, SUMMARY } from '../constants/platformDashboard.fixtures';
import { PlatformDashboardService } from './platformDashboard.service';


describe('platform dashboard readers (TC-PLT03-020-F10)', () => {
  it('reads a good summary and series', () => {
    expect(readPlatformSummary(SUMMARY)?.tiles.checks).toBe(90);
    expect(readPlatformSeries(SERIES)?.points).toHaveLength(1);
  });
  it('gives null for anything missing or of the wrong kind', () => {
    expect(readPlatformSummary({ ...SUMMARY, tiles: { ...SUMMARY.tiles, checks: -1 } })).toBeNull();
    expect(readPlatformSummary({ ...SUMMARY, busiest: [{ name: 'x' }] })).toBeNull();
    expect(readPlatformSummary(null)).toBeNull();
    expect(readPlatformSeries({ ...SERIES, step: 'week' })).toBeNull();
  });
});

describe('PlatformDashboardService (TC-PLT03-020-F11)', () => {
  const svc = (status: number, body: unknown) => {
    const t = vi.fn().mockResolvedValue({ status, body });
    return { service: new PlatformDashboardService(t), t };
  };
  it('reads the summary and the series with the filter in the address', async () => {
    const a = svc(200, SUMMARY);
    const r = await a.service.summary({ from: '2026-12-05', to: '2026-12-11', tenant: '00000000-0000-0000-0000-000000000001' });
    expect(r.kind).toBe('ok');
    expect(a.t).toHaveBeenCalledWith('/admin/v1/platform/dashboard?from=2026-12-05&to=2026-12-11&tenant=00000000-0000-0000-0000-000000000001');
    const b = svc(200, SERIES);
    expect((await b.service.series({ from: '', to: '', tenant: '' })).kind).toBe('ok');
    expect(b.t).toHaveBeenCalledWith('/admin/v1/platform/dashboard/series');
  });
  it('refuses a badly written filter before any call', async () => {
    const a = svc(200, SUMMARY);
    for (const bad of [{ from: '12/05', to: '', tenant: '' }, { from: '', to: '', tenant: '../x' }]) expect((await a.service.summary(bad)).kind).toBe('invalid');
    expect(a.t).not.toHaveBeenCalled();
  });
  it('names each refusal', async () => {
    for (const [status, kind] of [[400, 'invalid'], [401, 'session_ended'], [403, 'forbidden'], [500, 'failed'], [0, 'failed']] as const) expect((await svc(status, undefined).service.summary({ from: '', to: '', tenant: '' })).kind).toBe(kind);
    expect((await svc(200, { nonsense: true }).service.series({ from: '', to: '', tenant: '' })).kind).toBe('failed');
  });
});
