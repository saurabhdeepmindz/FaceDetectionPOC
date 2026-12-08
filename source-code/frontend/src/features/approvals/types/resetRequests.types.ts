/**
 * @file     src/features/approvals/types/resetRequests.types.ts
 * @module   Approvals
 * @description
 *   The shape of an open reset request as the list route gives it.
 *   In plain words: `readOpenRequests` turns the answer into rows or null; a row of another shape makes the whole answer null, so a half-read list is never shown.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-011
 * @subtask  ST-LGN01-011-FE-03
 * @contract C-LGN01-11
 */
export const RESET_KINDS = ['password', 'second_factor', 'both'] as const;
export type ResetKind = (typeof RESET_KINDS)[number];

export interface OpenRequest {
  id: string;
  username: string;
  role: string;
  kind: ResetKind;
  requestedAt: string;
  expiresAt: string;
  locked: boolean;
}

const ID = /^[0-9a-fA-F-]{36}$/;
const isBag = (v: unknown): v is Record<string, unknown> => typeof v === 'object' && v !== null && !Array.isArray(v);
const isDate = (v: unknown): v is string => typeof v === 'string' && !Number.isNaN(Date.parse(v));

function readRow(v: unknown): OpenRequest | null {
  if (!isBag(v)) return null;
  const { id, username, role, kind, requested_at: requestedAt, expires_at: expiresAt, locked } = v;
  if (typeof id !== 'string' || !ID.test(id) || typeof username !== 'string' || typeof role !== 'string' || typeof locked !== 'boolean') return null;
  if (!(RESET_KINDS as readonly unknown[]).includes(kind) || !isDate(requestedAt) || !isDate(expiresAt)) return null;
  return { id, username, role, kind: kind as ResetKind, requestedAt, expiresAt, locked };
}

/** The rows of the list answer, or null when the answer is not the list shape. */
export function readOpenRequests(body: unknown): OpenRequest[] | null {
  if (!isBag(body) || !Array.isArray(body.items)) return null;
  const rows = body.items.map(readRow);
  return rows.every((row) => row !== null) ? (rows as OpenRequest[]) : null;
}
