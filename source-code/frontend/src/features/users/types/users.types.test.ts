/**
 * @file     src/features/users/types/users.types.test.ts
 * @module   Users
 * @description
 *   Tests of readUsers.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-003
 * @subtask  ST-LGN01-003-FE-01
 * @contract C-LGN01-03
 */
import { describe, expect, it } from 'vitest';

import { readReadOnly, readUsers } from './users.types';

const ROW = {
  id: '11111111-1111-4111-8111-111111111111',
  username: 'v@a.example',
  role: 'tenant_viewer',
  status: 'active',
  locked: false,
  tenant_id: 'x',
};

describe('readUsers', () => {
  it('reads a complete list and drops the fields it does not use (TC-LGN01-003-J20)', () => {
    expect(readUsers({ items: [ROW] })).toEqual([
      {
        id: ROW.id,
        username: ROW.username,
        role: ROW.role,
        status: 'active',
        locked: false,
      },
    ]);
    expect(readUsers({ items: [] })).toEqual([]);
  });

  it.each([null, 'x', [], { items: 'x' }, { items: [{ ...ROW, locked: 'no' }] }, { items: [{ ...ROW, id: 'short' }] }, { items: [ROW, 5] }, { items: [{ ...ROW, username: 5 }] }])('refuses %j (TC-LGN01-003-E20)', (body) => {
    expect(readUsers(body)).toBeNull();
  });
});

describe('readReadOnly (TC-PLT04-014-J20)', () => {
  it('is true only for read_only: true', () => {
    expect(readReadOnly({ items: [], read_only: true })).toBe(true);
    expect([{ items: [] }, { read_only: 'true' }, { read_only: false }, null, 'x', []].map(readReadOnly)).toEqual([false, false, false, false, false, false]);
  });
});
