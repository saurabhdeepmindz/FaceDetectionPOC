/**
 * @file     src/features/auth/services/auth.service.ts
 * @module   Front-end shared pieces
 * @description
 *   one message ; the store keeps user, role, tenant, expiry, never a token.
 *   In plain words: one message ; the store keeps user, role, tenant, expiry, never a token. Bodies are TODO steps; /dev fills them in.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-SEC-01
 * @lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
 * @pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/src/features/auth/services/auth.service.ts
 * @lld-synced v0.1
 * @status   pseudo
 * @story    US-SEC01-016, US-SEC01-015
 * @subtask  ST-SEC01-016-FE-01
 */

/**
 * @class AuthService
 * @story US-SEC01-016, US-SEC01-015
 * @subtask ST-SEC01-016-FE-01
 * In plain words: one message ; the store keeps user, role, tenant, expiry, never a token.
 */
export function signIn(form) {
  // TODO: step 1: Any failure shows the one message `SIGN_IN_FAILED`, whatever the cause
  // TODO: step 1: Return the console header set of section 6.5 for `next.config.ts`
  throw new Error("not built");
}

export function verifyMfa(code) {
  // TODO: steps as the LLD says
  throw new Error("not built");
}

export function signOut() {
  // TODO: steps as the LLD says
  throw new Error("not built");
}

export function refresh() {
  // TODO: steps as the LLD says
  throw new Error("not built");
}

