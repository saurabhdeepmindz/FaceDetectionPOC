/**
 * @file     src/features/users/index.ts
 * @module   Users
 * @description
 *   Public exports of the users feature.
 *   In plain words: the only file other features and pages may import from.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-003
 * @subtask  ST-LGN01-003-FE-05
 * @contract C-LGN01-03
 */
export { UsersRoute } from './components/UsersRoute';
export type { UsersRouteProps } from './components/UsersRoute';
export { PLATFORM_USERS_PATH, TENANT_USERS_PATH } from './constants/users.constants';
