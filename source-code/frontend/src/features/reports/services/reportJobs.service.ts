/**
 * @file     src/features/reports/services/reportJobs.service.ts
 * @module   Reports
 * @description
 *   reportJobsService: asks for a report to be made later, lists the jobs, gets a signed download and keeps schedules.
 *   In plain words: the tenant is never sent, the session decides it; a changed request carries the console header; a download link is fetched once and the file is handed to the page.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-API-06
 * @pseudo-source none (R120)
 * @lld-synced v0.2
 * @status   built
 * @story    US-API06-013
 * @subtask  ST-API06-013-FE-01
 * @contract C-API06-02, C-API06-03
 */
import { CONSOLE_HEADER } from '../../../lib/api-client';

export interface JobsTransport {
  (path: string, init: { method: 'GET' | 'POST' | 'DELETE'; body?: unknown; text?: boolean }): Promise<{ status: number; body: unknown }>;
}

/** Same site, cookies included, the console header on for a change; status 0 means the server was not reached. */
export const fetchTransport: JobsTransport = async (path, init) => {
  const headers: Record<string, string> = { Accept: init.text ? 'text/csv' : 'application/json' };
  if (init.method !== 'GET') headers[CONSOLE_HEADER] = '1';
  if (init.body !== undefined) headers['Content-Type'] = 'application/json';
  try {
    const response = await fetch(path, { method: init.method, credentials: 'include', headers, body: init.body === undefined ? undefined : JSON.stringify(init.body), cache: 'no-store' });
    return { status: response.status, body: init.text ? await response.text().catch(() => undefined) : await response.json().catch(() => undefined) };
  } catch {
    return { status: 0, body: undefined };
  }
};

export const JOBS_API = '/admin/v1/reports';
const ID = /^[0-9a-f-]{32,36}$/i;
const DOWNLOAD = /^\/admin\/v1\/reports\/download\?token=[A-Za-z0-9_.-]{20,400}$/;

export interface ReportJob {
  id: string;
  type: string;
  from: string;
  to: string;
  gate: string | null;
  state: 'queued' | 'running' | 'done' | 'failed' | 'expired';
  expires_at: string | null;
  rows: number;
  scheduled: boolean;
  failure: string | null;
}
export interface ReportSchedule {
  id: string;
  type: string;
  gate: string | null;
  every: 'daily' | 'weekly' | 'monthly';
  days: number;
  next_run: string;
}

export type JobsFailure = { kind: 'invalid' } | { kind: 'forbidden' } | { kind: 'session_ended' } | { kind: 'too_many' } | { kind: 'failed' };
export type JobListResult = { kind: 'ok'; jobs: ReportJob[] } | JobsFailure;
export type ScheduleListResult = { kind: 'ok'; schedules: ReportSchedule[] } | JobsFailure;
export type JobActionResult = { kind: 'ok' } | JobsFailure;
export type JobFileResult = { kind: 'ok'; text: string; filename: string } | JobsFailure | { kind: 'gone' };

const isObject = (v: unknown): v is Record<string, unknown> => typeof v === 'object' && v !== null;
const readJob = (v: unknown): ReportJob | null =>
  isObject(v) && typeof v.id === 'string' && ID.test(v.id) && typeof v.type === 'string' && typeof v.state === 'string' && typeof v.from === 'string' && typeof v.to === 'string'
    ? ({ ...v, gate: typeof v.gate === 'string' ? v.gate : null, expires_at: typeof v.expires_at === 'string' ? v.expires_at : null, rows: Number(v.rows) || 0, scheduled: v.scheduled === true, failure: typeof v.failure === 'string' ? v.failure : null } as ReportJob)
    : null;
const readSchedule = (v: unknown): ReportSchedule | null =>
  isObject(v) && typeof v.id === 'string' && ID.test(v.id) && typeof v.type === 'string' && typeof v.every === 'string' && typeof v.next_run === 'string'
    ? ({ ...v, gate: typeof v.gate === 'string' ? v.gate : null, days: Number(v.days) || 0 } as ReportSchedule)
    : null;

