/**
 * @file     src/features/monitoring/constants/dashboard.constants.ts
 * @module   Tenant dashboard
 * @description
 *   The words of the Tenant Dashboard page.
 *   In plain words: every sentence of the page is here; the server's figures are put into them.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN01-008, US-TEN01-009, US-TEN01-010, US-TEN01-012, US-TEN01-013, US-TEN01-014, US-TEN01-015, US-TEN01-016, US-TEN01-017
 * @subtask  ST-TEN01-008-FE-02
 * @contract C-TEN01-03, C-TEN01-04, C-TEN01-05
 */
import type { PanelMetric } from '../types/kpis.types';

export const DASHBOARD_PATH = '/dashboard';
export const API_KEYS_PATH = '/api-keys';
const n = (v: number): string => v.toLocaleString('en-US');

export const DASHBOARD_TEXT = {
  title: 'Dashboard',
  intro: 'How your checks are doing: how many, how they ended, why some were refused and how fast the answers came. Only verify and identify calls are counted.',
  viewer: 'You are signed in as a Viewer. You can read this page and export it; you cannot change anything (T-D9).',
  suspended: 'This tenant is suspended. Checks made with your keys are refused until the platform administrator reactivates it. You can still read this page.',
  loading: 'Loading the dashboard\u2026',
  retry: 'Try again',
  loadFailed: 'The dashboard could not be loaded. Try again in a moment.',
  forbidden: 'This page is for your organisation. Platform people see the Platform Overview.',
  invalid: 'One of the filters is not valid. Check the dates and apply again.',
  from: 'From',
  to: 'To',
  gate: 'Gate',
  allGates: 'All gates',
  apply: 'Apply',
  clear: 'Clear',
  refresh: 'Refresh',
  autoLabel: 'Refresh automatically',
  autoChoice: (seconds: number): string => (seconds === 0 ? 'Off' : seconds < 60 ? `Every ${seconds} seconds` : `Every ${seconds / 60} minute${seconds === 60 ? '' : 's'}`),
  window: (from: string, to: string, at: string): string => `Showing ${from} to ${to}. Figures read at ${at} (IST).`,
  noDataTitle: 'No checks yet',
  noDataHelp: 'Nothing has been checked with your keys. Make an API key and give it to your developers; the first verify or identify will appear here.',
  noDataAdmin: 'Go to API Keys',
  noDataViewer: 'Ask your administrator to make an API key.',
  tiles: { checks: 'Checks', spoofs: 'Spoofs blocked', refused: 'Refused', latency: 'Response time (p95)', enrolled: 'Enrolled profiles', roaming: 'Roaming filtered' },
  decisionTitle: 'Security decision mix',
  decisionNames: { matched: 'Matched', not_matched: 'Not matched', refused: 'Refused', roaming: 'Roaming filtered', spoof: 'Spoof blocked' } as Record<string, string>,
  roamingHelp: 'Refused because the face was too far, off centre or turned away',
  enrolledHelp: 'People with a face on file',
  refusedOf: (percent: number): string => `${percent}% of all calls`,
  latency: (ms: number | null): string => (ms === null ? '\u2014' : `${ms.toLocaleString('en-US', { maximumFractionDigits: 1 })} ms`),
  target: (ms: number): string => `Target ${ms} ms`,
  allowanceTitle: 'Allowance this month',
  allowanceUsed: (used: number, limit: number, percent: number): string => `${n(used)} of ${n(limit)} checks (${percent}%)`,
  noAllowance: 'No monthly allowance is set for your tenant.',
  allowanceWarning: 'You have used 80% or more of this month\u2019s allowance. Ask your provider if you need more.',
  panels: { outcome: 'Outcome mix', reason: 'Refusals by reason', checks: 'Checks over time', latency: 'Response time over time' } as Record<PanelMetric, string>,
  outcomeNames: { matched: 'Verified', not_matched: 'No match', refused: 'Refused', spoof: 'Spoof blocked' } as Record<string, string>,
  graph: 'Graph',
  table: 'Table',
  export: 'Export CSV',
  exporting: 'Exporting\u2026',
  exported: 'The CSV was downloaded.',
  exportErrors: {
    rate_limited: 'Too many exports in a minute. Wait a moment and try again.',
    invalid: 'That panel cannot be exported for these filters.',
    forbidden: 'You cannot export this page.',
    failed: 'The export failed. Try again in a moment.',
  } as Record<string, string>,
  columns: {
    outcome: ['Outcome', 'Count', 'Share'],
    reason: ['Reason code', 'Count', 'Share'],
    checks: ['Time (IST)', 'Checks'],
    latency: ['Time (IST)', 'Average ms', 'p95 ms'],
  } as Record<PanelMetric, string[]>,
  extras: {
    title: 'More detail',
    spoofs: 'Spoof attempts by reason',
    noSpoofs: 'No spoof attempt was blocked in this period.',
    busiest: 'Busiest minute',
    noBusiest: 'No check in this period.',
    busiestAt: (at: string, checks: number): string => `${at.replace('T', ' ')} (IST) with ${checks} ${checks === 1 ? 'check' : 'checks'}`,
    errors: 'Server errors',
    errorsOf: (c: number): string => (c === 0 ? 'None in this period.' : `${c} ${c === 1 ? 'call' : 'calls'} ended in a server error.`),
  },
  noReasons: 'No call was refused in this period.',
  noPoints: 'No checks in this period.',
  figure: n,
  slot: (at: string): string => at.replace('T', ' '),
  share: (v: number): string => `${v}%`,
  clock: (iso: string): string => {
    const at = new Date(iso);
    if (Number.isNaN(at.getTime())) return iso;
    return new Date(at.getTime() + 5.5 * 3600 * 1000).toISOString().slice(0, 16).replace('T', ' ');
  },
} as const;
