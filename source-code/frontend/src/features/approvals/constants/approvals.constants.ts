/**
 * @file     src/features/approvals/constants/approvals.constants.ts
 * @module   Approvals
 * @description
 *   The wording of the reset requests page.
 *   In plain words: one place for the texts (suggested wording `[S]`, confirmed with ABC).
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-011
 * @subtask  ST-LGN01-011-FE-06
 * @contract C-LGN01-11
 */
export const APPROVALS_PATH = '/reset-requests';

export const KIND_LABEL: Record<string, string> = { password: 'Password', second_factor: 'Authenticator app', both: 'Password and app' };
export const ROLE_LABEL: Record<string, string> = {
  platform_super_admin: 'Platform Super Administrator',
  platform_support: 'Platform Support',
  tenant_admin: 'Tenant Administrator',
  tenant_viewer: 'Tenant Viewer',
};

export const APPROVAL_TEXT = {
  title: 'Reset Requests',
  intro: 'People who asked for a password or app reset and whom you may approve. Approving sends the one-time link to the address on the account.',
  empty: { title: 'No open requests', body: 'Nobody is waiting for you to approve a reset.' },
  columns: { person: 'Person', role: 'Role', what: 'What to reset', asked: 'Asked', runsOut: 'Runs out', action: 'Action' },
  locked: 'Locked',
  lockedNote: 'A reset does not unlock an account; unlock it here first.',
  unlock: 'Unlock',
  unlocking: 'Unlocking…',
  unlocks: {
    unlocked: 'Unlocked. The person can sign in again.',
    forbidden: 'You may not unlock this person.',
    not_found: 'This request is gone.',
    failed: 'Something went wrong. Nothing was unlocked.',
  },
  approve: 'Approve',
  approving: 'Approving…',
  rows: {
    approved: 'Approved. The link was sent.',
    forbidden: 'You may not approve this request.',
    already_decided: 'This request was already decided.',
    not_found: 'This request is gone.',
    mail_down: 'The mail did not go, so nothing was approved. Try again later.',
    failed: 'Something went wrong. Nothing was approved.',
  },
  loadFailed: 'The list could not be loaded. Check the connection and try again.',
  retry: 'Try again',
  loading: 'Loading…',
} as const;
