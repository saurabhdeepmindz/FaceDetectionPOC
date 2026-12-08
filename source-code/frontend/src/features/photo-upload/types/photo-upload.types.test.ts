/**
 * @file     src/features/photo-upload/types/photo-upload.types.test.ts
 * @module   Photo upload
 * @description
 *   Tests of the readers.
 *   In plain words: a wrong shape is not accepted.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-03
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN03-005
 * @subtask  ST-TEN03-005-FE-07
 * @contract C-TEN03-01
 */
import { describe, expect, it } from 'vitest';

import { readActiveGroups, readEnrolled, readJob } from './photo-upload.types';

const ID = '11111111-2222-4333-8444-555555555555';
const row = { id: ID, employee_id: 'E1', name: 'Asha', group_name: 'Main', has_face_data: true, version: 'v', extra: 1 };

describe('photo upload readers (TC-TEN03-005-J02)', () => {
  it('reads the enrolled person and drops extra fields', () => {
    expect(readEnrolled(row)).toEqual({ id: ID, employee_id: 'E1', name: 'Asha', group_name: 'Main', has_face_data: true });
    expect(readEnrolled({ ...row, group_name: null })?.group_name).toBeNull();
  });
  it('refuses a wrong shape', () => {
    for (const bad of [null, [], 'x', { ...row, id: 'nope' }, { ...row, name: 1 }, { ...row, has_face_data: 'yes' }, { ...row, group_name: 5 }]) expect(readEnrolled(bad)).toBeNull();
  });
  it('keeps only the active groups', () => {
    const items = [
      { site_id: 'grp_a', name: 'A', state: 'active' },
      { site_id: 'grp_b', name: 'B', state: 'deactivated' },
    ];
    expect(readActiveGroups({ items })).toEqual([{ site_id: 'grp_a', name: 'A' }]);
    expect(readActiveGroups({ items: [{ site_id: 1 }] })).toBeNull();
    expect(readActiveGroups({})).toBeNull();
  });

  it('reads a job with or without rows, with the counts as sent', () => {
    const job = { job_id: ID, state: 'done', total: 2, processed: 2, accepted: 1, refused: 1, rows: [{ row_no: 1, employee_id: 'E1', name: 'A', result: 'accepted', reason_code: null, hint: null, extra: 1 }] };
    expect(readJob(job)).toEqual({ ...job, rows: [{ row_no: 1, employee_id: 'E1', name: 'A', result: 'accepted', reason_code: null, hint: null }] });
    expect(readJob({ ...job, rows: undefined })?.rows).toEqual([]);
  });
  it('refuses a job of the wrong shape', () => {
    const base = { job_id: ID, state: 'done', total: 1, processed: 1, accepted: 1, refused: 0 };
    const bad = [null, [], { ...base, job_id: 'x' }, { ...base, state: 1 }, { ...base, total: -1 }, { ...base, processed: 1.5 }, { ...base, rows: 'x' }, { ...base, rows: [null] }, { ...base, rows: [{ row_no: 1, employee_id: 1, name: 'a', result: 'x', reason_code: null, hint: null }] }, { ...base, rows: [{ row_no: 1, employee_id: 'a', name: 'a', result: 'x', reason_code: 5, hint: null }] }, { ...base, rows: [{ row_no: 1, employee_id: 'a', name: 'a', result: 'x', reason_code: null, hint: 5 }] }];
    for (const v of bad) expect(readJob(v)).toBeNull();
  });
});
