/**
 * @file     src/features/approvals/types/resetRequests.types.test.ts
 * @module   Approvals
 * @description
 *   Tests of the open request reader.
 *   In plain words: good rows are read; any odd row makes the answer null.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-011
 * @subtask  ST-LGN01-011-FE-03
 */
import { describe, expect, it } from 'vitest';

import { readOpenRequests } from './resetRequests.types';

const ROW = { id: '11111111-1111-4111-8111-111111111111', username: 'v@a.example', role: 'tenant_viewer', kind: 'both', requested_at: '2026-12-08T09:00:00+00:00', expires_at: '2026-12-15T09:00:00+00:00', locked: false };

describe('readOpenRequests', () => {
  it('reads a list and an empty list (TC-LGN01-011-J02)', () => {
    expect(readOpenRequests({ items: [ROW] })).toEqual([{ id: ROW.id, username: 'v@a.example', role: 'tenant_viewer', kind: 'both', requestedAt: ROW.requested_at, expiresAt: ROW.expires_at, locked: false }]);
    expect(readOpenRequests({ items: [] })).toEqual([]);
  });

  it.each([null, 5, 'x', [], {}, { items: 'no' }, { items: [null] }, { items: [{ ...ROW, id: 'nope' }] }, { items: [{ ...ROW, kind: 'sms' }] }, { items: [{ ...ROW, locked: 'no' }] }, { items: [{ ...ROW, requested_at: 'yesterday' }] }, { items: [ROW, { ...ROW, username: 5 }] }])(
    'gives null for %j (TC-LGN01-011-E01)',
    (body) => expect(readOpenRequests(body)).toBeNull(),
  );
});
