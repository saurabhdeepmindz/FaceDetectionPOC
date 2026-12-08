/**
 * @file     src/features/photo-upload/types/photo-upload.types.ts
 * @module   Photo upload
 * @description
 *   The answers of the enrol call as the page reads them.
 *   In plain words: a person who is not in the exact shape is not accepted; the photo never comes back.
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
export interface EnrolledEmployee {
  id: string;
  employee_id: string;
  name: string;
  group_name: string | null;
  has_face_data: boolean;
}

export interface GroupChoice {
  site_id: string;
  name: string;
}

const isBag = (v: unknown): v is Record<string, unknown> => typeof v === 'object' && v !== null && !Array.isArray(v);
const ID = /^[0-9a-fA-F-]{36}$/;

/** The enrolled person, or null when the answer is not the employee shape. */
export function readEnrolled(v: unknown): EnrolledEmployee | null {
  if (!isBag(v)) return null;
  const { id, employee_id, name, group_name, has_face_data } = v;
  if (typeof id !== 'string' || !ID.test(id) || typeof employee_id !== 'string' || typeof name !== 'string') return null;
  if (!(group_name === null || typeof group_name === 'string') || typeof has_face_data !== 'boolean') return null;
  return { id, employee_id, name, group_name, has_face_data };
}

/** The active groups of the sites answer, or null when the answer is not the list shape. */
export function readActiveGroups(body: unknown): GroupChoice[] | null {
  if (!isBag(body) || !Array.isArray(body.items)) return null;
  const out: GroupChoice[] = [];
  for (const item of body.items) {
    if (!isBag(item) || typeof item.site_id !== 'string' || typeof item.name !== 'string' || typeof item.state !== 'string') return null;
    if (item.state === 'active') out.push({ site_id: item.site_id, name: item.name });
  }
  return out;
}

export interface ReportRow {
  row_no: number;
  employee_id: string;
  name: string;
  result: string;
  reason_code: string | null;
  hint: string | null;
}

export interface UploadJob {
  job_id: string;
  state: string;
  total: number;
  processed: number;
  accepted: number;
  refused: number;
  rows: ReportRow[];
}

const count = (v: unknown): v is number => typeof v === 'number' && Number.isInteger(v) && v >= 0;

/** The job as the page shows it (counts from the server, never from the rows), or null for a wrong shape. `rows` may be missing on the start answer. */
export function readJob(v: unknown): UploadJob | null {
  if (!isBag(v)) return null;
  const { job_id, state, total, processed, accepted, refused, rows } = v;
  if (typeof job_id !== 'string' || !ID.test(job_id) || typeof state !== 'string' || !count(total) || !count(processed) || !count(accepted) || !count(refused)) return null;
  const list: ReportRow[] = [];
  if (rows !== undefined) {
    if (!Array.isArray(rows)) return null;
    for (const r of rows) {
      if (!isBag(r) || !count(r.row_no) || typeof r.employee_id !== 'string' || typeof r.name !== 'string' || typeof r.result !== 'string') return null;
      if (!(r.reason_code === null || typeof r.reason_code === 'string') || !(r.hint === null || typeof r.hint === 'string')) return null;
      list.push({ row_no: r.row_no, employee_id: r.employee_id, name: r.name, result: r.result, reason_code: r.reason_code, hint: r.hint });
    }
  }
  return { job_id, state, total, processed, accepted, refused, rows: list };
}
