/**
 * @file     src/features/monitoring/types/auditLog.types.test.ts
 * @module   Audit log
 * @description
 *   Tests of the audit log readers.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-07
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN07-002, US-TEN07-003, US-TEN07-004
 * @subtask  ST-TEN07-002-FE-07
 * @contract C-TEN07-01, C-TEN07-02, C-TEN07-03
 */
import { describe, expect, it } from 'vitest';

import { readLogDetail, readLogPage } from './auditLog.types';

const ROW = { check_id: 'req-1', time: '2026-12-08T10:00:00+00:00', key_prefix: 'fdk_a', group: 'g1', call: 'verify', outcome: 'matched', reason_code: null, total_ms: 12.5, photos: 1 };
const PAGE = { rows: [ROW], next_cursor: null, from: '2026-12-02', to: '2026-12-08', retention_days: 92, empty: false };

describe('readLogPage device (TC-API10-007-F01)', () => {
  it('reads a device name when there is one and none when it is missing or not text', () => {
    const base = { check_id: 'r1', time: '2026-12-08T10:00:00+00:00', key_prefix: 'fdd_a', group: 'g', call: 'verify', outcome: 'matched', reason_code: null, total_ms: 1, photos: 1 };
    const page = (r: object) => ({ rows: [r], next_cursor: null, from: '2026-12-02', to: '2026-12-08', retention_days: 92, empty: false });
    expect(readLogPage(page({ ...base, device: 'Gate' }))?.rows[0].device).toBe('Gate');
    expect(readLogPage(page(base))?.rows[0].device).toBeNull();
    expect(readLogPage(page({ ...base, device: 5 }))?.rows[0].device).toBeNull();
  });
});

describe('readLogPage (TC-TEN07-002-F01)', () => {
  it('reads a good page', () => {
    expect(readLogPage(PAGE)?.rows[0].check_id).toBe('req-1');
    expect(readLogPage({ ...PAGE, next_cursor: 'abc' })?.next_cursor).toBe('abc');
  });
  it('refuses anything missing or of the wrong kind', () => {
    for (const bad of [null, 'x', {}, { ...PAGE, rows: 'no' }, { ...PAGE, from: 'monday' }, { ...PAGE, empty: 'no' }, { ...PAGE, retention_days: '92' }, { ...PAGE, rows: [{ ...ROW, photos: 'x' }] }, { ...PAGE, rows: [{ ...ROW, reason_code: 5 }] }, { ...PAGE, rows: [{ ...ROW, total_ms: 'fast' }] }, { ...PAGE, rows: [null] }]) {
      expect(readLogPage(bad)).toBeNull();
    }
  });
});

describe('readLogDetail (TC-TEN07-003-F01)', () => {
  const DETAIL = { ...ROW, steps: { detect: 4 }, strictness: 'medium', liveness_pass_mark: 0.5 };
  it('reads a check with its steps', () => {
    expect(readLogDetail(DETAIL)?.steps).toEqual({ detect: 4 });
    expect(readLogDetail({ ...DETAIL, strictness: null, liveness_pass_mark: null })?.strictness).toBeNull();
  });
  it('refuses a bad step or a missing field', () => {
    for (const bad of [null, { ...DETAIL, steps: { detect: 'x' } }, { ...DETAIL, strictness: 3 }, { ...DETAIL, liveness_pass_mark: 'x' }, { ...ROW }]) {
      expect(readLogDetail(bad)).toBeNull();
    }
  });
});