function failure(status: number): JobsFailure {
  if (status === 401) return { kind: 'session_ended' };
  if (status === 403) return { kind: 'forbidden' };
  if (status === 400) return { kind: 'invalid' };
  if (status === 409) return { kind: 'too_many' };
  return { kind: 'failed' };
}

/**
 * @class ReportJobsService
 * @story US-API06-013
 * @subtask ST-API06-013-FE-01
 * @contract C-API06-02, C-API06-03
 * @owasp A01 A03
 * In plain words: `request`, `list`, `fetchFile`, `addSchedule`, `schedules`, `removeSchedule`.
 */
export class ReportJobsService {
  constructor(private readonly transport: JobsTransport = fetchTransport) {}

  async request(type: string, from: string, to: string, gate: string): Promise<JobActionResult> {
    const body: Record<string, string> = { type };
    if (from) body.from = from;
    if (to) body.to = to;
    if (gate) body.gate = gate;
    const answer = await this.transport(`${JOBS_API}/jobs`, { method: 'POST', body });
    return answer.status === 201 ? { kind: 'ok' } : failure(answer.status);
  }

  async list(): Promise<JobListResult> {
    const answer = await this.transport(`${JOBS_API}/jobs`, { method: 'GET' });
    if (answer.status !== 200) return failure(answer.status);
    const list = isObject(answer.body) && Array.isArray(answer.body.jobs) ? answer.body.jobs : [];
    return { kind: 'ok', jobs: list.map(readJob).filter((j): j is ReportJob => j !== null) };
  }

  /** Asks for a ten-minute link, then fetches the file with it; the link is never shown or kept. */
  async fetchFile(jobId: string): Promise<JobFileResult> {
    if (!ID.test(jobId)) return { kind: 'invalid' };
    const link = await this.transport(`${JOBS_API}/jobs/${jobId}/link`, { method: 'POST' });
    if (link.status === 404) return { kind: 'gone' };
    if (link.status !== 200) return failure(link.status);
    const path = isObject(link.body) ? link.body.download_path : undefined;
    const name = isObject(link.body) && typeof link.body.file_name === 'string' ? link.body.file_name.replace(/[^A-Za-z0-9_.-]/g, '_') : 'report.csv';
    if (typeof path !== 'string' || !DOWNLOAD.test(path)) return { kind: 'failed' };
    const file = await this.transport(path, { method: 'GET', text: true });
    if (file.status === 404) return { kind: 'gone' };
    return file.status === 200 && typeof file.body === 'string' ? { kind: 'ok', text: file.body, filename: name } : failure(file.status);
  }

  async addSchedule(type: string, every: string, days: number, gate: string): Promise<JobActionResult> {
    const body: Record<string, unknown> = { type, every, days };
    if (gate) body.gate = gate;
    const answer = await this.transport(`${JOBS_API}/schedules`, { method: 'POST', body });
    return answer.status === 201 ? { kind: 'ok' } : failure(answer.status);
  }

  async schedules(): Promise<ScheduleListResult> {
    const answer = await this.transport(`${JOBS_API}/schedules`, { method: 'GET' });
    if (answer.status !== 200) return failure(answer.status);
    const list = isObject(answer.body) && Array.isArray(answer.body.schedules) ? answer.body.schedules : [];
    return { kind: 'ok', schedules: list.map(readSchedule).filter((s): s is ReportSchedule => s !== null) };
  }

  async removeSchedule(id: string): Promise<JobActionResult> {
    if (!ID.test(id)) return { kind: 'invalid' };
    const answer = await this.transport(`${JOBS_API}/schedules/${id}`, { method: 'DELETE' });
    return answer.status === 204 ? { kind: 'ok' } : failure(answer.status);
  }
}

export const reportJobsService = new ReportJobsService();
