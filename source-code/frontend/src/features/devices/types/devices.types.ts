/**
 * @file     src/features/devices/types/devices.types.ts
 * @module   Device registry
 * @description
 *   The shapes the Devices page reads.
 *   In plain words: a device, a device type and the answer of the list are read from the server's text and anything that is not as expected is refused.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-API-10
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-API10-003, US-API10-005
 * @subtask  ST-API10-003-FE-01
 * @contract C-API10-03
 */

export interface DeviceType {
  key: string;
  name: string;
  tier: number;
  photos: number;
  infrared: boolean;
  credential: string;
}

export interface DeviceView {
  id: string;
  name: string;
  type: string;
  type_name: string;
  status: 'pending' | 'active' | 'revoked';
  created_by: string;
  created_at: string;
  paired_at: string | null;
  last_seen_at: string | null;
  key_id: string | null;
  pairing_expires_at: string | null;
  rate_limit_per_minute: number | null;
}

export interface DevicesAnswer {
  items: DeviceView[];
  types: DeviceType[];
  read_only: boolean;
}

export interface IssuedCode {
  device: DeviceView;
  code: string;
  expires: string;
}

const bag = (v: unknown): Record<string, unknown> => (typeof v === 'object' && v !== null && !Array.isArray(v) ? (v as Record<string, unknown>) : {});
const orNull = (v: unknown): string | null => (typeof v === 'string' ? v : null);
const STATUSES = ['pending', 'active', 'revoked'];

export function readDevice(raw: unknown): DeviceView | null {
  const b = bag(raw);
  if (typeof b.id !== 'string' || typeof b.name !== 'string' || typeof b.type !== 'string' || typeof b.status !== 'string' || !STATUSES.includes(b.status)) return null;
  if (typeof b.created_at !== 'string') return null;
  return {
    id: b.id,
    name: b.name,
    type: b.type,
    type_name: typeof b.type_name === 'string' ? b.type_name : b.type,
    status: b.status as DeviceView['status'],
    created_by: typeof b.created_by === 'string' ? b.created_by : '',
    created_at: b.created_at,
    paired_at: orNull(b.paired_at),
    last_seen_at: orNull(b.last_seen_at),
    key_id: orNull(b.key_id),
    pairing_expires_at: orNull(b.pairing_expires_at),
    rate_limit_per_minute: typeof b.rate_limit_per_minute === 'number' && Number.isInteger(b.rate_limit_per_minute) ? b.rate_limit_per_minute : null,
  };
}

function readType(raw: unknown): DeviceType | null {
  const b = bag(raw);
  if (typeof b.key !== 'string' || typeof b.name !== 'string' || typeof b.tier !== 'number' || typeof b.photos !== 'number') return null;
  return { key: b.key, name: b.name, tier: b.tier, photos: b.photos, infrared: b.infrared === true, credential: typeof b.credential === 'string' ? b.credential : '' };
}

export function readDevices(body: unknown): DevicesAnswer | null {
  const b = bag(body);
  if (!Array.isArray(b.items) || !Array.isArray(b.types)) return null;
  const items = b.items.map(readDevice);
  const types = b.types.map(readType);
  if (!items.every((i): i is DeviceView => i !== null) || !types.every((t): t is DeviceType => t !== null)) return null;
  return { items, types, read_only: b.read_only === true };
}

export function readIssued(body: unknown): IssuedCode | null {
  const b = bag(body);
  const device = readDevice(body);
  if (device === null || typeof b.pairing_code !== 'string' || typeof b.pairing_expires_at !== 'string') return null;
  return { device, code: b.pairing_code, expires: b.pairing_expires_at };
}
