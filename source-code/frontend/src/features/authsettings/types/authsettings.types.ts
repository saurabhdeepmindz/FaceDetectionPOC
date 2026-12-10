/**
 * @file     src/features/authsettings/types/authsettings.types.ts
 * @module   Sign-in settings
 * @description
 *   The shapes the Sign-in Settings page reads.
 *   In plain words: a setting and the answer are read from the server's text; anything that is not as expected is refused.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-005
 * @subtask  ST-LGN01-005-FE-01
 * @contract C-LGN01-05
 */

export interface AuthSetting {
  name: string;
  label: string;
  value: number;
  default: number;
  min: number;
  max: number;
}

export interface AuthSettingsAnswer {
  items: AuthSetting[];
  read_only: boolean;
  changed: string[];
}

const bag = (v: unknown): Record<string, unknown> => (typeof v === 'object' && v !== null && !Array.isArray(v) ? (v as Record<string, unknown>) : {});
const whole = (v: unknown): v is number => typeof v === 'number' && Number.isInteger(v);

export function readSetting(raw: unknown): AuthSetting | null {
  const b = bag(raw);
  if (typeof b.name !== 'string' || typeof b.label !== 'string' || !whole(b.value) || !whole(b.default) || !whole(b.min) || !whole(b.max) || b.min > b.max) return null;
  return { name: b.name, label: b.label, value: b.value, default: b.default, min: b.min, max: b.max };
}

export function readSettings(body: unknown): AuthSettingsAnswer | null {
  const b = bag(body);
  if (!Array.isArray(b.items)) return null;
  const items = b.items.map(readSetting);
  if (!items.every((i): i is AuthSetting => i !== null)) return null;
  return { items, read_only: b.read_only === true, changed: Array.isArray(b.changed) ? b.changed.filter((c): c is string => typeof c === 'string') : [] };
}
