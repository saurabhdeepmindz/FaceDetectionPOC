/**
 * @file     src/features/photo-upload/services/photo-upload.service.test.ts
 * @module   Photo upload
 * @description
 *   Tests of the photo upload service.
 *   In plain words: each status gives its own answer; the call carries an Idempotency-Key; the page never sees more than the fixed fields.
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
import { describe, expect, it, vi } from 'vitest';

import { PhotoUploadService } from './photo-upload.service';

const ID = '11111111-2222-4333-8444-555555555555';
const FORM = { employeeId: 'E1', name: 'Asha', groupId: 'grp_a', details: 'x', image: 'QUJD' };
const person = { id: ID, employee_id: 'E1', name: 'Asha', group_name: 'Main', has_face_data: true };
const make = (status: number, body: unknown) => {
  const transport = vi.fn().mockResolvedValue({ status, body });
  return { transport, service: new PhotoUploadService(transport, () => 'photo-key') };
};

describe('PhotoUploadService (TC-TEN03-005-J03)', () => {
  it('lists the active groups and maps the refusals', async () => {
    expect(await make(200, { items: [{ site_id: 'grp_a', name: 'A', state: 'active' }] }).service.groups()).toEqual({ kind: 'ok', groups: [{ site_id: 'grp_a', name: 'A' }] });
    expect((await make(401, {}).service.groups()).kind).toBe('session_ended');
    expect((await make(403, {}).service.groups()).kind).toBe('forbidden');
    expect((await make(500, {}).service.groups()).kind).toBe('failed');
    expect((await make(200, 'x').service.groups()).kind).toBe('failed');
  });
  it('sends the enrol body with the key and reads the person', async () => {
    const { transport, service } = make(201, person);
    expect(await service.enrol(FORM)).toEqual({ kind: 'done', employee: person });
    expect(transport).toHaveBeenCalledWith('/admin/v1/employees', { method: 'POST', body: { employee_id: 'E1', name: 'Asha', group_id: 'grp_a', custom_details: 'x', image: 'QUJD' }, idempotencyKey: 'photo-key' });
  });
  it('gives each status its own answer', async () => {
    expect((await make(201, { nope: 1 }).service.enrol(FORM)).kind).toBe('failed');
    expect((await make(400, {}).service.enrol(FORM)).kind).toBe('invalid');
    expect((await make(401, {}).service.enrol(FORM)).kind).toBe('session_ended');
    expect((await make(403, {}).service.enrol(FORM)).kind).toBe('forbidden');
    expect((await make(409, { error: { hint: 'duplicate_id' } }).service.enrol(FORM)).kind).toBe('duplicate');
    expect((await make(409, { error: { hint: 'other' } }).service.enrol(FORM)).kind).toBe('failed');
    expect((await make(503, {}).service.enrol(FORM)).kind).toBe('unavailable');
    expect((await make(0, undefined).service.enrol(FORM)).kind).toBe('failed');
  });
  it('carries the code and hint of a refused photo as plain text only', async () => {
    const r = await make(422, { error: { code: 'FACE_TOO_SMALL', hint: 'Take a new photo.\u0007<b>' } }).service.enrol(FORM);
    expect(r).toEqual({ kind: 'photo_refused', code: 'FACE_TOO_SMALL', hint: 'Take a new photo.<b>' });
    expect(await make(422, {}).service.enrol(FORM)).toEqual({ kind: 'photo_refused', code: '', hint: '' });
  });

  const JOB = { job_id: ID, state: 'queued', total: 2, processed: 0, accepted: 0, refused: 0 };
  const BULK = { listCsv: 'employee_id,name,group', photos: [{ name: 'E1.jpg', image: 'QUJD' }] };
  it('starts a bulk upload with the list, the photos and the key', async () => {
    const { transport, service } = make(201, JOB);
    expect(await service.startBulk(BULK, 'k-1')).toEqual({ kind: 'done', job: { ...JOB, rows: [] } });
    expect(transport).toHaveBeenCalledWith('/admin/v1/bulk-uploads', { method: 'POST', body: { list_csv: 'employee_id,name,group', photos: [{ name: 'E1.jpg', image: 'QUJD' }] }, idempotencyKey: 'k-1' });
    await service.startBulk(BULK);
    expect(transport).toHaveBeenLastCalledWith('/admin/v1/bulk-uploads', expect.objectContaining({ idempotencyKey: 'photo-key' }));
  });
  it('gives each start status its own answer', async () => {
    expect((await make(201, { nope: 1 }).service.startBulk(BULK)).kind).toBe('failed');
    expect((await make(400, { error: { code: 'TOO_MANY_PHOTOS' } }).service.startBulk(BULK)).kind).toBe('too_many');
    expect((await make(400, { error: { code: 'INVALID_REQUEST' } }).service.startBulk(BULK)).kind).toBe('invalid');
    expect((await make(401, {}).service.startBulk(BULK)).kind).toBe('session_ended');
    expect((await make(403, {}).service.startBulk(BULK)).kind).toBe('forbidden');
    expect((await make(413, {}).service.startBulk(BULK)).kind).toBe('too_large');
    expect((await make(500, {}).service.startBulk(BULK)).kind).toBe('failed');
  });
  it('reads a job and maps its refusals; a bad id is never sent', async () => {
    const { transport, service } = make(200, { ...JOB, rows: [] });
    expect((await service.job(ID)).kind).toBe('ok');
    expect(transport).toHaveBeenCalledWith(`/admin/v1/bulk-uploads/${ID}`, { method: 'GET' });
    expect((await make(401, {}).service.job(ID)).kind).toBe('session_ended');
    expect((await make(403, {}).service.job(ID)).kind).toBe('forbidden');
    expect((await make(404, {}).service.job(ID)).kind).toBe('not_found');
    expect((await make(500, {}).service.job(ID)).kind).toBe('failed');
    expect((await make(200, 'x').service.job(ID)).kind).toBe('failed');
    const never = make(200, JOB);
    expect((await never.service.job('../etc/passwd')).kind).toBe('not_found');
    expect(never.transport).not.toHaveBeenCalled();
  });
});
