/**
 * @file     src/features/api-keys/types/keys.types.test.ts
 * @module   ApiKeys
 * @description
 *   Tests of the key readers.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-05
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN05-001, US-TEN05-002, US-TEN05-003
 * @subtask  ST-TEN05-001-FE-01
 * @contract C-TEN05-01
 */
import { describe, expect, it } from 'vitest';

import { readCreated, readKeys } from './keys.types';

const ROW = { key_id: 'fdk_abcdefgh1234', label: 'Gate', scopes: ['enroll'], status: 'active', created_at: '2026-12-08T10:00:00Z', last_used_at: null, revoked_at: null };

describe('readKeys', () => {
  it('accepts a complete list (TC-TEN05-001-J20)', () => {
    expect(readKeys({ items: [ROW] })).toEqual([ROW]);
    expect(readKeys({ items: [] })).toEqual([]);
  });

  it.each([null, [], { items: 'x' }, { items: [{ ...ROW, key_id: 'abc' }] }, { items: [{ ...ROW, scopes: 'enroll' }] }, { items: [{ ...ROW, last_used_at: 5 }] }, { items: [{ ...ROW, status: undefined }] }, { items: [ROW, null] }])('refuses %j (TC-TEN05-001-E20)', (body) => {
    expect(readKeys(body)).toBeNull();
  });
});

describe('readCreated', () => {
  const MADE = { key_id: 'fdk_abcdefgh1234', key: 'fdk_abcdefgh1234.secretpart', label: 'Gate', scopes: ['enroll'] };

  it('accepts a key that starts with its id (TC-TEN05-002-J20)', () => {
    expect(readCreated(MADE)).toEqual(MADE);
  });

  it.each([null, {}, { ...MADE, key: 'other.secret' }, { ...MADE, key_id: 'nope' }, { ...MADE, scopes: [1] }, { ...MADE, label: 5 }])('refuses %j (TC-TEN05-002-E20)', (body) => {
    expect(readCreated(body)).toBeNull();
  });
});
