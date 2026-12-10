/**
 * @file     src/features/parameters/index.ts
 * @module   Tenant parameters
 * @description
 *   The door of the parameters feature.
 *   In plain words: the three routes and the addresses of their pages.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-05
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT05-003, US-PLT05-004, US-PLT05-006
 * @subtask  ST-PLT05-003-FE-01
 * @contract C-PLT05-03, C-PLT05-04
 */
export { ApprovalsRoute } from './components/ApprovalsRoute';
export type { ApprovalsRouteProps } from './components/ApprovalsRoute';
export { DirectRoute } from './components/DirectRoute';
export type { DirectRouteProps } from './components/DirectRoute';
export { HistoryRoute } from './components/HistoryRoute';
export type { HistoryRouteProps } from './components/HistoryRoute';
export { ParametersRoute } from './components/ParametersRoute';
export type { ParametersRouteProps } from './components/ParametersRoute';
export { APPROVALS_PATH, DIRECT_PATH, HISTORY_PATH, PARAMETERS_PATH, PLATFORM_HISTORY_PATH } from './constants/parameters.constants';
