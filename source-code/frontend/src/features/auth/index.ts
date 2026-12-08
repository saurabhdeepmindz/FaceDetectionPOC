/**
 * @file     src/features/auth/index.ts
 * @module   Sign-in
 * @description
 *   Public exports of the auth feature.
 *   In plain words: the only file other parts of the console may import from.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
 * @pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/src/features/auth/index.ts
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-015
 * @subtask  ST-LGN01-015-FE-22
 */
export { LoginRoute } from './components/LoginRoute';
export { AUTH_TEXT } from './constants/auth.constants';
export { AUTH_ROLES, isAuthRole } from './types/auth.types';
export type { AuthRole, SignInAnswer } from './types/auth.types';
export type { LoginRouteProps } from './components/LoginRoute';
export { useCurrentRole } from './hooks/useCurrentRole';
export type { MeRequest } from './hooks/useCurrentRole';
