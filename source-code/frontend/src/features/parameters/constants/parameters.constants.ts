/**
 * @file     src/features/parameters/constants/parameters.constants.ts
 * @module   Tenant parameters
 * @description
 *   The words and addresses of the three parameter screens.
 *   In plain words: every sentence of the screens is here; the names of the parameters are the same as the server's catalogue.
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

export const PARAMETERS_PATH = '/parameters';
export const HISTORY_PATH = '/parameter-history';
export const PLATFORM_HISTORY_PATH = '/platform/parameter-history';
export const APPROVALS_PATH = '/platform/parameter-approvals';
export const DIRECT_PATH = '/platform/parameter-direct';

/** The four strictness values and (R133) the five photo-quality limits are changed on their own page; they are not listed on Parameters. */
export const STRICTNESS_KEYS: readonly string[] = ['match_threshold_pct', 'min_face_px', 'max_head_angle_deg', 'liveness_threshold_pct', 'min_face_height_percent', 'max_centre_offset_percent', 'max_yaw_deg', 'max_pitch_deg', 'max_roll_deg'];

export const PARAMETER_NAMES: Record<string, string> = {
  check_retention_days: 'Days the check log is kept',
  dashboard_default_days: 'Days shown by the Dashboard at first',
  export_row_limit: 'Rows in one CSV export',
  match_threshold_pct: 'Match strictness',
  min_face_px: 'Minimum face size (pixels)',
  max_head_angle_deg: 'Largest head angle (degrees)',
  liveness_threshold_pct: 'Live-person pass mark',
  min_face_height_percent: 'Smallest face height (percent of the picture)',
  max_centre_offset_percent: 'Largest distance from the centre (percent)',
  max_yaw_deg: 'Largest head turn left or right (degrees)',
  max_pitch_deg: 'Largest head nod up or down (degrees)',
  max_roll_deg: 'Largest head roll (degrees)',
};

/** A value as the person reads it: the two thresholds are kept in hundredths. */
export function showValue(key: string, value: number): string {
  return key.endsWith('_pct') ? (value / 100).toFixed(2) : String(value);
}

const clock = (iso: string | null): string => {
  if (!iso) return '';
  const at = new Date(iso);
  if (Number.isNaN(at.getTime())) return iso;
  return new Date(at.getTime() + 5.5 * 3600 * 1000).toISOString().slice(0, 16).replace('T', ' ') + ' (IST)';
};

export const NOTICE_TEXT = {
  title: 'Decisions on your requests',
  line: (name: string, state: string, newValue: string, when: string, who: string | null) => `Your request to change ${name} to ${newValue} was ${state}${when ? ` on ${when}` : ''}${who ? ` by ${who}` : ''}.`,
  noteLabel: 'Note: ',
  dismiss: 'Got it',
  expired: 'it ran out after 14 days without a decision',
} as const;

export const PARAMETERS_TEXT = {
  title: 'Parameters',
  intro: 'These settings change how your tenant is handled. You ask for a change with a reason; the platform administrator approves or rejects it. Every step is recorded.',
  strictnessNote: 'The four match values are changed on the Match Strictness and Policy page, in the same way.',
  loading: 'Loading the parameters\u2026',
  retry: 'Try again',
  loadFailed: 'The parameters could not be loaded. Try again in a moment.',
  forbidden: 'This page is for your organisation. A platform person reads requests under Parameter Approvals.',
  viewer: 'You can read the parameters. Only an Administrator can ask for a change.',
  columns: ['Parameter', 'Value in force', 'Standard value', 'Allowed range', 'Status'],
  range: (min: number, max: number, unit: string): string => `${min} to ${max} ${unit}`,
  usingDefault: 'Standard value',
  approved: 'Approved value',
  safeDown: 'Only a value up to the standard value can be asked for.',
  safeUp: 'Only a value from the standard value upward can be asked for.',
  waiting: (value: number, when: string, who: string | null): string => `Waiting for approval: ${value}, asked ${when}${who ? ` by ${who}` : ''}.`,
  decision: (state: string, value: number, when: string, who: string | null): string => `Last decision: ${state} (${value}) on ${when}${who ? ` by ${who}` : ''}.`,
  noteLabel: 'Note from the platform administrator: ',
  states: { waiting: 'waiting', approved: 'approved', rejected: 'rejected', withdrawn: 'withdrawn', expired: 'expired' } as Record<string, string>,
  ask: 'Ask for a change',
  withdraw: 'Withdraw',
  withdrawing: 'Withdrawing\u2026',
  formTitle: (name: string): string => `Ask for a change: ${name}`,
  valueLabel: 'New value',
  reasonLabel: 'Reason (3 to 300 characters)',
  send: 'Send for approval',
  sending: 'Sending\u2026',
  cancel: 'Cancel',
  notWhole: 'Enter a whole number.',
  outside: (min: number, max: number): string => `Choose a value from ${min} to ${max}.`,
  unsafe: 'This value is past the standard value in the unsafe direction.',
  same: 'This is the value already in force.',
  reasonShort: 'Give a reason of 3 to 300 characters.',
  sent: 'The request was sent. You will see the decision here.',
  withdrawn: 'The request was withdrawn.',
  errors: {
    invalid: 'The server refused the value or the reason. The page was read again.',
    conflict: 'A request for this parameter is already waiting, or it was decided a moment ago.',
    not_found: 'That request is no longer there.',
    rate_limited: 'Too many requests in the last hour. Try again later.',
    forbidden: 'You cannot change parameters.',
    failed: 'The request could not be completed. Try again in a moment.',
  } as Record<string, string>,
  clock,
} as const;

