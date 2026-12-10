/**
 * @file     src/features/parameters/services/parameters.service.test.ts
 * @module   Tenant parameters
 * @description
 *   Tests of the calls of the parameter screens.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-05
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT05-003, US-PLT05-004, US-PLT05-006, US-PLT05-008
 * @subtask  ST-PLT05-003-FE-07
 * @contract C-PLT05-03, C-PLT05-04, C-PLT05-05, C-PLT05-07
 */
import { describe, expect, it, vi } from 'vitest';

import { ParametersService, queryOf } from './parameters.service';

const REQ = { id: 5, key: 'dashboard_default_days', old_value: 7, new_value: 14, reason: 'Longer view', state: 'waiting', origin: 'tenant', requested_by: 'ab***@x.com', requested_at: '2026-12-08T10:00:00+00:00', decided_by: null, decided_at: null, decision_note: null };
const ITEM = { key: 'dashboard_default_days', name: 'Days shown by the Dashboard at first', unit: 'days', default: 7, min: 1, max: 92, safe: null, value: 7, source: 'default', waiting: null, last_decision: null };
const SAFE = { key: 'export_row_limit', name: 'Rows in one CSV export', unit: 'rows', default: 100000, min: 1000, max: 100000, safe: 'down', value: 100000, source: 'default', waiting: null, last_decision: null };
const STRICT = { key: 'min_face_px', name: 'Smallest face (pixels)', unit: 'pixels', default: 80, min: 40, max: 300, safe: null, value: 80, source: 'default', waiting: null, last_decision: null };

const svc = (status: number, body: unknown) => {
  const t = vi.fn().mockResolvedValue({ status, body });
  return { service: new ParametersService(t), t };
};
const UUID = '8e829dcd-2be8-424c-961b-487f66874db4';

describe('ParametersService (TC-PLT05-003-F02)', () => {
  it('lists with GET and no tenant', async () => {
    const a = svc(200, { items: [ITEM], read_only: false });
    expect((await a.service.list()).kind).toBe('ok');
    expect(a.t).toHaveBeenCalledWith('GET', '/admin/v1/parameters');
  });
  it('asks with key, whole value and trimmed reason; refuses a bad key or a fraction before a call', async () => {
    const a = svc(201, REQ);
    expect((await a.service.ask('dashboard_default_days', 14, '  Longer view ')).kind).toBe('ok');
    expect(a.t).toHaveBeenCalledWith('POST', '/admin/v1/parameter-requests', { key: 'dashboard_default_days', value: 14, reason: 'Longer view' });
    expect(await a.service.ask('Bad Key', 14, 'abc')).toEqual({ kind: 'invalid' });
    expect(await a.service.ask('export_row_limit', 1.5, 'abc')).toEqual({ kind: 'invalid' });
    expect(a.t).toHaveBeenCalledTimes(1);
  });
  it('withdraws with DELETE and refuses an id that is not a whole number above zero', async () => {
    const a = svc(204, undefined);
    expect(await a.service.withdraw(5)).toEqual({ kind: 'ok' });
    expect(a.t).toHaveBeenCalledWith('DELETE', '/admin/v1/parameter-requests/5');
    expect(await a.service.withdraw(0)).toEqual({ kind: 'not_found' });
    expect(await a.service.withdraw(1.5)).toEqual({ kind: 'not_found' });
    expect(a.t).toHaveBeenCalledTimes(1);
  });
  it('approves and rejects with the id in the address and only a note or a reason in the body', async () => {
    const a = svc(200, { ...REQ, state: 'approved' });
    expect((await a.service.approve(5, '  ')).kind).toBe('ok');
    expect(a.t).toHaveBeenLastCalledWith('POST', '/admin/v1/platform/parameter-requests/5/approve', { note: null });
    await a.service.approve(5, ' fine ');
    expect(a.t).toHaveBeenLastCalledWith('POST', '/admin/v1/platform/parameter-requests/5/approve', { note: 'fine' });
    await a.service.reject(5, ' Not now ');
    expect(a.t).toHaveBeenLastCalledWith('POST', '/admin/v1/platform/parameter-requests/5/reject', { reason: 'Not now' });
    expect(await a.service.approve(-1, '')).toEqual({ kind: 'not_found' });
    expect(await a.service.reject(0, 'abc')).toEqual({ kind: 'not_found' });
  });
  it('reads the queue by state and the history by filter; a typed value can never add a parameter', async () => {
    const a = svc(200, { items: [REQ], next_before: null, read_only: false });
    await a.service.queue('waiting', UUID);
    expect(a.t).toHaveBeenLastCalledWith('GET', `/admin/v1/platform/parameter-requests?state=waiting&tenant=${UUID}`);
    await a.service.queue('waiting', 'x&admin=1');
    expect(a.t).toHaveBeenLastCalledWith('GET', '/admin/v1/platform/parameter-requests?state=waiting');
    await a.service.history({ from: '2026-12-01', to: '2026-12-08', key: 'export_row_limit' }, 9);
    expect(a.t).toHaveBeenLastCalledWith('GET', '/admin/v1/parameter-history?before=9&from=2026-12-01&to=2026-12-08&key=export_row_limit');
    expect(queryOf({ from: '2026-12-01&x=1', key: 'a b', tenant: 'nope' })).toBe('');
    expect(queryOf({})).toBe('');
  });
  it('exports the same filter as a CSV with one byte-order mark', async () => {
    const a = svc(200, '\uFEFFid,key\n1,x\n');
    const r = await a.service.exportHistory({ from: '2026-12-01' });
    expect(r).toEqual({ kind: 'ok', text: '\uFEFFid,key\n1,x\n', filename: 'parameter-history.csv' });
    expect(a.t).toHaveBeenCalledWith('GET', '/admin/v1/parameter-history/export?from=2026-12-01', undefined, true);
    expect((await svc(200, '').service.exportHistory({})).kind).toBe('failed');
    expect((await svc(429, undefined).service.exportHistory({})).kind).toBe('rate_limited');
  });
  it('turns each status into its own kind and a misshapen answer into failed', async () => {
    for (const [status, kind] of [[400, 'invalid'], [401, 'session_ended'], [403, 'forbidden'], [404, 'not_found'], [409, 'conflict'], [429, 'rate_limited'], [500, 'failed'], [0, 'failed']] as const) {
      expect((await svc(status, undefined).service.list()).kind).toBe(kind);
      expect((await svc(status, undefined).service.ask('export_row_limit', 5000, 'abc')).kind).toBe(kind);
    }
    expect((await svc(200, { nonsense: true }).service.list()).kind).toBe('failed');
    expect((await svc(201, { nonsense: true }).service.ask('export_row_limit', 5000, 'abc')).kind).toBe('failed');
    expect((await svc(200, { nonsense: true }).service.history({})).kind).toBe('failed');
  });
});

