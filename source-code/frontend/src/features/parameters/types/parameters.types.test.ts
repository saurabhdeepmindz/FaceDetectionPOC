/**
 * @file     src/features/parameters/types/parameters.types.test.ts
 * @module   Tenant parameters
 * @description
 *   Tests of the readers of the parameter answers.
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
import { describe, expect, it } from 'vitest';

import { readParameters, readRequest, readRequests } from './parameters.types';

const REQ = { id: 5, key: 'dashboard_default_days', old_value: 7, new_value: 14, reason: 'Longer view', state: 'waiting', origin: 'tenant', requested_by: 'ab***@x.com', requested_at: '2026-12-08T10:00:00+00:00', decided_by: null, decided_at: null, decision_note: null };
const ITEM = { key: 'dashboard_default_days', name: 'Days shown by the Dashboard at first', unit: 'days', default: 7, min: 1, max: 92, safe: null, value: 7, source: 'default', waiting: null, last_decision: null };
const SAFE = { key: 'export_row_limit', name: 'Rows in one CSV export', unit: 'rows', default: 100000, min: 1000, max: 100000, safe: 'down', value: 100000, source: 'default', waiting: null, last_decision: null };
const STRICT = { key: 'min_face_px', name: 'Smallest face (pixels)', unit: 'pixels', default: 80, min: 40, max: 300, safe: null, value: 80, source: 'default', waiting: null, last_decision: null };

describe('readers (TC-PLT05-003-F01)', () => {
  it('reads a request, an item list and a page', () => {
    expect(readRequest(REQ)?.new_value).toBe(14);
    expect(readParameters({ items: [ITEM, { ...SAFE, waiting: REQ }], read_only: false })?.items).toHaveLength(2);
    expect(readRequests({ items: [REQ], next_before: 4, read_only: true })).toMatchObject({ next_before: 4, read_only: true });
  });
  it('refuses a missing field, a wrong state or origin, and a half-read list', () => {
    expect(readRequest({ ...REQ, id: 'x' })).toBeNull();
    expect(readRequest({ ...REQ, state: 'done' })).toBeNull();
    expect(readRequest({ ...REQ, origin: 'someone' })).toBeNull();
    expect(readParameters({ items: [ITEM, { key: 'x' }], read_only: false })).toBeNull();
    expect(readParameters({ items: [{ ...ITEM, waiting: { id: 'x' } }], read_only: false })).toBeNull();
    expect(readParameters({ items: [ITEM] })).toBeNull();
    expect(readRequests({ items: [REQ, 1] })).toBeNull();
    expect(readRequests(null)).toBeNull();
  });
  it('keeps the tenant fields of a platform row and drops the ones of the wrong kind', () => {
    expect(readRequest({ ...REQ, tenant: 'Alpha', tenant_id: 't-1', days_waiting: 3 })).toMatchObject({ tenant: 'Alpha', tenant_id: 't-1', days_waiting: 3 });
    expect(readRequest({ ...REQ, tenant: 5, days_waiting: 'x' })).toMatchObject({ tenant: undefined, days_waiting: null });
  });
});
