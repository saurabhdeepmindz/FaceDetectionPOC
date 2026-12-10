/**
 * @file     src/features/policy/index.ts
 * @module   Match policy
 * @description
 *   Public exports of the policy feature.
 *   In plain words: the only file other features and pages may import from.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-06
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN06-005
 * @subtask  ST-TEN06-005-FE-05
 * @contract C-TEN06-01
 */
export { MatchPolicyRoute } from './components/MatchPolicyRoute';
export type { MatchPolicyRouteProps } from './components/MatchPolicyRoute';
export { POLICY_PATH } from './constants/policy.constants';
