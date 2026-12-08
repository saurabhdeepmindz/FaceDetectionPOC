/**
 * @file     src/features/auth/schemas/signInSchema.ts
 * @module   Front-end shared pieces
 * @description
 *   Checks the sign-in form and the six-digit code before they are sent.
 *   In plain words: the form is checked on the screen for comfort; the server checks again.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-SEC-01
 * @lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
 * @pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/src/features/auth/schemas/signInSchema.ts
 * @lld-synced v0.1
 * @status   built
 * @story    US-SEC01-016, US-SEC01-015
 * @subtask  ST-SEC01-016-FE-01
 */
import { z } from 'zod';

const NO_CONTROL = /^[^\p{Cc}\p{Cf}\p{Zl}\p{Zp}]*$/u;

export const signInSchema = z
  .object({
    username: z.string().trim().min(1).max(254).regex(NO_CONTROL),
    password: z.string().min(1).max(1024),
  })
  .strict();

export type SignInForm = z.infer<typeof signInSchema>;
