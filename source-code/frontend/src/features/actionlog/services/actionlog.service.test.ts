/**
 * @file     src/features/actionlog/services/actionlog.service.test.ts
 * @module   Platform action log
 * @description
 *   Tests of the Action Log reader and call.
 * * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-04
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT04-007
 * @subtask  ST-PLT04-007-FE-01
 * @contract C-PLT04-07
 */
import { describe, expect, it, vi } from 'vitest';

import { readLogPage } from '../types/actionlog.types';
import { ActionLogService } from './actionlog.service';

const ROW = { id: 9, at: '2026-12-08T10:00:00+00:00', by: 'ab***@x.com', action: 'role_changed', target: null, result: 'success' };
const svc = (status: number, body: unknown) => {
  const t = vi.fn().mockResolvedValue({ status, body });
  return { service: new ActionLogService(t), t };
};

describe('ActionLogService (TC-PLT04-007-F01)', () => {
  it('reads with GET, sends only checked dates and a whole cursor', async () => {
    const a = svc(200, { items: [ROW], next_before: 4 });
    const r = await a.service.read({ from: '2026-12-01', to: '2026-12-08' }, 9);
    expect(r.kind === 'ok' && r.page.next_before).toBe(4);
    expect(a.t).toHaveBeenCalledWith('/admin/v1/platform-audit?from=2026-12-01&to=2026-12-08&before=9');
    await a.service.read({ from: '1 Dec&x=1', to: 'x' }, 1.5);
    expect(a.t).toHaveBeenLastCalledWith('/admin/v1/platform-audit');
  });
  it('turns each status into its own kind', async () => {
    for (const [status, kind] of [[400, 'invalid'], [422, 'invalid'], [401, 'session_ended'], [403, 'forbidden'], [500, 'failed'], [0, 'failed']] as const) {
      expect((await svc(status, undefined).service.read({})).kind).toBe(kind);
    }
    expect((await svc(200, { nonsense: true }).service.read({})).kind).toBe('failed');
  });
  it('reads a page and refuses a half-read one', () => {
    expect(readLogPage({ items: [ROW], next_before: null })?.items).toHaveLength(1);
    expect(readLogPage({ items: [ROW, { id: 'x' }] })).toBeNull();
    expect(readLogPage(null)).toBeNull();
  });
});
