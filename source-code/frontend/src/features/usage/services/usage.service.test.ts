/**
 * @file     src/features/usage/services/usage.service.test.ts
 * @module   Tenant usage
 * @description
 *   Tests of the usage service.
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
import { describe, expect, it, vi } from 'vitest';

import { UsageService } from './usage.service';

const GOOD = { month: '2026-12', allowance: 10, checks_used: 1, photos: 1, share_percent: 10, limit_reached: false, warning_80: false, empty: false, oldest_month: '2026-09', days: [{ day: '2026-12-08', checks: 1, photos: 1 }] };
const svc = (status: number, body: unknown) => {
  const t = vi.fn().mockResolvedValue({ status, body });
  return { service: new UsageService(t), t };
};

describe('UsageService (TC-TEN08-001-F03)', () => {
  it('reads the default month and a chosen month; sends no tenant', async () => {
    const a = svc(200, GOOD);
    expect((await a.service.report()).kind).toBe('ok');
    expect(a.t).toHaveBeenCalledWith('/admin/v1/usage', 'json');
    await a.service.report('2026-11');
    expect(a.t).toHaveBeenLastCalledWith('/admin/v1/usage?month=2026-11', 'json');
  });
  it('refuses a badly written month without a call', async () => {
    const a = svc(200, GOOD);
    expect(await a.service.report('2026-1')).toEqual({ kind: 'invalid' });
    expect(a.t).not.toHaveBeenCalled();
  });
  it('turns each status into its own kind', async () => {
    for (const [status, kind] of [[400, 'invalid'], [401, 'session_ended'], [403, 'forbidden'], [429, 'rate_limited'], [500, 'failed'], [0, 'failed']] as const) {
      expect((await svc(status, undefined).service.report()).kind).toBe(kind);
    }
    expect((await svc(200, { nonsense: true }).service.report()).kind).toBe('failed');
  });
});

describe('UsageService.exportCsv (TC-TEN08-002-F01)', () => {
  it('asks for the csv and names the file by the period', async () => {
    const a = svc(200, 'day,checks,photos\r\n2026-12-08,1,1\r\n');
    expect(await a.service.exportCsv('2026-12-01', '2026-12-08')).toEqual({ kind: 'ok', text: 'day,checks,photos\r\n2026-12-08,1,1\r\n', filename: 'usage-2026-12-01-2026-12-08.csv' });
    expect(a.t).toHaveBeenCalledWith('/admin/v1/usage/export?from=2026-12-01&to=2026-12-08&format=csv', 'csv');
  });
  it('refuses a bad date without a call, a non-csv body, and maps 429 and 401', async () => {
    const a = svc(200, 'x');
    expect(await a.service.exportCsv('2026-12-1', '2026-12-08')).toEqual({ kind: 'invalid' });
    expect(a.t).not.toHaveBeenCalled();
    expect((await a.service.exportCsv('2026-12-01', '2026-12-08')).kind).toBe('failed');
    expect((await svc(429, undefined).service.exportCsv('2026-12-01', '2026-12-08')).kind).toBe('rate_limited');
    expect((await svc(401, undefined).service.exportCsv('2026-12-01', '2026-12-08')).kind).toBe('session_ended');
  });
});
