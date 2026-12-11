/**
 * @file     src/features/monitoring/constants/platformDashboard.constants.ts
 * @module   Platform dashboard
 * @description
 *   The words of the platform dashboard.
 *   In plain words: every sentence the platform dashboard shows.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-03
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT03-020, US-PLT03-021
 * @subtask  ST-PLT03-020-FE-01
 * @contract C-PLT03-20
 */
export const PLATFORM_DASHBOARD_TEXT = {
  title: 'Platform dashboard',
  intro: 'How checks are doing across all tenants: how many, how they ended and how fast the answers came. Only verify and identify calls are counted. Only numbers are shown: no person, name, photo or face.',
  loading: 'Loading the platform dashboard\u2026',
  retry: 'Try again',
  loadFailed: 'The platform dashboard could not be loaded. Try again in a moment.',
  forbidden: 'This page is for platform people.',
  invalid: 'One of the filters is not valid. Check the dates and apply again.',
  from: 'From',
  to: 'To',
  tenant: 'Tenant',
  allTenants: 'All tenants',
  apply: 'Apply',
  clear: 'Clear',
  noData: 'No checks in this period.',
  tiles: { checks: 'Checks', verified: 'Verified', spoofs: 'Spoofs blocked', roaming: 'Roaming filtered', tenants: 'Tenants with checks', latency: 'Response time (p95)' },
  mixTitle: 'Security decision mix',
  mixNames: { matched: 'Verified', not_matched: 'No match', refused: 'Other refusals', roaming: 'Roaming filtered', spoof: 'Spoofs blocked' } as Record<string, string>,
  latencyTitle: 'Response time over time',
  latencyHelp: 'Solid line: average. Dotted line: 95th percentile. Dashed line: the target.',
  checksTitle: 'Checks over time',
  reasonsTitle: 'Refusals by reason',
  noReasons: 'No call was refused in this period.',
  busiestTitle: 'Busiest tenants',
  columns: { tenant: 'Tenant', checks: 'Checks', refused: 'Refused', roaming: 'Roaming', spoof: 'Spoofs', p95: 'p95 (ms)' },
  ms: (v: number | null): string => (v === null ? '-' : `${Math.round(v)} ms`),
} as const;
