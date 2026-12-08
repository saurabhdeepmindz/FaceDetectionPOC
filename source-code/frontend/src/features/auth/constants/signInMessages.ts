/**
 * @file     src/features/auth/constants/signInMessages.ts
 * @module   Front-end shared pieces
 * @description
 *   The fixed texts of the sign-in screens.
 *   In plain words: one message for every failed sign-in, whatever the cause.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-SEC-01
 * @lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
 * @pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/src/features/auth/constants/signInMessages.ts
 * @lld-synced v0.1
 * @status   built
 * @story    US-SEC01-016, US-SEC01-015
 * @subtask  ST-SEC01-016-FE-01
 */

export const SIGN_IN_FAILED = 'Sign-in failed. Check your details and try again.';
export const MFA_FAILED = 'The code was not accepted. Try again or sign in again.';
export const SESSION_ENDED = 'Your session has ended. Sign in again.';
