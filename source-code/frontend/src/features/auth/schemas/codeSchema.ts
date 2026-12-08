/**
 * @file     src/features/auth/schemas/codeSchema.ts
 * @module   Sign-in
 * @description
 *   Administrator enters the six-digit code and signs in.
 *   In plain words: the one rule of the code: six ASCII digits, no trimming, no extra fields (the server checks the same).
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
 * @pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/src/features/auth/schemas/codeSchema.ts
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-016
 * @subtask  ST-LGN01-016-FE-03
 * @contract C-LGN01-02
 */
import { z } from 'zod';

export const codeSchema = z.object({ code: z.string().regex(/^[0-9]{6}$/) }).strict();

/** The code when it is six ASCII digits exactly, otherwise null. */
export function parseCode(value: unknown): string | null {
  const parsed = codeSchema.safeParse({ code: value });
  return parsed.success ? parsed.data.code : null;
}
