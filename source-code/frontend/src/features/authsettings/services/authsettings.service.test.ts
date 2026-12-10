/**
 * @file     src/features/authsettings/services/authsettings.service.test.ts
 * @module   Sign-in settings
 * @description
 *   Tests of the sign-in settings calls.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-005
 * @subtask  ST-LGN01-005-FE-07
 * @contract C-LGN01-05
 */
import { describe, expect, it, vi } from 'vitest';

import { readSettings } from '../types/authsettings.types';
import { AuthSettingsService } from './authsettings.service';

const ITEM = { name: 'lock_limit', label: 'Wrong tries', value: 5, default: 5, min: 3, max: 20 };
const BODY = { items: [ITEM, { ...ITEM, name: 'idle_minutes', value: 15, default: 15, min: 5, max: 60 }], read_only: false, changed: [] };
const svc = (status: number, body: unknown) => {
  const t = vi.fn().mockResolvedValue({ status, body });
  return { service: new AuthSettingsService(t), t };
};

describe('AuthSettingsService (TC-LGN01-005-F10)', () => {
  it('reads the settings with GET', async () => {
    const a = svc(200, BODY);
    const r = await a.service.read();
    expect(r.kind === 'ok' && r.data.items.map((i) => i.value)).toEqual([5, 15]);
    expect(a.t).toHaveBeenCalledWith('GET', '/admin/v1/platform/auth-settings');
  });
  it('changes with PUT and only whole numbers under names of the right form', async () => {
    const a = svc(200, { ...BODY, changed: ['lock_limit'] });
    const r = await a.service.change({ lock_limit: 8 });
    expect(r.kind === 'ok' && r.data.changed).toEqual(['lock_limit']);
    expect(a.t).toHaveBeenCalledWith('PUT', '/admin/v1/platform/auth-settings', { lock_limit: 8 });
    for (const bad of [{}, { lock_limit: 1.5 }, { 'lock limit': 4 }, { '../x': 4 }]) expect((await a.service.change(bad as never)).kind).toBe('invalid');
    expect(a.t).toHaveBeenCalledTimes(1);
  });
  it('turns each status into its own kind and refuses an answer in the wrong shape', async () => {
    for (const [status, kind] of [[400, 'invalid'], [401, 'session_ended'], [403, 'forbidden'], [429, 'rate_limited'], [500, 'failed'], [0, 'failed']] as const) expect((await svc(status, undefined).service.read()).kind).toBe(kind);
    expect((await svc(200, { nonsense: 1 }).service.read()).kind).toBe('failed');
    expect(readSettings({ items: [{ ...ITEM, min: 9, max: 3 }] })).toBeNull();
    expect(readSettings({ items: [{ ...ITEM, value: '5' }] })).toBeNull();
  });
});
