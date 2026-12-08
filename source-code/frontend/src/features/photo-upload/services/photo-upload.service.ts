/**
 * @file     src/features/photo-upload/services/photo-upload.service.ts
 * @module   Photo upload
 * @description
 *   photoUploadService: the active groups, and enrol one employee with a photo.
 *   In plain words: a 401 is a session that ended; a 409 duplicate is its own answer; a refused photo carries the server's code and hint; a 503 says photo checking is off; the call carries an Idempotency-Key.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-03
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN03-005
 * @subtask  ST-TEN03-005-FE-02
 * @contract C-TEN03-01
 */
import { CONSOLE_HEADER } from '../../../lib/api-client';
import { readActiveGroups, readEnrolled, readJob } from '../types/photo-upload.types';
import type { EnrolledEmployee, GroupChoice, UploadJob } from '../types/photo-upload.types';

export interface TransportInit {
  method: 'GET' | 'POST';
  body?: unknown;
  idempotencyKey?: string;
}
export type PhotoTransport = (path: string, init: TransportInit) => Promise<{ status: number; body: unknown }>;

/** Same site, cookies included, the console header on for a change; status 0 means the server was not reached. */
export const fetchTransport: PhotoTransport = async (path, init) => {
  const headers: Record<string, string> = { Accept: 'application/json' };
  if (init.method !== 'GET') headers[CONSOLE_HEADER] = '1';
  if (init.body !== undefined) headers['Content-Type'] = 'application/json';
  if (init.idempotencyKey) headers['Idempotency-Key'] = init.idempotencyKey;
  try {
    const response = await fetch(path, { method: init.method, credentials: 'include', headers, body: init.body === undefined ? undefined : JSON.stringify(init.body), cache: 'no-store' });
    return { status: response.status, body: await response.json().catch(() => undefined) };
  } catch {
    return { status: 0, body: undefined };
  }
};

export const EMPLOYEES_API = '/admin/v1/employees';
export const SITES_API = '/admin/v1/sites';
export const BULK_API = '/admin/v1/bulk-uploads';
const JOB_ID = /^[0-9a-fA-F-]{36}$/;
export const newKey = (): string => `photo-${crypto.randomUUID()}`;

export interface EnrolForm {
  employeeId: string;
  name: string;
  groupId: string;
  details: string;
  image: string;
}

export type GroupsResult = { kind: 'ok'; groups: GroupChoice[] } | { kind: 'forbidden' } | { kind: 'session_ended' } | { kind: 'failed' };
export type EnrolResult =
  | { kind: 'done'; employee: EnrolledEmployee }
  | { kind: 'invalid' }
  | { kind: 'duplicate' }
  | { kind: 'photo_refused'; code: string; hint: string }
  | { kind: 'unavailable' }
  | { kind: 'forbidden' }
  | { kind: 'session_ended' }
  | { kind: 'failed' };

export interface BulkForm {
  listCsv: string;
  photos: { name: string; image: string }[];
}
export type StartResult = { kind: 'done'; job: UploadJob } | { kind: 'invalid' } | { kind: 'too_many' } | { kind: 'too_large' } | { kind: 'forbidden' } | { kind: 'session_ended' } | { kind: 'failed' };
export type JobResult = { kind: 'ok'; job: UploadJob } | { kind: 'not_found' } | { kind: 'forbidden' } | { kind: 'session_ended' } | { kind: 'failed' };

const errorOf = (body: unknown): { code?: unknown; hint?: unknown } => {
  const error = typeof body === 'object' && body !== null ? (body as { error?: unknown }).error : undefined;
  return typeof error === 'object' && error !== null ? (error as { code?: unknown; hint?: unknown }) : {};
};
const plain = (v: unknown, max: number): string => (typeof v === 'string' ? v.replace(/[^\x20-\x7e]/g, '').slice(0, max) : '');

/**
 * @class PhotoUploadService
 * @story US-TEN03-005
 * @subtask ST-TEN03-005-FE-02
 * @contract C-TEN03-01
 * @owasp A01 A03 AC-SEC-TEN-10-01
 * In plain words: the server decides every call again; the photo goes in the body of one call and is not kept anywhere on the page.
 */
export class PhotoUploadService {
  constructor(
    private readonly transport: PhotoTransport = fetchTransport,
    private readonly makeKey: () => string = newKey,
  ) {}

  async groups(): Promise<GroupsResult> {
    const answer = await this.transport(SITES_API, { method: 'GET' });
    if (answer.status === 401) return { kind: 'session_ended' };
    if (answer.status === 403) return { kind: 'forbidden' };
    const groups = answer.status === 200 ? readActiveGroups(answer.body) : null;
    return groups ? { kind: 'ok', groups } : { kind: 'failed' };
  }

  async enrol(form: EnrolForm): Promise<EnrolResult> {
    const body = { employee_id: form.employeeId, name: form.name, group_id: form.groupId, custom_details: form.details, image: form.image };
    const answer = await this.transport(EMPLOYEES_API, { method: 'POST', body, idempotencyKey: this.makeKey() });
    switch (answer.status) {
      case 201: {
        const employee = readEnrolled(answer.body);
        return employee ? { kind: 'done', employee } : { kind: 'failed' };
      }
      case 400:
        return { kind: 'invalid' };
      case 401:
        return { kind: 'session_ended' };
      case 403:
        return { kind: 'forbidden' };
      case 409:
        return plain(errorOf(answer.body).hint, 40) === 'duplicate_id' ? { kind: 'duplicate' } : { kind: 'failed' };
      case 422:
        return { kind: 'photo_refused', code: plain(errorOf(answer.body).code, 60), hint: plain(errorOf(answer.body).hint, 200) };
      case 503:
        return { kind: 'unavailable' };
      default:
        return { kind: 'failed' };
    }
  }

  /** Starts a bulk upload. `key` is one Idempotency-Key per attempt: the caller keeps it for a retry of the same attempt. */
  async startBulk(form: BulkForm, key: string = this.makeKey()): Promise<StartResult> {
    const answer = await this.transport(BULK_API, { method: 'POST', body: { list_csv: form.listCsv, photos: form.photos }, idempotencyKey: key });
    switch (answer.status) {
      case 201: {
        const job = readJob(answer.body);
        return job ? { kind: 'done', job } : { kind: 'failed' };
      }
      case 400:
        return plain(errorOf(answer.body).code, 40) === 'TOO_MANY_PHOTOS' ? { kind: 'too_many' } : { kind: 'invalid' };
      case 401:
        return { kind: 'session_ended' };
      case 403:
        return { kind: 'forbidden' };
      case 413:
        return { kind: 'too_large' };
      default:
        return { kind: 'failed' };
    }
  }

  async job(jobId: string): Promise<JobResult> {
    if (!JOB_ID.test(jobId)) return { kind: 'not_found' };
    const answer = await this.transport(`${BULK_API}/${jobId}`, { method: 'GET' });
    switch (answer.status) {
      case 200: {
        const job = readJob(answer.body);
        return job ? { kind: 'ok', job } : { kind: 'failed' };
      }
      case 401:
        return { kind: 'session_ended' };
      case 403:
        return { kind: 'forbidden' };
      case 404:
        return { kind: 'not_found' };
      default:
        return { kind: 'failed' };
    }
  }
}

export const photoUploadService = new PhotoUploadService();
