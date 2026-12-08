/**
 * @file     src/features/sites/constants/sites.constants.ts
 * @module   Sites
 * @description
 *   Wording of the Sites and Groups page.
 *   In plain words: one text set; a viewer sees the same page without the change buttons.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-04
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN04-006, US-TEN04-007, US-TEN04-008, US-TEN04-009, US-TEN04-010
 * @subtask  ST-TEN04-006-FE-04
 * @contract C-TEN04-01
 */

export const SITES_PATH = '/sites';
export const STATE_LABEL: Record<string, string> = { active: 'Active', deactivated: 'Deactivated' };

export const SITES_TEXT = {
  title: 'Sites and Groups',
  intro: 'The sites and groups of your tenant. A terminal names a group when it checks a person. A deactivated group stops checks at once; its people and their face data are kept.',
  introViewer: 'The sites and groups of your tenant. You can read this list; only a tenant administrator can change it.',
  columns: { name: 'Name', id: 'Group ID', employees: 'Employees', state: 'State', action: 'Action' },
  add: {
    title: 'Add a site or group',
    name: 'Name',
    help: '3 to 60 characters. Two names that differ only by capital letters or spaces count as the same.',
    submit: 'Add',
    adding: 'Adding…',
    outcomes: {
      invalid: 'Enter a name of 3 to 60 characters without < > quotes, semicolons or back-slashes.',
      duplicate: 'A site or group with this name already exists.',
      too_many: 'You have reached the limit of 100 sites and groups.',
      forbidden: 'Only a tenant administrator may add a site or group.',
      failed: 'Something went wrong. Nothing was added.',
    } as Record<string, string>,
    added: 'Added.',
  },
  rename: 'Rename',
  save: 'Save',
  cancel: 'Cancel',
  working: 'Working…',
  renameLabel: 'New name of',
  deactivate: 'Deactivate',
  activate: 'Activate',
  lastActive: 'This is your last active group. Checks that name no group will be refused.',
  changes: {
    renamed: 'Renamed. The group ID did not change.',
    activated: 'Activated. Checks can name this group again.',
    deactivated: 'Deactivated. Checks that name this group are refused; its people are kept.',
    invalid: 'Enter a name of 3 to 60 characters without < > quotes, semicolons or back-slashes.',
    duplicate: 'A site or group with this name already exists.',
    invalid_transition: 'This group is already in that state.',
    forbidden: 'You may not change this entry.',
    failed: 'Something went wrong. Nothing was changed.',
  } as Record<string, string>,
  empty: { title: 'No sites or groups yet', body: 'Add the first one; then people can be put in it and terminals can name it.' },
  emptyViewer: { title: 'No sites or groups yet', body: 'Your tenant administrator has not added one.' },
  loadFailed: 'The list could not be loaded. Check the connection and try again.',
  retry: 'Try again',
  loading: 'Loading…',
} as const;
