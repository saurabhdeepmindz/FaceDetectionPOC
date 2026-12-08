/**
 * @file     src/features/sites/types/sites.types.test.ts
 * @module   Sites
 * @description
 *   Tests of the entry readers.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-04
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN04-006, US-TEN04-007, US-TEN04-008, US-TEN04-009, US-TEN04-010
 * @subtask  ST-TEN04-006-FE-01
 * @contract C-TEN04-01
 */
import { describe, expect, it } from 'vitest';

import { readSite, readSites } from './sites.types';

const ROW = { site_id: 'grp_0123456789abcdef0123', name: 'Main gate', state: 'active', employee_count: 3 };

describe('readSites', () => {
  it('accepts a complete list (TC-TEN04-006-J20)', () => {
    expect(readSites({ items: [ROW] })).toEqual([ROW]);
    expect(readSites({ items: [] })).toEqual([]);
  });

  it.each([null, [], { items: 'x' }, { items: [{ ...ROW, site_id: 'x' }] }, { items: [{ ...ROW, employee_count: -1 }] }, { items: [{ ...ROW, employee_count: 1.5 }] }, { items: [{ ...ROW, employee_count: '3' }] }, { items: [{ ...ROW, name: 5 }] }, { items: [ROW, null] }])('refuses %j (TC-TEN04-006-E20)', (body) => {
    expect(readSites(body)).toBeNull();
  });
});

describe('readSite', () => {
  it('accepts one entry and refuses a damaged one (TC-TEN04-007-J20)', () => {
    expect(readSite(ROW)).toEqual(ROW);
    expect(readSite({ ...ROW, state: undefined })).toBeNull();
    expect(readSite('x')).toBeNull();
  });
});
