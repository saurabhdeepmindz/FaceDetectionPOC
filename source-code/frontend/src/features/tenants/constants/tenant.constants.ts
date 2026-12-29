/**
 * @file     src/features/tenants/constants/tenant.constants.ts
 * @module   Tenant administration
 * @description
 *   Texts and limits of the Create Tenant screen.
 *   In plain words: every sentence of the form and the result page, and the ranges the server also enforces (the server stays the control).
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-01
 * @lld-file docs/modules/PLT/lld/EPIC-PLT-01/LLD-EPIC-PLT-01-tenant-onboarding-and-lifecycle-v0.1.md
 * @pseudo-source docs/modules/PLT/lld/EPIC-PLT-01/pseudo-code/src/features/tenants/constants/tenant.constants.ts
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT01-010
 * @subtask  ST-PLT01-010-FE-04
 * @contract C-PLT01-02
 */

/** The tenant list page (EPIC-PLT-01 story 007; not built yet): where Cancel and Back to Tenant List go. */
export const REASON_MIN = 10;
export const REASON_MAX = 500;

export const TENANT_LIST_PATH = '/platform/tenants';
export const SHORT_CODE_MIN = 2;
export const SHORT_CODE_MAX = 8; // owner decision CD-14: up to 8, as the high-fidelity page says; the server holds the same limit
export const RPM_RANGE = [1, 6000] as const;
export const ALLOWANCE_RANGE = [1, 100_000_000] as const;
export const DEFAULT_RPM = '60';
export const DEFAULT_ALLOWANCE = '300000';

export const REGIONS = [{ value: 'ap-south-1', label: 'India (Mumbai)' }] as const;
export const DELIVERY_OPTIONS = [
  { value: 'cloud_hosted', label: 'Cloud-hosted' },
  { value: 'on_premise', label: 'On-premise' },
] as const;

export const TENANT_TEXT = {
  title: 'Create Tenant',
  intro: 'Enter the company, choose the delivery type and set the starting limits. The first administrator receives a one-time invitation.',
  sections: { company: 'Company', delivery: 'Delivery', limits: 'Starting limits', admin: 'First administrator' },
  deliveryHint: 'Cloud-hosted tenants choose a region; on-premise tenants have none.',
  limitsHint: 'Can be changed later on Tenant Limits and Features.',
  labels: {
    name: 'Company name', shortCode: 'Short code', primaryContact: 'Primary contact name', deliveryType: 'Deployment type', region: 'Region',
    requestsPerMinute: 'Requests per minute per key', monthlyAllowance: 'Monthly check allowance', adminName: 'First administrator, name', adminEmail: 'First administrator, e-mail',
  },
  help: {
    name: 'The legal or trading name of the customer.',
    shortCode: `Letters and digits, up to ${SHORT_CODE_MAX}. Used in the tenant identifier (FR-001.1).`,
    primaryContact: 'Full name of the main contact person at the customer.',
    region: 'One region in Phase 1; an on-premise tenant has no region (P-D3).',
    allowance: 'The tenant administrator is warned at 80% (WF-06).',
    adminEmail: 'A one-time invitation (valid 7 days) sets the password and registers the second factor.',
  },
  errors: {
    name: 'Enter the company name.', shortCode: 'Enter a short code.', shortCodeForm: `Use ${SHORT_CODE_MIN} to ${SHORT_CODE_MAX} letters or digits.`, primaryContact: 'Enter the primary contact name.',
    region: 'Choose a region.', rpm: `Enter a whole number from ${RPM_RANGE[0]} to ${RPM_RANGE[1]}.`, allowance: `Enter a whole number from ${ALLOWANCE_RANGE[0]} to 100,000,000.`,
    adminName: 'Enter the administrator name.', adminEmail: 'Enter a valid e-mail address.', deliveryType: 'Choose a deployment type.', plain: 'Remove line breaks and control characters.',
  },
  submit: 'Create tenant',
  cancel: 'Cancel',
  bannerInvalid: { title: 'Please correct the highlighted fields', body: 'The tenant was not created.' },
  bannerDuplicate: { title: 'Short code already in use', body: 'Choose a different short code; nothing was created.' },
  bannerFailed: { title: 'The tenant was not created', body: 'The service could not complete the request. Nothing was created; try again.' },
  bannerForbidden: { title: 'Not allowed', body: 'Only the Platform Super Administrator can create tenants.' },
  viewOnly: 'Only the Platform Super Administrator can create tenants.',
  crumbs: ['Platform Overview', 'Tenant List and Status', 'Create Tenant'],
} as const;

