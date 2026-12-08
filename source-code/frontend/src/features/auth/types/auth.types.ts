/**
 * @file     src/features/auth/types/auth.types.ts
 * @module   Sign-in
 * @description
 *   SignInAnswer; AuthRole.
 *   In plain words: the roles the server names and what each call of the sign-in can answer; anything unexpected is read as nothing.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
 * @pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/src/features/auth/types/auth.types.ts
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-015
 * @subtask  ST-LGN01-015-FE-20
 */

export const AUTH_ROLES = ['platform_super_admin', 'platform_support', 'tenant_admin', 'tenant_viewer'] as const;

/**
 * @class AuthRole
 * @story US-LGN01-015
 * @subtask ST-LGN01-015-FE-20
 * In plain words: the role names the server sends after step 2 (lower case of the role names).
 */
export type AuthRole = (typeof AUTH_ROLES)[number];

/**
 * @class SignInAnswer
 * @story US-LGN01-015
 * @subtask ST-LGN01-015-FE-20
 * In plain words: what the page learns from a call: the code is needed, the pair or the code is refused (with the attempts left when known),
 * the caller is slowed down, the person is signed in (role and the page to open), or the server could not be reached.
 */
export type SignInAnswer =
  | { kind: 'code_needed' }
  | { kind: 'refused'; attemptsLeft: number | null }
  | { kind: 'code_refused'; attemptsLeft: number | null }
  | { kind: 'signed_in'; role: AuthRole; redirectTo: string }
  | { kind: 'throttled' }
  | { kind: 'unreachable' };

export function isAuthRole(value: unknown): value is AuthRole {
  return typeof value === 'string' && (AUTH_ROLES as readonly string[]).includes(value);
}

/** The attempts left of a refusal body, or null when the body has none or something odd. */
export function readAttemptsLeft(body: unknown): number | null {
  if (typeof body !== 'object' || body === null) return null;
  const n = (body as Record<string, unknown>).attempts_left;
  return typeof n === 'number' && Number.isInteger(n) && n >= 0 ? n : null;
}

const SAME_SITE_PAGE = /^\/(?!\/)[^\\\s:?#]*$/;

/** The role and page of a step-2 answer when the role is known and the page is an address of this site, otherwise null. */
export function readSignedIn(body: unknown): { role: AuthRole; redirectTo: string } | null {
  const data = typeof body === 'object' && body !== null ? (body as Record<string, unknown>) : {};
  const to = data.redirect_to;
  if (isAuthRole(data.role) && typeof to === 'string' && SAME_SITE_PAGE.test(to)) return { role: data.role, redirectTo: to };
  return null;
}
