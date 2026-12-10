/**
 * @file     src/features/monitoring/services/policyChanges.service.test.ts
 * @module   Audit log
 * @description
 *   Tests of PolicyChangesService.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-06
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN06-004
 * @subtask  ST-TEN06-004-FE-05
 */
import { describe, expect, it, vi } from 'vitest';

import { POLICY_CHANGES_API, PolicyChangesService } from './policyChanges.service';

const OK = { months: 12, items: [] };

describe('PolicyChangesService (TC-TEN06-004-F02)', () => {
  it('reads the list from the logs route', async () => {
    const transport = vi.fn().mockResolvedValue({ status: 200, body: OK });
    expect(await new PolicyChangesService(transport).list()).toEqual({ kind: 'ok', list: OK });
    expect(transport).toHaveBeenCalledWith(POLICY_CHANGES_API, 'json');
  });
  it.each([[401, 'session_ended'], [403, 'forbidden'], [500, 'failed'], [0, 'failed']])('maps %s to %s', async (status, kind) => {
    expect((await new PolicyChangesService(vi.fn().mockResolvedValue({ status, body: undefined })).list()).kind).toBe(kind);
  });
  it('treats an answer of the wrong shape as failed', async () => {
    expect((await new PolicyChangesService(vi.fn().mockResolvedValue({ status: 200, body: { months: 12 } })).list()).kind).toBe('failed');
  });
});