export const RESULT_TEXT = {
  createdTitle: 'Tenant created',
  nextSteps: 'Next steps',
  steps: [
    { title: 'Tenant created', note: (type: string, region: string) => `${type}${region ? ` \u00b7 ${region}` : ''}` },
    { title: 'Invitation sent', note: () => 'The administrator sets a password and registers the second factor' },
    { title: 'Tenant ready', note: () => 'Sites, groups and API keys are set up by the tenant administrator' },
  ],
  notSentTitle: 'Invitation not sent',
  notSentBody: 'The tenant was created, but the invitation e-mail could not be sent. Send it again.',
  sendAgain: 'Send again',
  resentOk: 'The invitation was sent again.',
  resentFailed: 'The invitation could not be sent. Try again later.',
  alreadyAccepted: 'The administrator has already accepted the invitation.',
  reviewLimits: 'Review limits',
  backToList: 'Back to Tenant List',
} as const;

export const TENANT_INVITATION_TEXT = {
  title: 'Invitation',
  help: 'Send the invitation e-mail to the first administrator of this tenant again. It goes to the address given when the tenant was created.',
  button: 'Send invitation again',
  sent: 'The invitation was sent again.',
  alreadyAccepted: 'The administrator has already accepted the invitation.',
  notSent: 'The invitation could not be sent. Try again later.',
  linkHelp: 'No e-mail? Make a one-time link and hand it to the administrator yourself (your own mail, a message or a call). They open it and choose their own password. A new link cancels the older one.',
  linkButton: 'Make invitation link',
  linkLabel: 'One-time invitation link (shown once, valid 7 days)',
  copy: 'Copy link',
  copied: 'Copied.',
  copyFailed: 'Could not copy; select the link and copy it by hand.',
  hide: 'Hide link',
  linkFailed: 'The link could not be made. Try again later.',
} as const;

export const TENANT_LIST_TEXT = {
  title: 'Tenant List and Status',
  intro: 'See every tenant and change its state.',
  create: 'Create tenant',
  supportNote: 'You can read the list and open Limits. Creating and changing a tenant is for a super administrator.',
  searchLabel: 'Search tenants',
  searchPlaceholder: 'Name or short code',
  statusLabel: 'Status',
  statuses: [
    { value: '', label: 'All statuses' },
    { value: 'active', label: 'Active' },
    { value: 'suspended', label: 'Suspended' },
    { value: 'offboarded', label: 'Offboarded' },
  ],
  columns: { tenant: 'Tenant', code: 'Code', delivery: 'Delivery', status: 'Status' },
  delivery: { cloud_hosted: 'Cloud-hosted', on_premise: 'On-premise' } as Record<string, string>,
  statusName: { active: 'Active', suspended: 'Suspended', offboarded: 'Offboarded' } as Record<string, string>,
  loading: 'Loading the tenants...',
  loadFailed: 'The tenant list could not be loaded.',
  retry: 'Try again',
  forbidden: 'Your role may not open this page.',
  empty: { title: 'No tenants found', body: 'No tenant matches the search or the status. Clear the filter to see all tenants.', clear: 'Clear filter' },
  total: (n: number) => (n === 1 ? '1 tenant' : `${n} tenants`),
  prev: 'Previous',
  next: 'Next',
} as const;

export const TENANT_DETAIL_TEXT = {
  back: 'Back to the tenant list',
  intro: 'The state of the tenant and the limits of its keys.',
  loading: 'Loading the tenant...',
  loadFailed: 'The tenant could not be loaded.',
  notFound: 'This tenant does not exist.',
  forbidden: 'Your role may not open this page.',
  retry: 'Try again',
  viewOnly: 'You can read the state and the limits. Changing them is for a super administrator.',
  facts: { code: 'Code', delivery: 'Delivery', region: 'Region', contact: 'Primary contact name', status: 'Status' },
  state: {
    title: 'State',
    suspend: 'Suspend',
    reactivate: 'Reactivate',
    offboard: 'Offboard',
    suspendNote: 'A suspended tenant cannot make checks until it is reactivated.',
    keptUntil: (day: string) => `Offboarded. The usage records are kept until ${day} and can be removed after that day.` /* [S] suggested wording; the 12-month period is to be confirmed (TBD-PLT01-01) */,
    suspendQuestion: 'Suspend this tenant? Its API calls stop at once and nothing is deleted.',
    reactivateQuestion: 'Reactivate this tenant? Its API calls work again.',
    offboardNote: 'Offboarding cannot be undone. Face templates and API keys are deleted; the usage record is kept for the agreed period. Type the short code to confirm.',
    reasonLabel: 'Reason (required)',
    reasonRequired: `Give a reason of at least ${REASON_MIN} characters.`,
    reasonLeft: (n: number) => `${n} characters left`,
    codeMismatch: (code: string) => `The short code is not the same yet. Type exactly: ${code}. (The tenant number such as TEN-006 is not the short code.)`,
    confirmSuspend: 'Suspend this tenant',
    confirmReactivate: 'Reactivate this tenant',
    confirmLabel: 'Type the short code to confirm',
    confirmOffboard: 'Offboard this tenant',
    cancel: 'Cancel',
    done: { suspended: 'The tenant is suspended.', active: 'The tenant is active again.', offboarded: 'The tenant is offboarded.' } as Record<string, string>,
  },
  limits: {
    title: 'Limits',
    rpm: 'Requests per minute per key',
    allowance: 'Monthly check allowance',
    save: 'Save limits',
    saving: 'Saving...',
    saved: 'The limits are saved.',
    none: 'This tenant has no limits row.',
    rpmRange: 'Enter a whole number from 1 to 6000.',
    allowanceRange: 'Enter a whole number from 1 to 100000000.',
    offboarded: 'An offboarded tenant has fixed limits.',
  },
  remove: {
    title: 'Delete tenant',
    note: 'Permanently delete this tenant and all of its data (users, employees, face templates, API keys, devices, sites and logs). This cannot be undone; the audit log stays and the short code and e-mail addresses can be reused.',
    button: 'Delete tenant',
    question: 'Delete this tenant permanently? All tenant data will be erased at once.',
    reasonLabel: 'Reason (optional)',
    confirmLabel: 'Type the short code to confirm',
    confirmButton: 'Delete tenant permanently',
    cancel: 'Cancel',
  },
  errors: {
    invalid: 'The server did not accept the entry. Check it and try again.',
    not_allowed: 'This is not allowed now. The tenant may have changed; the page shows what it is.',
    not_found: 'This tenant does not exist.',
    forbidden: 'You may not change this tenant.',
    failed: 'Something went wrong. Nothing was changed.',
  } as Record<string, string>,
} as const;

