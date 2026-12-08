/**
 * @file     src/features/sites/index.ts
 * @module   Sites
 * @description
 *   Public exports of the sites feature.
 *   In plain words: the only file other features and pages may import from.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-04
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN04-006, US-TEN04-007, US-TEN04-008, US-TEN04-009, US-TEN04-010
 * @subtask  ST-TEN04-006-FE-05
 * @contract C-TEN04-01
 */
export { SitesRoute } from './components/SitesRoute';
export type { SitesRouteProps } from './components/SitesRoute';
export { SITES_PATH } from './constants/sites.constants';
