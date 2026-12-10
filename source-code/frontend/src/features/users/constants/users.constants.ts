/**
 * @file     src/features/users/constants/users.constants.ts
 * @module   Users
 * @description
 *   Wording of the user list pages.
 *   In plain words: one text set; the title and the sentence under it depend on whose list it is.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-003
 * @subtask  ST-LGN01-003-FE-04
 * @contract C-LGN01-03
 */

export const TENANT_USERS_PATH = '/users';
export const PLATFORM_USERS_PATH = '/platform/administrators';

export const ROLE_LABEL: Record<string, string> = {
  platform_super_admin: 'Platform Super Administrator',
  platform_support: 'Platform Support',
  tenant_admin: 'Tenant Administrator',
  tenant_viewer: 'Tenant Viewer',
};
export const STATUS_LABEL: Record<string, string> = {
  active: 'Active',
  invited: 'Invited',
  locked: 'Locked',
  disabled: 'Disabled',
};

export const USERS_TEXT = {
  tenant: {
    title: 'Tenant Users and Roles',
    intro: 'The viewers of your tenant. Unlock a person who locked their account with wrong passwords, or disable a person who should no longer sign in.',
  },
  platform: {
    title: 'Platform Administrator Users',
    intro: 'The tenant administrators and the platform users you manage. Unlock a person who locked their account with wrong passwords, or disable a person who should no longer sign in.',
  },
  rolesNote: 'Roles: Administrator changes settings. Viewer reads Dashboard, Usage, Audit log and Accuracy and speed, and changes nothing; the other menu items are hidden for a Viewer (T-D9).',
  columns: { person: 'Person', role: 'Role', state: 'State', action: 'Action' },
  locked: 'Locked',
  unlock: 'Unlock',
  unlocking: 'Unlocking…',
  disable: 'Disable',
  enable: 'Enable',
  working: 'Working…',
  resend: 'Send again',
  cancelInvitation: 'Cancel invitation',
  cancelled: 'Cancelled',
  roleLabel: 'Role of',
  remove: 'Remove',
  resetFactor: 'Reset second factor',
  cancel: 'Cancel',
  confirm: {
    remove: (name: string) => `Remove ${name}? They can no longer sign in and their sessions end now. Their name stays in the action log.`,
    removeYes: 'Yes, remove',
    reset: (name: string) => `Reset the second factor of ${name}? They are signed out and sent an e-mail link to register a new one.`,
    resetYes: 'Yes, reset',
  },
  removedNotice: (name: string) => `${name} was removed. They can no longer sign in.`,
  readOnly: {
    title: 'View-only Support',
    body: 'You can see this list. Adding, unlocking, removing and changing administrators are not available to your role.',
  },
  invite: {
    title: 'Invite a person',
    address: 'E-mail address',
    role: 'Role',
    send: 'Send invitation',
    sending: 'Sending…',
    outcomes: {
      invited: 'Invitation sent to',
      forbidden: 'You may not invite this role.',
      conflict: 'That address already has an account.',
      mail_failed: 'The invitation e-mail could not be sent, so nothing was saved. Try again later.',
      invalid: 'Enter a valid e-mail address.',
      failed: 'Something went wrong. No invitation was sent.',
    } as Record<string, string>,
    options: {
      tenant: [{ value: 'tenant_viewer', label: 'Tenant Viewer' }],
      platform: [
        { value: 'platform_support', label: 'Platform Support' },
        {
          value: 'platform_super_admin',
          label: 'Platform Super Administrator',
        },
      ],
    },
  },
  roleOptions: {
    tenant: [
      { value: 'tenant_viewer', label: 'Tenant Viewer' },
      { value: 'tenant_admin', label: 'Tenant Administrator' },
    ],
    platform: [
      { value: 'platform_support', label: 'Platform Support' },
      { value: 'platform_super_admin', label: 'Platform Super Administrator' },
    ],
  },
  changes: {
    disabled: 'Disabled. The person is signed out and cannot sign in.',
    enabled: 'Enabled. The person can sign in again.',
    forbidden: 'You may not change this person.',
    role_changed: 'Role changed. The person signs in again to use it.',
    sent: 'Invitation sent again. The earlier link no longer works.',
    cancelled: 'Invitation cancelled. The account was removed.',
    conflict: 'This person has already signed in, so there is no invitation to change.',
    mail_failed: 'The e-mail could not be sent. The earlier link still works. Try again later.',
    factor_reset: 'Second factor reset. The person is signed out and was sent an e-mail link to register a new one.',
    nothing_to_reset: 'This person has not finished setting up the account, so there is no second factor to reset.',
    factor_mail_failed: 'The e-mail could not be sent, so nothing was changed. Try again later.',
    last_super_admin: 'This change is not allowed. Make another administrator a Super Administrator first.',
    last_tenant_admin: 'This change is not allowed. Invite another Administrator for this tenant first.',
    not_found: 'This account is gone.',
    failed: 'Something went wrong. Nothing was changed.',
  } as Record<string, string>,
  unlocks: {
    unlocked: 'Unlocked. The person can sign in again.',
    forbidden: 'You may not unlock this person.',
    not_found: 'This account is gone.',
    failed: 'Something went wrong. Nothing was unlocked.',
  } as Record<string, string>,
  empty: {
    title: 'No accounts',
    body: 'There is nobody here for you to manage yet.',
  },
  loadFailed: 'The list could not be loaded. Check the connection and try again.',
  retry: 'Try again',
  loading: 'Loading…',
} as const;
