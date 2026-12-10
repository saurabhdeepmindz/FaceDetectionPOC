/**
 * @file     src/features/api-keys/constants/keys.constants.ts
 * @module   ApiKeys
 * @description
 *   Wording of the API keys page.
 *   In plain words: one text set; the scopes a key may carry are enrolment and recognition.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-05
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN05-001, US-TEN05-002, US-TEN05-003
 * @subtask  ST-TEN05-001-FE-04
 * @contract C-TEN05-01
 */

export const API_KEYS_PATH = '/api-keys';

export const SCOPE_OPTIONS = [
  { value: 'enroll', label: 'Enrolment' },
  { value: 'recognize', label: 'Recognition' },
  { value: 'erase', label: "Erase people's data" },
] as const;
export const SCOPE_LABEL: Record<string, string> = { enroll: 'Enrolment', recognize: 'Recognition', erase: "Erase people's data" };
export const STATUS_LABEL: Record<string, string> = { active: 'Active', revoked: 'Revoked' };

export const KEYS_TEXT = {
  title: 'API Keys',
  intro: 'The keys your devices and systems use to call the face service. A key can enrol people, recognise them, erase the data of a person, or any mix. Revoking a key stops it for good; a device stops being accepted within a minute.',
  columns: { label: 'Label', keyId: 'Key ID', scopes: 'Allowed', state: 'State', created: 'Made', used: 'Last used', action: 'Action' },
  never: 'Never',
  create: {
    title: 'Make a key',
    label: 'Label',
    labelHelp: 'A name you will recognise, for example the gate or the terminal.',
    scopes: 'What the key may do',
    submit: 'Make key',
    making: 'Making…',
    outcomes: {
      forbidden: 'Only a tenant administrator may make a key.',
      invalid: 'Enter a label of up to 100 characters (letters, numbers, spaces and . , - _ only) and pick at least one thing the key may do.',
      failed: 'Something went wrong. No key was made.',
    } as Record<string, string>,
  },
  secret: {
    title: 'Your new key',
    warning: 'Copy this key now. It is shown only once; we keep only a fingerprint and cannot show it again.',
    copy: 'Copy key',
    copied: 'Copied',
    copyFailed: 'Copy did not work. Select the key and copy it by hand.',
    done: 'I have saved it',
  },
  revoke: 'Revoke',
  revoking: 'Revoking…',
  confirm: { ask: 'Revoke this key? Anything that uses it stops working.', yes: 'Yes, revoke', no: 'Keep it' },
  changes: {
    revoked: 'Revoked. The key no longer works.',
    forbidden: 'You may not revoke this key.',
    conflict: 'This key was already revoked.',
    failed: 'Something went wrong. The key was not changed.',
  } as Record<string, string>,
  empty: { title: 'No keys yet', body: 'Make a key to let a device or a system call the face service.' },
  loadFailed: 'The keys could not be loaded. Check the connection and try again.',
  retry: 'Try again',
  loading: 'Loading…',
} as const;