describe('ParametersService direct change (TC-PLT05-005-F10)', () => {
  const T = '0b9f6d0e-3c1e-4f0a-9d0b-1f0a5c2f7a11';
  const ITEM = { key: 'dashboard_default_days', name: 'Days', unit: 'days', default: 7, min: 1, max: 92, value: 7, source: 'default' };
  it('reads the values of one tenant with GET and only for an id of the right form', async () => {
    const a = svc(200, { tenant_id: T, tenant: 'Alpha Co', items: [ITEM], read_only: false });
    const r = await a.service.tenantValues(T);
    expect(r.kind === 'ok' && r.data.tenant).toBe('Alpha Co');
    expect(a.t).toHaveBeenCalledWith('GET', `/admin/v1/platform/tenants/${T}/parameters`);
    expect((await a.service.tenantValues('../x')).kind).toBe('not_found');
    expect((await svc(200, { items: [ITEM], read_only: false }).service.tenantValues(T)).kind).toBe('failed');
    expect((await svc(403, undefined).service.tenantValues(T)).kind).toBe('forbidden');
    expect((await svc(404, undefined).service.tenantValues(T)).kind).toBe('not_found');
  });
  it('changes with PUT, a trimmed reason and a whole number; a bad key or id is refused before any call (TC-PLT05-005-F11)', async () => {
    const a = svc(200, { id: 4, key: 'dashboard_default_days', old_value: 7, new_value: 30, reason: 'Agreed', state: 'approved', origin: 'platform', requested_by: 'ab', requested_at: '2026-12-09T10:00:00+00:00', decided_by: 'ab', decided_at: null, decision_note: null });
    expect((await a.service.setDirect(T, 'dashboard_default_days', 30, '  Agreed ')).kind).toBe('ok');
    expect(a.t).toHaveBeenCalledWith('PUT', `/admin/v1/platform/tenants/${T}/parameters/dashboard_default_days`, { value: 30, reason: 'Agreed' });
    for (const bad of [['../x', 'dashboard_default_days', 30], [T, '../x', 30], [T, 'dashboard_default_days', 1.5]] as const) expect((await a.service.setDirect(bad[0], bad[1], bad[2], 'why')).kind).toBe('invalid');
    expect(a.t).toHaveBeenCalledTimes(1);
    expect((await svc(409, undefined).service.setDirect(T, 'dashboard_default_days', 30, 'why')).kind).toBe('conflict');
  });
});

describe('ParametersService dismiss and notices (TC-PLT05-009-F10)', () => {
  it('posts the dismissal for a whole request number only', async () => {
    const a = svc(204, undefined);
    expect((await a.service.dismiss(5)).kind).toBe('ok');
    expect(a.t).toHaveBeenCalledWith('POST', '/admin/v1/parameter-requests/5/seen', {});
    for (const bad of [0, -1, 1.5]) expect((await a.service.dismiss(bad)).kind).toBe('not_found');
    expect(a.t).toHaveBeenCalledTimes(1);
    expect((await svc(404, undefined).service.dismiss(5)).kind).toBe('not_found');
    expect((await svc(403, undefined).service.dismiss(5)).kind).toBe('forbidden');
  });
  it('reads the notices of the list and ignores one that is not a request', async () => {
    const good = { id: 5, key: 'dashboard_default_days', old_value: 7, new_value: 14, reason: 'Longer view', state: 'approved', origin: 'tenant', requested_by: 'ab', requested_at: '2026-12-08T10:00:00+00:00', decided_by: 'x', decided_at: null, decision_note: null };
    const r = await svc(200, { items: [], read_only: false, notices: [good, { nonsense: 1 }] }).service.list();
    expect(r.kind === 'ok' && r.data.notices.map((n) => n.id)).toEqual([5]);
    const none = await svc(200, { items: [], read_only: false }).service.list();
    expect(none.kind === 'ok' && none.data.notices).toEqual([]);
  });
});

