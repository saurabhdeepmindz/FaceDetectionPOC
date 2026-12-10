/**
 * @file     src/features/reports/services/reports.service.test.ts
 * @module   Reports
 * @description
 *   Tests of the reports service.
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
import { describe, expect, it, vi } from 'vitest';

import { ReportsService } from './reports.service';

const CSV = '\uFEFFPeriod,2026-12-01 to 2026-12-08,Gate,all\r\nMeasure,Value\r\n';
const svc = (status: number, body: string = CSV) => {
  const t = vi.fn().mockResolvedValue({ status, body });
  return { service: new ReportsService(t), t };
};

describe('ReportsService (TC-API06-001-F01)', () => {
  it('asks for the type and the period and names the file; sends no tenant', async () => {
    const a = svc(200);
    expect(await a.service.download('summary', '2026-12-01', '2026-12-08')).toEqual({ kind: 'ok', text: CSV, filename: 'report-summary-2026-12-01-2026-12-08.csv' });
    expect(a.t).toHaveBeenCalledWith('/admin/v1/reports?type=summary&from=2026-12-01&to=2026-12-08');
    await a.service.download('checks_by_day');
    expect(a.t).toHaveBeenLastCalledWith('/admin/v1/reports?type=checks_by_day');
  });
  it('adds the gate to the request and to the file name, and reads the gate list', async () => {
    const a = svc(200);
    expect((await a.service.download('summary', '', '', 'grp_aaa')).kind).toBe('ok');
    expect(a.t).toHaveBeenLastCalledWith('/admin/v1/reports?type=summary&gate=grp_aaa');
    expect(await svc(200, JSON.stringify({ gates: [{ id: 'grp_aaa', name: 'Main gate' }, { id: 'bad id', name: 'x' }, { id: 5 }] })).service.gates()).toEqual([{ id: 'grp_aaa', name: 'Main gate' }]);
    expect(await svc(403, '').service.gates()).toEqual([]);
    expect(await svc(200, 'not json').service.gates()).toEqual([]);
    expect(await a.service.download('summary', '', '', 'a b')).toEqual({ kind: 'invalid' });
  });
  it('refuses a bad type or day without a call', async () => {
    const a = svc(200);
    for (const [t, f, d] of [['nope', '', ''], ['summary', '2026-1-1', ''], ['summary', '', 'x']]) expect(await a.service.download(t, f, d)).toEqual({ kind: 'invalid' });
    expect(a.t).not.toHaveBeenCalled();
  });
  it('turns each status into its own kind', async () => {
    for (const [status, kind] of [[400, 'invalid'], [401, 'session_ended'], [403, 'forbidden'], [429, 'rate_limited'], [500, 'failed'], [0, 'failed']] as const) {
      expect((await svc(status).service.download('summary')).kind).toBe(kind);
    }
  });
  it('a 200 that is not a report is a failure', async () => {
    expect((await svc(200, '<html>').service.download('summary')).kind).toBe('failed');
    expect((await svc(200, '').service.download('summary')).kind).toBe('failed');
  });
});
