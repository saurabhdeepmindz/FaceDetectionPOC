/**
 * @file     src/constants/addressMap.ts
 * @module   Front-end shared pieces
 * @description
 *   ROUTES: every page address of the admin console in one place.
 *   In plain words: pages are named here and nowhere else; the landing pages must equal the ones the server uses (a test reads the server file).
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
 * @pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/src/constants/addressMap.ts
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-015
 * @subtask  ST-LGN01-015-FE-03
 */

/**
 * @class ROUTES
 * @story US-LGN01-015
 * @subtask ST-LGN01-015-FE-03
 * In plain words: `ROUTES.login` and the other names give the address; the sign-in addresses are Suggested (to confirm; the login page file is app/(public)/login), the console pages follow `config/console_routes.py`.
 */
export const ROUTES = {
  login: '/login',
  setPassword: '/set-password',
  secondFactorSetup: '/set-up-app',
  forgotPassword: '/forgot-password',
  sessionEnded: '/session-ended',
  accountLocked: '/account-locked',
  platformOverview: '/platform/overview',
  tenantDashboard: '/dashboard',
} as const;

export type RouteName = keyof typeof ROUTES;

/** The pages that need no session: the sign-in group (the server keeps the same written list). */
export const PUBLIC_ROUTES: readonly string[] = [ROUTES.login, ROUTES.setPassword, ROUTES.secondFactorSetup, ROUTES.forgotPassword, ROUTES.sessionEnded, ROUTES.accountLocked];

/** True only for an exact public address (no query, no trailing slash, no other case). */
export function isPublicRoute(path: unknown): boolean {
  return typeof path === 'string' && PUBLIC_ROUTES.includes(path);
}