export const TENANT_LIMITS_TEXT = {
  allowanceTitle: 'Allowance this month',
  used: (used: number, allowance: number, percent: number) => `${used.toLocaleString('en-US')} of ${allowance.toLocaleString('en-US')} checks used (${percent}%)`,
  warning: 'Eighty per cent or more of the monthly allowance is used.',
  exhausted: 'The monthly allowance is used up.',
  warned: 'The warning for this month has been raised.',
  noAllowance: 'The allowance figures could not be read.',
  capabilitiesTitle: 'Capabilities',
  capabilitiesHelp: 'A tenant gets only what it bought. A capability that is off is refused whatever the caller sends, from the next request.',
  names: { infrared: 'Infrared check', standalone_liveness: 'Standalone live-person check' } as Record<string, string>,
  save: 'Save capabilities',
  saving: 'Saving...',
  saved: 'The capabilities are saved.',
  loading: 'Loading the capabilities...',
  loadFailed: 'The capabilities could not be loaded.',
  retry: 'Try again',
  forbidden: 'Your role may not read the capabilities.',
  viewOnly: 'Changing the capabilities is for a super administrator.',
  errors: {
    invalid: 'The server did not accept the entry. Check it and try again.',
    not_allowed: 'This is not allowed now. The tenant may have been offboarded.',
    not_found: 'This tenant does not exist.',
    forbidden: 'You may not change this tenant.',
    failed: 'Something went wrong. Nothing was changed.',
  } as Record<string, string>,
} as const;

export const OVERVIEW_TEXT = {
  title: 'Platform Overview',
  intro: 'Tenants, and how much they are using this month.',
  tiles: { active: 'Active', suspended: 'Suspended', offboarded: 'Offboarded', checks: 'Checks this month' },
  busiestTitle: 'Checks this month: busiest tenants',
  busiestNote: 'A check is one verify or identify that compared a face; a check with several photos counts once.',
  noChecks: 'No checks yet this month.',
  share: (p: number): string => `${p}% of all checks`,
  nearTitle: 'Close to their allowance',
  nearNone: 'No tenant is at 80% or more of its monthly allowance.',
  used: (used: number, allowance: number, percent: number): string => `${used.toLocaleString('en-US')} of ${allowance.toLocaleString('en-US')} (${percent}%)`,
  limits: 'Limits',
  usageReport: 'Usage report',
  noTenantsTitle: 'No tenants yet',
  noTenantsHelp: 'Create the first tenant to start. Nothing is counted until a tenant has made checks.',
  createTenant: 'Create tenant',
  viewOnly: 'You are signed in as View-only Support. You can read this page; you cannot create or change tenants.',
  loading: 'Loading the overview…',
  retry: 'Try again',
  loadFailed: 'The overview could not be loaded. Try again in a moment.',
  forbidden: 'This page is for platform administrators.',
} as const;

/** Months the usage records of an offboarded tenant are kept (set per tenant by the platform). */
export const KEEP_RANGE = [1, 120] as const;
/** [S] suggested wording, to be confirmed by ABC. */
export const TENANT_KEEP_TEXT = {
  title: 'Keep period',
  help: 'After the tenant is offboarded its usage records are kept for this many months, then they may be removed. The default is 12. This covers usage records only; photos and face data follow their own rule.',
  months: 'Months to keep (1 to 120)',
  range: 'Enter a whole number from 1 to 120.',
  save: 'Save keep period',
  saving: 'Saving...',
  saved: 'The keep period is saved.',
  errors: {
    invalid: 'The server did not accept the entry. Check it and try again.',
    forbidden: 'Only the Platform Super Administrator can change this.',
    not_found: 'This tenant no longer exists.',
    failed: 'The keep period was not saved. Try again.',
  } as Record<string, string>,
} as const;
