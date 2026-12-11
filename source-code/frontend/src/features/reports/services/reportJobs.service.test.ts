/**
 * @file     src/features/reports/services/reportJobs.service.test.ts
 * @module   Reports
 * @description  Tests of the report jobs service.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-API-06
 * @pseudo-source none
 * @lld-synced v0.2
 * @status   built
 * @story    US-API06-013
 * @subtask  ST-API06-013-FE-03
 */
import { describe, expect, it, vi } from 'vitest';

import { ReportJobsService } from './reportJobs.service';

const ID = '3f2b8c1e-5a4d-4e6f-9b0a-1c2d3e4f5a6b';
const TOKEN = 'a'.repeat(24) + '.' + 'b'.repeat(24);

describe('ReportJobsService (TC-API06-013-F01)', () => {
  it('asks for a job with only the chosen fields and never sends a tenant', async () => {
    const t = vi.fn().mockResolvedValue({ status: 201, body: {} });
    expect(await new ReportJobsService(t).request('summary', '', '', '')).toEqual({ kind: 'ok' });
    expect(t).toHaveBeenCalledWith('/admin/v1/reports/jobs', { method: 'POST', body: { type: 'summary' } });
  });
  it('reads the list and drops rows that are not jobs', async () => {
    const t = vi.fn().mockResolvedValue({ status: 200, body: { jobs: [{ id: ID, type: 'summary', from: 'a', to: 'b', state: 'done', rows: 2 }, { id: 'x' }, 7] } });
    const r = await new ReportJobsService(t).list();
    expect(r.kind === 'ok' && r.jobs.length).toBe(1);
  });
  it('maps each status to a plain kind', async () => {
    for (const [status, kind] of [[401, 'session_ended'], [403, 'forbidden'], [400, 'invalid'], [409, 'too_many'], [500, 'failed'], [0, 'failed']] as const) {
      expect((await new ReportJobsService(vi.fn().mockResolvedValue({ status, body: undefined })).request('summary', '', '', '')).kind).toBe(kind);
    }
  });
  it('gets a link, then the file with it, and cleans the file name', async () => {
    const t = vi.fn().mockResolvedValueOnce({ status: 200, body: { download_path: `/admin/v1/reports/download?token=${TOKEN}`, file_name: 'a b/c.csv' } }).mockResolvedValueOnce({ status: 200, body: 'Period,x' });
    expect(await new ReportJobsService(t).fetchFile(ID)).toEqual({ kind: 'ok', text: 'Period,x', filename: 'a_b_c.csv' });
    expect(t).toHaveBeenLastCalledWith(`/admin/v1/reports/download?token=${TOKEN}`, { method: 'GET', text: true });
  });
  it('refuses a link that points anywhere but the download route, and a bad id without a call', async () => {
    const t = vi.fn().mockResolvedValue({ status: 200, body: { download_path: 'https://evil.example/x?token=' + TOKEN, file_name: 'r.csv' } });
    expect((await new ReportJobsService(t).fetchFile(ID)).kind).toBe('failed');
    const n = vi.fn();
    expect((await new ReportJobsService(n).fetchFile('../x')).kind).toBe('invalid');
    expect((await new ReportJobsService(n).removeSchedule('nope')).kind).toBe('invalid');
    expect(n).not.toHaveBeenCalled();
  });
  it('says gone for a report that has expired', async () => {
    expect((await new ReportJobsService(vi.fn().mockResolvedValue({ status: 404, body: undefined })).fetchFile(ID)).kind).toBe('gone');
  });
  it('adds, lists and removes schedules', async () => {
    const t = vi.fn().mockResolvedValueOnce({ status: 201, body: {} }).mockResolvedValueOnce({ status: 200, body: { schedules: [{ id: ID, type: 'summary', every: 'daily', days: 7, next_run: '2026-12-12T20:30:00Z' }] } }).mockResolvedValueOnce({ status: 204, body: undefined });
    const s = new ReportJobsService(t);
    expect(await s.addSchedule('summary', 'daily', 7, 'grp_a')).toEqual({ kind: 'ok' });
    expect(t).toHaveBeenCalledWith('/admin/v1/reports/schedules', { method: 'POST', body: { type: 'summary', every: 'daily', days: 7, gate: 'grp_a' } });
    const list = await s.schedules();
    expect(list.kind === 'ok' && list.schedules[0].days).toBe(7);
    expect(await s.removeSchedule(ID)).toEqual({ kind: 'ok' });
  });
});
