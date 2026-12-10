/**
 * @file     src/features/monitoring/services/auditLog.service.test.ts
 * @module   Audit log
 * @description
 *   Tests of the audit log service.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-07
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN07-002, US-TEN07-003, US-TEN07-004
 * @subtask  ST-TEN07-002-FE-07
 * @contract C-TEN07-01, C-TEN07-02, C-TEN07-03
 */
import { describe, expect, it, vi } from 'vitest';

import { AuditLogService } from './auditLog.service';
import { EMPTY_FILTER } from '../types/auditLog.types';

const ROW = { check_id: 'req-1', time: '2026-12-08T10:00:00+00:00', key_prefix: 'fdk_a', group: 'g1', call: 'verify', outcome: 'matched', reason_code: null, total_ms: 12.5, photos: 1 };
const PAGE = { rows: [ROW], next_cursor: null, from: '2026-12-02', to: '2026-12-08', retention_days: 92, empty: false };
const svc = (status: number, body: unknown) => {
  const t = vi.fn().mockResolvedValue({ status, body });
  return { service: new AuditLogService(t), t };
};

describe('AuditLogService.page (TC-TEN07-002-F02)', () => {
  it('reads with no filter, then with every filter and a cursor; sends no tenant', async () => {
    const a = svc(200, PAGE);
    expect((await a.service.page(EMPTY_FILTER)).kind).toBe('ok');
    expect(a.t).toHaveBeenCalledWith('/admin/v1/logs', 'json');
    await a.service.page({ from: '2026-12-01', to: '2026-12-08', outcome: 'matched', call: 'verify', group: 'g1', key: 'fdk_a', check: 'req-1' }, 'abc_-9', 50);
    expect(a.t).toHaveBeenLastCalledWith('/admin/v1/logs?from=2026-12-01&to=2026-12-08&outcome=matched&call=verify&group=g1&key=fdk_a&check=req-1&cursor=abc_-9&limit=50', 'json');
  });
  it('refuses a badly written filter or cursor without a call', async () => {
    const a = svc(200, PAGE);
    for (const f of [{ ...EMPTY_FILTER, from: '8 Dec' }, { ...EMPTY_FILTER, group: 'a b' }, { ...EMPTY_FILTER, key: 'x;drop' }]) expect(await a.service.page(f)).toEqual({ kind: 'invalid' });
    expect(await a.service.page(EMPTY_FILTER, '%%')).toEqual({ kind: 'invalid' });
    expect(a.t).not.toHaveBeenCalled();
  });
  it('turns each status into its own kind', async () => {
    for (const [status, kind] of [[400, 'invalid'], [401, 'session_ended'], [403, 'forbidden'], [404, 'not_found'], [429, 'rate_limited'], [500, 'failed'], [0, 'failed']] as const) {
      expect((await svc(status, undefined).service.page(EMPTY_FILTER)).kind).toBe(kind);
    }
    expect((await svc(200, { nonsense: true }).service.page(EMPTY_FILTER)).kind).toBe('failed');
  });
});

describe('AuditLogService.detail (TC-TEN07-003-F02)', () => {
  it('reads one check and says not found for a badly written id without a call', async () => {
    const a = svc(200, { ...ROW, steps: { detect: 4 }, strictness: 'medium', liveness_pass_mark: 0.5 });
    expect((await a.service.detail('req-1')).kind).toBe('ok');
    expect(a.t).toHaveBeenCalledWith('/admin/v1/logs/req-1', 'json');
    expect(await a.service.detail('../x')).toEqual({ kind: 'not_found' });
    expect((await svc(404, undefined).service.detail('req-9')).kind).toBe('not_found');
    expect((await svc(200, { ...ROW }).service.detail('req-1')).kind).toBe('failed');
  });
});

describe('AuditLogService.exportCsv (TC-TEN07-004-F01)', () => {
  it('asks for the csv, keeps the BOM and names the file by the period', async () => {
    const a = svc(200, 'Time (IST),Check id,Call\r\n');
    expect(await a.service.exportCsv({ ...EMPTY_FILTER, from: '2026-12-01', to: '2026-12-08' })).toEqual({ kind: 'ok', text: '\uFEFFTime (IST),Check id,Call\r\n', filename: 'check-log-2026-12-01-2026-12-08.csv' });
    expect(a.t).toHaveBeenCalledWith('/admin/v1/logs?from=2026-12-01&to=2026-12-08&format=csv', 'csv');
    expect((await svc(200, 'Time (IST),Check id\r\n').service.exportCsv(EMPTY_FILTER) as { filename: string }).filename).toBe('check-log-last-7-days.csv');
  });
  it('refuses a bad filter, an unexpected body and each status', async () => {
    expect(await svc(200, '').service.exportCsv({ ...EMPTY_FILTER, to: 'x' })).toEqual({ kind: 'invalid' });
    expect((await svc(200, '<html>').service.exportCsv(EMPTY_FILTER)).kind).toBe('failed');
    for (const [status, kind] of [[429, 'rate_limited'], [403, 'forbidden'], [401, 'session_ended'], [400, 'invalid']] as const) expect((await svc(status, undefined).service.exportCsv(EMPTY_FILTER)).kind).toBe(kind);
  });
});
