/**
 * @file     src/features/usage/constants/usage.constants.ts
 * @module   Tenant usage
 * @description
 *   The words of the Tenant Usage page.
 *   In plain words: every sentence of the page is here; the server's figures are put into them.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-08
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN08-001, US-TEN08-002
 * @subtask  ST-TEN08-001-FE-03
 * @contract C-TEN08-01, C-TEN08-02
 */

export const USAGE_PATH = '/usage';
export const PLATFORM_USAGE_PATH = '/platform/usage';
const n = (v: number): string => v.toLocaleString('en-US');

export const USAGE_TEXT = {
  title: 'Tenant Usage',
  intro: 'How many checks your tenant has used this month, and on which days. A check is one verify or identify that compared a face; enrolment is free.',
  viewer: 'You are signed in as a Viewer. You can read this page and export it; you cannot change anything (T-D9).',
  loading: 'Loading usage…',
  retry: 'Try again',
  loadFailed: 'Usage could not be loaded. Try again in a moment.',
  forbidden: 'This page is for your organisation. Platform people see usage of all tenants on the Platform Usage Report.',
  meterTitle: 'Allowance this month',
  checksUsed: 'Checks used',
  used: (used: number, allowance: number, percent: number): string => `${n(used)} of ${n(allowance)} (${percent}%)`,
  noAllowance: 'No monthly allowance is set for your tenant.',
  photos: (v: number): string => `${n(v)} photos received`,
  warning: 'You have used 80% or more of this month\u2019s allowance. Ask your provider if you need more.',
  reached: 'The monthly allowance is used up.',
  monthLabel: 'Month',
  empty: 'No usage yet',
  emptyHelp: 'Nothing has been checked in this month. Verify and identify calls will appear here the day they happen.',
  daysTitle: 'Days',
  day: 'Day',
  checksColumn: 'Checks (billable)',
  photosColumn: 'Photos received',
  total: 'Total',
  oldest: 'Daily figures are kept for 3 months.',
  export: 'Export CSV',
  exporting: 'Exporting…',
  exported: 'The CSV was downloaded.',
  exportErrors: {
    rate_limited: 'Too many exports in a minute. Wait a moment and try again.',
    invalid: 'That period cannot be exported.',
    forbidden: 'You cannot export this page.',
    failed: 'The export failed. Try again in a moment.',
  } as Record<string, string>,
  monthName: (value: string): string => {
    const [y, m] = value.split('-').map(Number);
    return new Date(Date.UTC(y, m - 1, 1)).toLocaleString('en-US', { month: 'long', year: 'numeric', timeZone: 'UTC' });
  },
  figure: n,
} as const;

export const PLATFORM_USAGE_TEXT = {
  title: 'Platform Usage Report',
  intro: 'Checks for each tenant in a period of months. Counts only: prices and invoices are outside the product.',
  from: 'From month',
  to: 'To month',
  tenant: 'Tenant',
  allTenants: 'All tenants',
  columns: { tenant: 'Tenant', checks: 'Checks (billable)', matched: 'Matched', not_matched: 'Not matched', refused: 'Refused', spoof: 'Spoof', photos: 'Photos received' },
  total: 'All tenants',
  empty: 'No checks in this period',
  emptyHelp: 'Nothing was counted for these tenants and months. Pick another period.',
  howTitle: 'How checks are counted',
  how: 'A check is one verify or identify that compared a face, matched or not matched. Enrolment is free. Refused calls and spoof refusals are shown but are not billable checks. A check with several photos is one check; its photos are shown apart. This page does not price or invoice anything.',
  notAgree: 'The outcomes of some rows do not add up to their checks. Tell the platform team.',
  loading: 'Loading the report…',
  retry: 'Try again',
  loadFailed: 'The report could not be loaded. Try again in a moment.',
  forbidden: 'This page is for platform administrators.',
  invalid: 'That period or tenant cannot be shown. Check the months and try again.',
  export: 'Export CSV',
  exporting: 'Exporting…',
  exported: 'The CSV was downloaded.',
  exportErrors: {
    rate_limited: 'Too many exports in a minute. Wait a moment and try again.',
    invalid: 'That period cannot be exported.',
    forbidden: 'You cannot export this report.',
    failed: 'The export failed. Try again in a moment.',
  } as Record<string, string>,
  status: (s: string): string => (s === 'active' ? '' : ` (${s})`),
} as const;
