/**
 * @file     src/features/tenants/services/tenant-limits.service.test.ts
 * @module   Tenant limits
 * @description
 *   Tests of the calls for the switches and the allowance.
 *   In plain words: each status has its own answer; a bad id is never sent; only the given switches go.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-02
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT02-009, US-PLT02-010
 * @subtask  ST-PLT02-009-FE-06
 * @contract C-PLT02-03
 */
import { describe, expect, it, vi } from 'vitest';

import { TenantLimitsService } from './tenant-limits.service';

const ID = 'a1b2c3d4-0000-4000-8000-000000000001';
const FEATURES = { features: { infrared: true, standalone_liveness: false } };
const ALLOWANCE = { month: '2026-12-01', monthly_allowance: 1000, used: 10, percent: 1, warned: false };
const svc = (status: number, body: unknown) => {
  const transport = vi.fn(async () => ({ status, body }));
  return { service: new TenantLimitsService(transport), transport };
};

describe('TenantLimitsService (TC-PLT02-009-J02)', () => {
  it('reads the switches and the allowance from their own paths', async () => {
    const a = svc(200, FEATURES);
    expect(await a.service.getFeatures(ID)).toEqual({ kind: 'ok', features: FEATURES.features });
    expect(a.transport).toHaveBeenCalledWith(`/admin/v1/tenants/${ID}/features`, { method: 'GET' });
    const b = svc(200, ALLOWANCE);
    expect(await b.service.getAllowance(ID)).toEqual({ kind: 'ok', allowance: ALLOWANCE });
    expect(b.transport).toHaveBeenCalledWith(`/admin/v1/tenants/${ID}/allowance`, { method: 'GET' });
  });

  it('sends only the switches given and shows the answer', async () => {
    const a = svc(200, FEATURES);
    expect(await a.service.setFeatures(ID, { infrared: true })).toEqual({ kind: 'ok', features: FEATURES.features });
    expect(a.transport).toHaveBeenCalledWith(`/admin/v1/tenants/${ID}/features`, { method: 'PUT', body: { features: { infrared: true } } });
  });

  it('gives each status its own result', async () => {
    const expected: [number, string][] = [[400, 'invalid'], [401, 'session_ended'], [403, 'forbidden'], [404, 'not_found'], [409, 'not_allowed'], [500, 'failed'], [0, 'failed']];
    for (const [status, kind] of expected) {
      const a = svc(status, undefined);
      expect(await a.service.getFeatures(ID)).toEqual({ kind });
      expect(await a.service.setFeatures(ID, { infrared: true })).toEqual({ kind });
      expect(await a.service.getAllowance(ID)).toEqual({ kind });
    }
  });

  it('treats a reply of the wrong shape as failed', async () => {
    const a = svc(200, { features: { infrared: 1 } });
    expect(await a.service.getFeatures(ID)).toEqual({ kind: 'failed' });
    expect(await a.service.setFeatures(ID, { infrared: true })).toEqual({ kind: 'failed' });
    expect(await a.service.getAllowance(ID)).toEqual({ kind: 'failed' });
  });

  it('never sends an id of another form', async () => {
    const a = svc(200, FEATURES);
    for (const bad of ['', 'x', '../admin', 'a/b', `${ID}?x=1`]) {
      expect(await a.service.getFeatures(bad)).toEqual({ kind: 'failed' });
      expect(await a.service.setFeatures(bad, { infrared: true })).toEqual({ kind: 'failed' });
      expect(await a.service.getAllowance(bad)).toEqual({ kind: 'failed' });
    }
    expect(a.transport).not.toHaveBeenCalled();
  });
});
