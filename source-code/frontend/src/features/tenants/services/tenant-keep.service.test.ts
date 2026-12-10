/**
 * @file     src/features/tenants/services/tenant-keep.service.test.ts
 * @module   Tenant administration
 * @description
 *   Tests of the keep-period call.
 *   In plain words: each status has its own answer; a bad id is never sent.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT01-014
 * @subtask  ST-PLT01-014-FE-02
 * @contract C-PLT01-14
 * @owasp    A01
 */
import { describe, expect, it, vi } from 'vitest';

import { TenantKeepService } from './tenant-keep.service';

const ID = 'a1b2c3d4-0000-4000-8000-000000000001';
const svc = (status: number, body: unknown = null) => {
  const transport = vi.fn(async () => ({ status, body }));
  return { service: new TenantKeepService(transport), transport };
};

describe('TenantKeepService (TC-PLT01-014-F20)', () => {
  it('sends the months to the keep-period path and reads the answer', async () => {
    const { service, transport } = svc(200, { keep_months: 24 });
    expect(await service.setKeepMonths(ID, 24)).toEqual({ kind: 'ok', months: 24 });
    expect(transport).toHaveBeenCalledWith(`/admin/v1/tenants/${ID}/keep-period`, { method: 'PUT', body: { keep_months: 24 } });
  });

  it('maps each status', async () => {
    for (const [status, kind] of [[400, 'invalid'], [401, 'session_ended'], [403, 'forbidden'], [404, 'not_found'], [500, 'failed']] as const) {
      expect(await svc(status).service.setKeepMonths(ID, 12)).toEqual({ kind });
    }
  });

  it('treats an answer without a whole number as failed and never sends a bad id', async () => {
    expect(await svc(200, { keep_months: 'x' }).service.setKeepMonths(ID, 12)).toEqual({ kind: 'failed' });
    const { service, transport } = svc(200, { keep_months: 12 });
    expect(await service.setKeepMonths('../x', 12)).toEqual({ kind: 'failed' });
    expect(transport).not.toHaveBeenCalled();
  });
});
