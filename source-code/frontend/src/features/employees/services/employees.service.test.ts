/**
 * @file     src/features/employees/services/employees.service.test.ts
 * @module   Employees
 * @description
 *   Tests of EmployeesService.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-02
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN02-005, US-TEN02-006, US-TEN02-007, US-TEN02-009
 * @subtask  ST-TEN02-005-FE-02
 * @contract C-TEN02-01
 */
import { describe, expect, it, vi } from 'vitest';

import { EmployeesService } from './employees.service';

const ID = '11111111-1111-4111-8111-111111111111';
const ROW = { id: ID, employee_id: 'E-1001', name: 'Asha Rao', group_id: 'grp_main', group_name: 'Main gate', active: true, has_face_data: true, custom_details: '', version: 'v1' };
const START = { q: '', state: 'all', group: '', sort: 'employee_id', order: 'asc' };
const answer = (status: number, body?: unknown) => vi.fn(async () => ({ status, body }));
const refusal = (hint: string) => ({ error: { code: 'CONFLICT', hint } });

describe('EmployeesService', () => {
  it('lists with GET and only the parameters that were set (TC-TEN02-005-J21)', async () => {
    const transport = answer(200, { items: [ROW], next_cursor: null });
    await new EmployeesService(transport).list(START, null);
    expect(transport).toHaveBeenCalledWith('/admin/v1/employees?sort=employee_id&order=asc', { method: 'GET' });
    await new EmployeesService(transport).list({ q: ' asha & co ', state: 'active', group: 'grp_main', sort: 'name', order: 'desc' }, 'CUR');
    expect(transport).toHaveBeenLastCalledWith('/admin/v1/employees?q=asha+%26+co&state=active&group_id=grp_main&sort=name&order=desc&cursor=CUR', { method: 'GET' });
  });

  it.each([[401, { kind: 'session_ended' }], [403, { kind: 'forbidden' }], [400, { kind: 'invalid' }], [500, { kind: 'failed' }], [0, { kind: 'failed' }], [200, { kind: 'failed' }]])('maps list status %i (TC-TEN02-005-E21)', async (status, expected) => {
    expect(await new EmployeesService(answer(status, {})).list(START, null)).toEqual(expected);
  });

  it('reads the groups from the sites list, or fails quietly (TC-TEN02-006-J21)', async () => {
    const ok = answer(200, { items: [{ site_id: 'grp_a', name: 'A', state: 'active' }] });
    expect(await new EmployeesService(ok).groups()).toEqual({ kind: 'ok', groups: [{ site_id: 'grp_a', name: 'A', state: 'active' }] });
    expect(ok).toHaveBeenCalledWith('/admin/v1/sites', { method: 'GET' });
    expect(await new EmployeesService(answer(403)).groups()).toEqual({ kind: 'failed' });
  });

  it('puts an edit with the version the row was read with (TC-TEN02-006-J22)', async () => {
    const transport = answer(200, { ...ROW, name: 'New' });
    expect((await new EmployeesService(transport).edit(ROW, 'New', 'grp_main', 'x')).kind).toBe('done');
    expect(transport).toHaveBeenCalledWith(`/admin/v1/employees/${ID}`, { method: 'PUT', body: { name: 'New', group_id: 'grp_main', custom_details: 'x', version: 'v1' } });
  });

  it.each([
    [400, undefined, { kind: 'invalid' }],
    [401, undefined, { kind: 'session_ended' }],
    [403, undefined, { kind: 'forbidden' }],
    [404, undefined, { kind: 'not_found' }],
    [409, refusal('changed'), { kind: 'changed' }],
    [409, refusal('id_in_group'), { kind: 'id_in_group' }],
    [409, refusal('invalid_transition'), { kind: 'invalid_transition' }],
    [409, {}, { kind: 'failed' }],
    [500, undefined, { kind: 'failed' }],
    [200, {}, { kind: 'failed' }],
  ])('maps change status %i %j (TC-TEN02-006-E21)', async (status, body, expected) => {
    expect(await new EmployeesService(answer(status, body)).edit(ROW, 'New', 'grp_main', '')).toEqual(expected);
    expect(await new EmployeesService(answer(status, body)).setActive(ID, 'deactivated')).toEqual(expected);
  });

  it('patches a state change (TC-TEN02-007-J21)', async () => {
    const transport = answer(200, { ...ROW, active: false });
    expect((await new EmployeesService(transport).setActive(ID, 'deactivated')).kind).toBe('done');
    expect(transport).toHaveBeenCalledWith(`/admin/v1/employees/${ID}`, { method: 'PATCH', body: { state: 'deactivated' } });
  });

  it('erases with DELETE and maps the answers (TC-API07-002-J70)', async () => {
    const transport = answer(200, { deletion_record_id: 'r-1' });
    expect(await new EmployeesService(transport).erase(ID)).toEqual({ kind: 'erased' });
    expect(transport).toHaveBeenCalledWith(`/admin/v1/employees/${ID}`, { method: 'DELETE' });
    expect(await new EmployeesService(answer(404)).erase(ID)).toEqual({ kind: 'not_found' });
    expect(await new EmployeesService(answer(403)).erase(ID)).toEqual({ kind: 'forbidden' });
    expect(await new EmployeesService(answer(401)).erase(ID)).toEqual({ kind: 'session_ended' });
    expect(await new EmployeesService(answer(500)).erase(ID)).toEqual({ kind: 'failed' });
  });

  it('never sends an erase for an id that is not an id (TC-API07-002-S70)', async () => {
    const transport = answer(200);
    expect(await new EmployeesService(transport).erase('../users')).toEqual({ kind: 'failed' });
    expect(transport).not.toHaveBeenCalled();
  });

  it('never sends an id that is not an id (TC-TEN02-007-S21)', async () => {
    const transport = answer(200);
    const service = new EmployeesService(transport);
    expect(await service.setActive('../users', 'active')).toEqual({ kind: 'failed' });
    expect(await service.edit({ ...ROW, id: 'x' }, 'N', 'g', '')).toEqual({ kind: 'failed' });
    expect(transport).not.toHaveBeenCalled();
  });
});
