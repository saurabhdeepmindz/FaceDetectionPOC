/**
 * @file     src/features/api-keys/types/keys.types.ts
 * @module   ApiKeys
 * @description
 *   The shape of a key row and of a newly made key.
 *   In plain words: readKeys accepts only a complete, well-typed list; readCreated accepts only the answer that holds the whole key; a damaged answer is a failure.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-05
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN05-001, US-TEN05-002, US-TEN05-003
 * @subtask  ST-TEN05-001-FE-01
 * @contract C-TEN05-01
 */

export interface KeyRow {
  key_id: string;
  label: string;
  scopes: string[];
  status: string;
  created_at: string;
  last_used_at: string | null;
  revoked_at: string | null;
}

export interface CreatedKey {
  key_id: string;
  key: string;
  label: string;
  scopes: string[];
}

const KEY_ID = /^fdk_[A-Za-z0-9_-]{8,64}$/;
const isBag = (v: unknown): v is Record<string, unknown> => typeof v === 'object' && v !== null && !Array.isArray(v);
const isScopes = (v: unknown): v is string[] => Array.isArray(v) && v.every((s) => typeof s === 'string');
const orNull = (v: unknown): string | null | undefined => (v === null ? null : typeof v === 'string' ? v : undefined);

function readRow(v: unknown): KeyRow | null {
  if (!isBag(v)) return null;
  const { key_id, label, scopes, status, created_at } = v;
  const used = orNull(v.last_used_at);
  const revoked = orNull(v.revoked_at);
  if (typeof key_id !== 'string' || !KEY_ID.test(key_id) || typeof label !== 'string' || !isScopes(scopes) || typeof status !== 'string' || typeof created_at !== 'string') return null;
  if (used === undefined || revoked === undefined) return null;
  return { key_id, label, scopes, status, created_at, last_used_at: used, revoked_at: revoked };
}

/** The rows of the list answer, or null when the answer is not the list shape. */
export function readKeys(body: unknown): KeyRow[] | null {
  if (!isBag(body) || !Array.isArray(body.items)) return null;
  const rows = body.items.map(readRow);
  return rows.every((r) => r !== null) ? (rows as KeyRow[]) : null;
}

/** The answer of a create: the key id, the whole key (it starts with the id and a dot), the label and the scopes. */
export function readCreated(body: unknown): CreatedKey | null {
  if (!isBag(body)) return null;
  const { key_id, key, label, scopes } = body;
  if (typeof key_id !== 'string' || !KEY_ID.test(key_id) || typeof key !== 'string' || !key.startsWith(`${key_id}.`) || typeof label !== 'string' || !isScopes(scopes)) return null;
  return { key_id, key, label, scopes };
}
