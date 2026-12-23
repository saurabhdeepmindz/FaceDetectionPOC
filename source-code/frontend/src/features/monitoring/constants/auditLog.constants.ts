/**
 * @file     src/features/monitoring/constants/auditLog.constants.ts
 * @module   Audit log
 * @description
 *   The words of the Audit Log Viewer page.
 *   In plain words: every sentence of the page is here; the server's rows are put into them.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-07
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN07-002, US-TEN07-003, US-TEN07-004
 * @subtask  ST-TEN07-002-FE-01
 * @contract C-TEN07-01, C-TEN07-02, C-TEN07-03
 */

export const AUDIT_PATH = '/audit';

export const AUDIT_TEXT = {
  title: 'Audit Log Viewer',
  intro: 'The checks made with your tenant\u2019s keys, newest first. Only what is needed to explain a result is shown: no photos and no face data.',
  viewer: 'You are signed in as a Viewer. You can read and export the log; you cannot change anything (T-D9).',
  loading: 'Loading the log\u2026',
  retry: 'Try again',
  loadFailed: 'The log could not be loaded. Try again in a moment.',
  forbidden: 'This page is for your organisation. Platform people do not read a tenant\u2019s checks here.',
  invalid: 'One of the filters is not valid. Check the dates and the words and apply again.',
  from: 'From',
  to: 'To',
  outcome: 'Outcome',
  call: 'Call',
  group: 'Group',
  key: 'Key',
  check: 'Check id',
  any: 'Any',
  apply: 'Apply',
  clear: 'Clear',
  outcomes: [['matched', 'Matched'], ['not_matched', 'Not matched'], ['refused', 'Refused'], ['enrolled', 'Enrolled'], ['error', 'Error']] as ReadonlyArray<readonly [string, string]>,
  calls: [['verify', 'Verify'], ['identify', 'Identify'], ['enroll', 'Enrol']] as ReadonlyArray<readonly [string, string]>,
  columns: { time: 'Time (IST)', check: 'Check id', call: 'Call', outcome: 'Outcome', reason: 'Reason', group: 'Group', key: 'Key', total: 'Total ms', photos: 'Photos' },
  empty: 'No checks in this period',
  emptyHelp: 'Nothing was checked with your keys in these dates. Widen the dates or clear the filters.',
  noMore: 'That is every check of this period.',
  more: 'Load more',
  loadingMore: 'Loading\u2026',
  moreFailed: 'The next rows could not be loaded.',
  window: (from: string, to: string, days: number): string => `Showing ${from} to ${to}. Checks are kept for ${days} days.`,
  open: (id: string): string => `Open check ${id}`,
  detailTitle: 'Check in detail',
  detailClose: 'Close',
  detailLoading: 'Loading the check\u2026',
  detailNotFound: 'That check is no longer in the log.',
  detailFailed: 'The check could not be loaded.',
  steps: 'Steps (ms)',
  noSteps: 'No step times were stored for this check.',
  strictness: 'Match strictness used',
  passMark: 'Liveness pass mark',
  none: '\u2014',
  export: 'Export CSV',
  exporting: 'Exporting\u2026',
  exported: 'The CSV was downloaded.',
  exportErrors: {
    rate_limited: 'Too many exports in a minute. Wait a moment and try again.',
    invalid: 'That period cannot be exported: at most 31 days and 100,000 rows. Narrow the dates.',
    forbidden: 'You cannot export this page.',
    failed: 'The export failed. Try again in a moment.',
  } as Record<string, string>,
  figure: (v: number | null): string => (v === null ? '\u2014' : v.toLocaleString('en-US', { maximumFractionDigits: 1 })),
  clock: (iso: string): string => {
    const at = new Date(iso);
    if (Number.isNaN(at.getTime())) return iso;
    const ist = new Date(at.getTime() + 5.5 * 3600 * 1000);
    return ist.toISOString().slice(0, 19).replace('T', ' ');
  },
} as const;

export const POLICY_CHANGES_TEXT = {
  title: 'Policy changes',
  intro: 'Who changed a match-strictness or policy value, from what to what, and when. Kept for 12 months.',
  loading: 'Loading the policy changes\u2026',
  failed: 'The policy changes could not be loaded.',
  retry: 'Try again',
  forbidden: 'This section is for your organisation. Platform people do not read a tenant\u2019s policy changes here.',
  empty: (months: number): string => `No policy value was changed in the last ${months} months.`,
  columns: ['When (IST)', 'Changed by', 'Setting', 'From', 'To'],
  unknownPerson: 'An account that no longer exists',
  none: '\u2014',
  fields: {
    match_threshold: 'Match strictness',
    min_face_px: 'Minimum face size (pixels)',
    max_head_angle_deg: 'Largest head angle (degrees)',
    liveness_threshold: 'Live-person pass mark',
    min_face_height_percent: 'Smallest face height (percent)',
    max_centre_offset_percent: 'Largest distance from the centre (percent)',
    max_yaw_deg: 'Largest head turn (degrees)',
    max_pitch_deg: 'Largest head nod (degrees)',
    max_roll_deg: 'Largest head roll (degrees)',
  } as Record<string, string>,
  clock: (iso: string): string => iso.replace('T', ' ').slice(0, 16),
} as const;
