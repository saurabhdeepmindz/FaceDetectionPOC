/**
 * @file     src/features/employees/constants/employees.constants.ts
 * @module   Employees
 * @description
 *   Wording of the Employee List page.
 *   In plain words: one text set; a viewer sees the same page without the change buttons.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-02
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN02-005, US-TEN02-006, US-TEN02-007, US-TEN02-009
 * @subtask  ST-TEN02-005-FE-04
 * @contract C-TEN02-01
 */

export const EMPLOYEES_PATH = '/employees';

export const SORT_OPTIONS = [
  { value: 'employee_id:asc', label: 'Employee ID, A to Z' },
  { value: 'employee_id:desc', label: 'Employee ID, Z to A' },
  { value: 'name:asc', label: 'Name, A to Z' },
  { value: 'name:desc', label: 'Name, Z to A' },
] as const;
export const STATE_OPTIONS = [
  { value: 'all', label: 'All states' },
  { value: 'active', label: 'Active' },
  { value: 'deactivated', label: 'Deactivated' },
] as const;

export const EMPLOYEES_TEXT = {
  title: 'Employee List',
  intro: 'The people of your tenant. Search by employee ID, name or group, and filter by state or group. A deactivated person is no longer recognised; their face data and records are kept.',
  introViewer: 'The people of your tenant. You can search and read this list; only a tenant administrator can change it.',
  filters: { search: 'Search', searchHelp: 'Employee ID, name or group name', state: 'State', group: 'Group', allGroups: 'All groups', sort: 'Sort', apply: 'Search', applying: 'Searching…' },
  columns: { id: 'Employee ID', name: 'Name', group: 'Group', face: 'Face data', state: 'State', action: 'Action' },
  face: { yes: 'Yes', no: 'No' },
  state: { active: 'Active', deactivated: 'Deactivated' } as Record<string, string>,
  noGroup: 'Not in a listed group',
  more: 'Show more',
  loadingMore: 'Loading…',
  edit: 'Edit',
  save: 'Save',
  saving: 'Saving…',
  cancel: 'Cancel',
  editFields: { name: 'Name', group: 'Group', details: 'Custom details' },
  deactivate: 'Deactivate',
  activate: 'Activate',
  working: 'Working…',
  erase: 'Delete data',
  eraseAsk: 'Delete this person and all of their face data for good? This cannot be undone.',
  eraseConfirm: 'Yes, delete for good',
  changes: {
    edited: 'Saved. The face data was not touched.',
    activated: 'Activated. The person is recognised again.',
    erased: 'Deleted. The person and every face version are gone for good. A deletion record was kept (no name, no face data).',
    deactivated: 'Deactivated. The person is no longer recognised; their face data is kept.',
    invalid: 'Check the name (1 to 100 characters), the group (an active group) and the details (up to 500 characters; no < or >).',
    changed: 'This person was changed by someone else since you opened the list. Search again, then edit.',
    id_in_group: 'Another person with this employee ID is already in that group.',
    invalid_transition: 'This person is already in that state. Search again.',
    not_found: 'This person is gone. Search again.',
    forbidden: 'You may not change this person.',
    failed: 'Something went wrong. Nothing was changed.',
  } as Record<string, string>,
  empty: { title: 'No employees found', body: 'Nobody matches this search. Clear the search or the filters.' },
  emptyFirst: { title: 'No employees yet', body: 'People appear here once they are enrolled by a terminal or uploaded.' },
  loadFailed: 'The list could not be loaded. Check the connection and try again.',
  retry: 'Try again',
  loading: 'Loading…',
} as const;
