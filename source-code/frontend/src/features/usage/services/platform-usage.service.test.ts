/**
 * @file     src/features/usage/services/platform-usage.service.test.ts
 * @module   Platform usage
 * @description
 *   Tests of the platform side of the usage service and reader.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-03
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT03-009, US-PLT03-010, US-PLT03-011
 * @subtask  ST-PLT03-009-FE-12
 * @contract C-PLT03-01, C-PLT03-02
 */
import { describe, expect, it, vi } from 'vitest';

import { UsageService } from './usage.service';
import { readPlatformUsageReport } from '../types/usage.types';

const REPORT = { from: '2026-12', to: '2026-12', current_month: '2026-12', oldest_month: '2025-01', empty: false, sums_agree: true,
  rows: [{ tenant_id: 'a1b2c3d4-0000-4000-8000-000000000001', name: 'Alpha Industries', code: 'ALPHA', status: 'active', checks: 10, matched: 6, not_matched: 4, refused: 2, spoof: 1, photos: 12 }, { tenant_id: 'a1b2c3d4-0000-4000-8000-000000000002', name: '<b>Beta</b>', code: 'BETA', status: 'suspended', checks: 0, matched: 0, not_matched: 0, refused: 0, spoof: 0, photos: 0 }],
  total: { checks: 10, matched: 6, not_matched: 4, refused: 2, spoof: 1, photos: 12 },
  tenant_options: [{ id: 'a1b2c3d4-0000-4000-8000-000000000001', name: 'Alpha Industries', code: 'ALPHA' }, { id: 'a1b2c3d4-0000-4000-8000-000000000002', name: '<b>Beta</b>', code: 'BETA' }] };
const svc = (status: number, body: unknown) => {
  const t = vi.fn().mockResolvedValue({ status, body });
  return { service: new UsageService(t), t };
};

describe('readPlatformUsageReport (TC-PLT03-003-F01)', () => {
  it('reads a good answer and refuses a missing or mistyped figure', () => {
    expect(readPlatformUsageReport(REPORT)?.rows).toHaveLength(2);
    for (const bad of [{ ...REPORT, from: '2026-13' }, { ...REPORT, total: { ...REPORT.total, spoof: -1 } }, { ...REPORT, rows: [{ ...REPORT.rows[0], checks: '1' }] }, { ...REPORT, rows: [{ ...REPORT.rows[0], name: '' }] }, { ...REPORT, tenant_options: [{ id: 1 }] }, { ...REPORT, empty: 'no' }, null, []]) {
      expect(readPlatformUsageReport(bad)).toBeNull();
    }
  });
});

describe('UsageService platform report (TC-PLT03-003-F02)', () => {
  it('asks for the default, for a period and a tenant', async () => {
    const a = svc(200, REPORT);
    expect((await a.service.platformReport()).kind).toBe('ok');
    expect(a.t).toHaveBeenCalledWith('/admin/v1/usage', 'json');
    await a.service.platformReport({ from: '2026-10', to: '2026-12', tenant: 'a1b2c3d4-0000-4000-8000-000000000001' });
    expect(a.t).toHaveBeenLastCalledWith('/admin/v1/usage?from=2026-10&to=2026-12&tenant=a1b2c3d4-0000-4000-8000-000000000001', 'json');
  });
  it('sends nothing for a badly written month or tenant and maps each status', async () => {
    const a = svc(200, REPORT);
    expect(await a.service.platformReport({ from: '2026-1' })).toEqual({ kind: 'invalid' });
    expect(await a.service.platformReport({ tenant: 'x y' })).toEqual({ kind: 'invalid' });
    expect(a.t).not.toHaveBeenCalled();
    for (const [status, kind] of [[400, 'invalid'], [401, 'session_ended'], [403, 'forbidden'], [500, 'failed']] as const) expect((await svc(status, undefined).service.platformReport()).kind).toBe(kind);
    expect((await svc(200, { nonsense: 1 }).service.platformReport()).kind).toBe('failed');
  });
});

describe('UsageService platform export (TC-PLT03-004-F01)', () => {
  it('asks for the csv, keeps the byte order mark and names the file by the period', async () => {
    const a = svc(200, 'Tenant,Code,Status,Checks,Matched\r\n');
    expect(await a.service.exportPlatformCsv({ from: '2026-10', to: '2026-12' })).toEqual({ kind: 'ok', text: '\uFEFFTenant,Code,Status,Checks,Matched\r\n', filename: 'platform-usage-2026-10-2026-12.csv' });
    expect(a.t).toHaveBeenCalledWith('/admin/v1/usage?from=2026-10&to=2026-12&format=csv', 'csv');
    expect((await svc(200, 'Tenant,Code,Status,Checks\r\n').service.exportPlatformCsv({ from: '2026-12', to: '2026-12' })).kind).toBe('ok');
  });
  it('refuses a body that is not the csv, 429 and 401', async () => {
    expect((await svc(200, '<html>').service.exportPlatformCsv()).kind).toBe('failed');
    expect((await svc(429, undefined).service.exportPlatformCsv()).kind).toBe('rate_limited');
    expect((await svc(401, undefined).service.exportPlatformCsv()).kind).toBe('session_ended');
  });
});
