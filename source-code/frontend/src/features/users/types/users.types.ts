/**
 * @file     src/features/users/types/users.types.ts
 * @module   Users
 * @description
 *   The shape of an account row of the user list.
 *   In plain words: `readUsers` accepts only a complete, well-typed list; a damaged row makes the whole answer a failure.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-003
 * @subtask  ST-LGN01-003-FE-01
 * @contract C-LGN01-03
 */

export interface UserRow {
  id: string;
  username: string;
  role: string;
  status: string;
  locked: boolean;
}

const ID = /^[0-9a-fA-F-]{36}$/;
const isBag = (v: unknown): v is Record<string, unknown> => typeof v === 'object' && v !== null && !Array.isArray(v);

function readRow(v: unknown): UserRow | null {
  if (!isBag(v)) return null;
  const { id, username, role, status, locked } = v;
  if (typeof id !== 'string' || !ID.test(id) || typeof username !== 'string' || typeof role !== 'string' || typeof status !== 'string' || typeof locked !== 'boolean') return null;
  return { id, username, role, status, locked };
}

/** The rows of the list answer, or null when the answer is not the list shape. */
export function readUsers(body: unknown): UserRow[] | null {
  if (!isBag(body) || !Array.isArray(body.items)) return null;
  const rows = body.items.map(readRow);
  return rows.every((r) => r !== null) ? (rows as UserRow[]) : null;
}

/** True when the list answer says the person only reads it (View-only Support); anything else is false. */
export function readReadOnly(body: unknown): boolean {
  return isBag(body) && body.read_only === true;
}

/** The answer of an invite: the new person, never locked, with no tenant shown. */
export function readInvited(body: unknown): UserRow | null {
  return readRow(isBag(body) ? { ...body, locked: false } : null);
}
