/**
 * @file     src/features/devices/services/devices.service.test.ts
 * @module   Device registry
 * @description Tests of the devices service and the readers.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-API-10
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-API10-003, US-API10-005
 * @subtask  ST-API10-003-FE-09
 * @contract C-API10-03
 */
import { describe, expect, it, vi } from 'vitest';

import { readDevice, readDevices, readIssued } from '../types/devices.types';
import { DevicesService } from './devices.service';

const ID = '0b9f6d0e-3c1e-4f0a-9d0b-1f0a5c2f7a11';
const DEV = { id: ID, name: 'Front desk', type: 'usb_camera', type_name: 'USB camera on a PC', status: 'pending', created_by: 'ab', created_at: '2026-12-09T10:00:00+00:00', paired_at: null, last_seen_at: null, key_id: null, pairing_expires_at: null, rate_limit_per_minute: null };
const TYPES = [{ key: 'usb_camera', name: 'USB camera on a PC', tier: 2, photos: 3, infrared: false, credential: 'device_key' }];
const svc = (status: number, body: unknown) => {
  const t = vi.fn().mockResolvedValue({ status, body });
  return { service: new DevicesService(t), t };
};

describe('DevicesService (TC-API10-003-F10)', () => {
  it('lists with GET and reads the answer', async () => {
    const a = svc(200, { items: [DEV], types: TYPES, read_only: true });
    const r = await a.service.list();
    expect(r.kind === 'ok' && r.data.read_only && r.data.items[0].name).toBe('Front desk');
    expect(a.t).toHaveBeenCalledWith('GET', '/admin/v1/devices');
  });
  it('registers with a trimmed name and gives the code once', async () => {
    const a = svc(201, { ...DEV, pairing_code: 'ABCD-2345', pairing_expires_at: '2026-12-09T10:15:00+00:00' });
    const r = await a.service.register('  Front desk ', 'usb_camera');
    expect(r.kind === 'ok' && r.issued.code).toBe('ABCD-2345');
    expect(a.t).toHaveBeenCalledWith('POST', '/admin/v1/devices', { name: 'Front desk', type: 'usb_camera' });
  });
  it('renames, revokes and asks for a new code only for an id of the right form', async () => {
    const a = svc(200, DEV);
    expect((await a.service.rename(ID, ' Gate ')).kind).toBe('ok');
    expect(a.t).toHaveBeenLastCalledWith('POST', `/admin/v1/devices/${ID}/rename`, { name: 'Gate' });
    expect((await a.service.revoke(ID)).kind).toBe('ok');
    for (const bad of ['../x', 'a b', '']) {
      expect((await a.service.revoke(bad)).kind).toBe('not_found');
      expect((await a.service.rename(bad, 'x')).kind).toBe('not_found');
      expect((await a.service.newCode(bad)).kind).toBe('not_found');
    }
    expect(a.t).toHaveBeenCalledTimes(2);
  });
  it('sets and removes a limit with a whole number from 1 to 100000 (TC-API10-008-F10)', async () => {
    const a = svc(200, { ...DEV, rate_limit_per_minute: 60 });
    const r = await a.service.setLimit(ID, 60);
    expect(r.kind === 'ok' && r.device.rate_limit_per_minute).toBe(60);
    expect(a.t).toHaveBeenLastCalledWith('POST', `/admin/v1/devices/${ID}/limit`, { limit: 60 });
    await a.service.setLimit(ID, null);
    expect(a.t).toHaveBeenLastCalledWith('POST', `/admin/v1/devices/${ID}/limit`, { limit: null });
    for (const bad of [0, -1, 100001, 1.5, Number.NaN]) expect((await a.service.setLimit(ID, bad)).kind).toBe('invalid');
    expect((await a.service.setLimit('../x', 5)).kind).toBe('not_found');
    expect(a.t).toHaveBeenCalledTimes(2);
  });
  it('reads a limit that is not a whole number as no limit (TC-API10-008-F11)', () => {
    expect(readDevice({ ...DEV, rate_limit_per_minute: 'x' })?.rate_limit_per_minute).toBeNull();
    expect(readDevice({ ...DEV, rate_limit_per_minute: 2.5 })?.rate_limit_per_minute).toBeNull();
    expect(readDevice({ ...DEV, rate_limit_per_minute: 45 })?.rate_limit_per_minute).toBe(45);
  });
  it('turns each status into its own kind', async () => {
    for (const [status, kind] of [[400, 'invalid'], [422, 'invalid'], [401, 'session_ended'], [403, 'forbidden'], [404, 'not_found'], [409, 'conflict'], [429, 'rate_limited'], [500, 'failed'], [0, 'failed']] as const) {
      expect((await svc(status, undefined).service.list()).kind).toBe(kind);
      expect((await svc(status, undefined).service.newCode(ID)).kind).toBe(kind);
    }
    expect((await svc(200, { nonsense: 1 }).service.list()).kind).toBe('failed');
    expect((await svc(201, DEV).service.register('ab', 'mobile')).kind).toBe('failed');
  });
  it('refuses half-read answers', () => {
    expect(readDevice({ ...DEV, status: 'odd' })).toBeNull();
    expect(readDevice(null)).toBeNull();
    expect(readDevices({ items: [DEV, { id: 1 }], types: TYPES })).toBeNull();
    expect(readDevices({ items: [], types: [{ key: 1 }] })).toBeNull();
    expect(readIssued(DEV)).toBeNull();
  });
});
