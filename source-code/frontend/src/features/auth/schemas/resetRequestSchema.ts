/**
 * @file     src/features/auth/schemas/resetRequestSchema.ts
 * @module   Sign-in
 * @description
 *   Checks the forgot-password form before it is sent.
 *   In plain words: a username of 1 to 254 characters with no control character and one of three kinds; the server checks again.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-020
 * @subtask  ST-LGN01-020-FE-03
 * @contract C-LGN01-10
 * @owasp   A03 AC-SEC-LGN-01-13
 */
import { z } from 'zod';

const NO_CONTROL = /^[^\p{Cc}\p{Cf}\p{Zl}\p{Zp}]*$/u;

export const RESET_KINDS = ['password', 'second_factor', 'both'] as const;
export type ResetKind = (typeof RESET_KINDS)[number];

export const resetRequestSchema = z
  .object({
    username: z.string().trim().min(1).max(254).regex(NO_CONTROL),
    kind: z.enum(RESET_KINDS),
  })
  .strict();

export type ResetRequestForm = z.infer<typeof resetRequestSchema>;

export function isResetKind(value: unknown): value is ResetKind {
  return typeof value === 'string' && (RESET_KINDS as readonly string[]).includes(value);
}

/** The values to send, or null when the form is not fit to send. */
export function parseResetRequest(form: unknown): ResetRequestForm | null {
  const parsed = resetRequestSchema.safeParse(form);
  return parsed.success ? parsed.data : null;
}
