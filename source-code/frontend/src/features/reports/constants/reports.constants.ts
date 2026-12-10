/**
 * @file     src/features/reports/constants/reports.constants.ts
 * @module   Reports
 * @description
 *   The words and fixed values of the Reports page.
 *   In plain words: the report types, the page text and the messages for each refusal.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-API-06
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-API06-001
 * @subtask  ST-API06-001-FE-01
 * @contract C-API06-01
 */

export const REPORTS_PATH = '/reports';
export const REPORT_TYPES = ['checks_by_day', 'refusals_by_reason', 'summary'] as const;
export type ReportType = (typeof REPORT_TYPES)[number];

export const REPORTS_TEXT = {
  title: 'Reports',
  intro: 'Download a CSV of your tenant\u2019s checks. A report holds counts and times only: no photos, no people, no keys. A period is at most 31 days, within the last 92 days.',
  typeLabel: 'Report',
  types: {
    checks_by_day: 'Checks by day (count and response time)',
    refusals_by_reason: 'Refusals by reason',
    summary: 'Summary of the period',
  } as Record<ReportType, string>,
  fromLabel: 'From',
  toLabel: 'To',
  gateLabel: 'Gate',
  allGates: 'All gates',
  periodHelp: 'Leave both empty for the last 31 days.',
  download: 'Download CSV',
  downloading: 'Preparing\u2026',
  done: 'The report was downloaded.',
  errors: {
    invalid: 'That report or period cannot be made. Check the days: at most 31 days, none in the future, none older than 92 days.',
    forbidden: 'Reports are for the tenant Administrator.',
    rate_limited: 'Too many reports in a minute. Wait a moment and try again.',
    failed: 'The report could not be made. Try again in a moment.',
  } as Record<string, string>,
} as const;