export const APPROVALS_TEXT = {
  title: 'Parameter Approvals',
  intro: 'Requests from tenant administrators to change a setting. Approve or reject each one; the reason is shown to the tenant.',
  readOnly: 'You can read the requests. Only a Super Administrator decides.',
  loading: 'Loading the requests\u2026',
  retry: 'Try again',
  loadFailed: 'The requests could not be loaded. Try again in a moment.',
  forbidden: 'This page is for platform administrators.',
  filterLabel: 'Show',
  filters: { waiting: 'Waiting', approved: 'Approved', rejected: 'Rejected', expired: 'Expired', withdrawn: 'Withdrawn' } as Record<string, string>,
  empty: 'No requests in this list.',
  columns: ['Tenant', 'Parameter', 'Change', 'Reason', 'Asked', 'Decision'],
  change: (key: string, from: number, to: number): string => `${showValue(key, from)} to ${showValue(key, to)}`,
  asked: (who: string | null, when: string, days: number | null | undefined): string => `${who ?? ''} ${when}${days !== null && days !== undefined ? `, waiting ${days} day${days === 1 ? '' : 's'}` : ''}`.trim(),
  noteLabel: 'Note or reason',
  noteHelp: 'A reason (3 to 300 characters) is needed to reject; a note is optional to approve.',
  approve: 'Approve',
  reject: 'Reject',
  working: 'Working\u2026',
  decided: (state: string, who: string | null, when: string): string => `${state} ${when}${who ? ` by ${who}` : ''}`,
  rowNotes: {
    approved: 'Approved. The new value is in force for the tenant.',
    rejected: 'Rejected. The tenant sees your reason.',
    conflict: 'It was already decided, or the value no longer fits the allowed range.',
    invalid: 'A reason of 3 to 300 characters is needed to reject.',
    forbidden: 'Only a Super Administrator can decide.',
    not_found: 'That request is no longer there.',
    failed: 'The decision could not be saved. Try again in a moment.',
  } as Record<string, string>,
  more: 'Show more',
  clock,
} as const;

export const HISTORY_TEXT = {
  title: 'Parameter History',
  introTenant: 'Every request to change a setting of your tenant, who asked, who decided, and the old and new value.',
  introPlatform: 'Every request of every tenant, with who asked and who decided. Filter by tenant to see one.',
  loading: 'Loading the history\u2026',
  retry: 'Try again',
  loadFailed: 'The history could not be loaded. Try again in a moment.',
  forbidden: 'You cannot read this history.',
  from: 'From',
  to: 'To',
  parameter: 'Parameter',
  allParameters: 'All parameters',
  tenant: 'Tenant',
  tenantAll: 'All tenants',
  tenantTyped: 'Tenant id',
  apply: 'Show',
  badFilter: 'The dates must be in the form YYYY-MM-DD and the tenant id a full id.',
  empty: 'No requests in this period.',
  columns: ['Tenant', 'Parameter', 'Old', 'New', 'State', 'Asked by', 'Asked', 'Decided by', 'Decided', 'Reason', 'Note'],
  more: 'Show more',
  export: 'Export CSV',
  exporting: 'Exporting\u2026',
  exported: 'The CSV was saved.',
  exportErrors: { rate_limited: 'Too many exports in a minute. Wait a little and try again.', invalid: 'The filter was refused. Check the dates.', forbidden: 'You cannot export this history.', failed: 'The export failed. Try again in a moment.' } as Record<string, string>,
  states: { waiting: 'Waiting', approved: 'Approved', rejected: 'Rejected', withdrawn: 'Withdrawn', expired: 'Expired' } as Record<string, string>,
  clock,
} as const;

/** What a person types for a value: the thresholds as decimals (0.42), everything else as a whole number. Returns the stored whole number or null. */
export function readTyped(key: string, typed: string): number | null {
  const t = typed.trim();
  if (key.endsWith('_pct')) return /^\d(\.\d{1,2})?$/.test(t) ? Math.round(Number(t) * 100) : null;
  return /^\d{1,7}$/.test(t) ? Number(t) : null;
}

export const DIRECT_TEXT = {
  title: 'Change a Parameter Directly',
  intro: 'Use this only when a change cannot wait for the usual request, for example one agreed with the tenant by phone. The value takes effect at once, a request of the tenant for the same parameter that is still waiting is closed as superseded, and the change is written to the Parameter History and the audit log with your reason.',
  readOnly: 'You can see the values. Only a Super Administrator can change them.',
  tenantLabel: 'Tenant',
  tenantNone: 'Choose a tenant\u2026',
  loading: 'Loading\u2026',
  retry: 'Try again',
  loadFailed: 'That could not be loaded. Try again in a moment.',
  forbidden: 'This page is for platform administrators.',
  notFound: 'That tenant was not found.',
  columns: ['Parameter', 'Value in force', 'Allowed range', 'Change'],
  change: 'Change',
  valueLabel: 'New value',
  reasonLabel: 'Reason',
  reasonHelp: '3 to 500 characters. It is shown to the tenant in their Parameter History.',
  confirm: 'Set now',
  cancel: 'Cancel',
  working: 'Setting\u2026',
  badValue: (min: string, max: string) => `Enter a value from ${min} to ${max}.`,
  badReason: 'The reason must be 3 to 500 characters.',
  done: (name: string, tenant: string) => `${name} was changed for ${tenant}.`,
  refused: {
    invalid: 'The server did not accept that value or reason. The value must be inside the range and different from the one in force.',
    forbidden: 'You are not allowed to change parameters.',
    not_found: 'That tenant or parameter was not found.',
    conflict: 'Another change was made at the same moment. Look at the value in force and try again.',
    rate_limited: 'Too many requests. Wait a little and try again.',
    failed: 'That did not work. Try again in a moment.',
  } as Record<string, string>,
} as const;
