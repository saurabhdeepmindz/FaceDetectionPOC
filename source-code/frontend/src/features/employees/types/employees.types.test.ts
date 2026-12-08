/**
 * @file     src/features/employees/types/employees.types.test.ts
 * @module   Employees
 * @description
 *   Tests of the readers.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-02
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN02-005, US-TEN02-006, US-TEN02-007, US-TEN02-009
 * @subtask  ST-TEN02-005-FE-01
 * @contract C-TEN02-01
 */
import { describe, expect, it } from 'vitest';

import { readEmployee, readGroups, readPage } from './employees.types';

const ROW = { id: '11111111-1111-4111-8111-111111111111', employee_id: 'E-1001', name: 'Asha Rao', group_id: 'grp_main', group_name: 'Main gate', active: true, has_face_data: true, custom_details: '', version: 'v1' };

describe('readPage', () => {
  it('accepts a page with or without a next cursor (TC-TEN02-005-J20)', () => {
    expect(readPage({ items: [ROW], next_cursor: 'abc' })).toEqual({ items: [ROW], next_cursor: 'abc' });
    expect(readPage({ items: [{ ...ROW, group_name: null }], next_cursor: null })?.items[0].group_name).toBeNull();
  });

  it.each([null, [], { items: 'x', next_cursor: null }, { items: [], next_cursor: 5 }, { items: [{ ...ROW, id: 'x' }], next_cursor: null }, { items: [{ ...ROW, active: 'yes' }], next_cursor: null }, { items: [{ ...ROW, version: 1 }], next_cursor: null }, { items: [ROW, null], next_cursor: null }])('refuses %j (TC-TEN02-005-E20)', (body) => {
    expect(readPage(body)).toBeNull();
  });

  it('keeps no field it was not told about, so a face template cannot ride along (TC-TEN02-005-S20)', () => {
    const row = readEmployee({ ...ROW, embedding: [0.1], template: 'x' });
    expect(row && Object.keys(row).sort()).toEqual(Object.keys(ROW).sort());
  });
});

describe('readGroups', () => {
  it('reads the group choices and refuses a damaged list (TC-TEN02-006-J20)', () => {
    expect(readGroups({ items: [{ site_id: 'grp_a', name: 'A', state: 'active', employee_count: 1 }] })).toEqual([{ site_id: 'grp_a', name: 'A', state: 'active' }]);
    expect(readGroups({ items: [{ site_id: 1 }] })).toBeNull();
    expect(readGroups(null)).toBeNull();
  });
});
