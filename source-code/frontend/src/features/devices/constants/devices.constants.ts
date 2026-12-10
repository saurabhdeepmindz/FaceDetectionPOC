/**
 * @file     src/features/devices/constants/devices.constants.ts
 * @module   Device registry
 * @description
 *   The address and the words of the Devices page.
 *   In plain words: one place for the text; times are shown in IST.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-API-10
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-API10-003, US-API10-005
 * @subtask  ST-API10-003-FE-02
 * @contract C-API10-03
 */

export const DEVICES_PATH = '/devices';
export const NAME_MIN = 2;
export const NAME_MAX = 80;
export const LIMIT_MIN = 1;
export const LIMIT_MAX = 100000;

export const limitOk = (text: string): boolean => /^\d{1,6}$/.test(text.trim()) && Number(text) >= LIMIT_MIN && Number(text) <= LIMIT_MAX;

export const clock = (iso: string | null): string => {
  if (iso === null) return '\u2014';
  const at = new Date(iso);
  if (Number.isNaN(at.getTime())) return iso;
  return new Date(at.getTime() + 5.5 * 3600 * 1000).toISOString().slice(0, 16).replace('T', ' ') + ' (IST)';
};

export const nameOk = (name: string): boolean => {
  const t = name.trim();
  return t.length >= NAME_MIN && t.length <= NAME_MAX;
};

export const DEVICES_TEXT = {
  title: 'Devices',
  intro: 'The cameras and terminals that send photos to this account. Add a device, give its pairing code to the person who sets it up, and revoke it when it is lost or no longer used. The code works once and runs out after 15 minutes.',
  readOnly: 'You can see the devices. Only a Tenant Administrator can add or change them.',
  loading: 'Loading the devices\u2026',
  retry: 'Try again',
  loadFailed: 'The devices could not be loaded. Try again in a moment.',
  forbidden: 'This page is for the people of a tenant.',
  empty: 'No device has been added yet.',
  addTitle: 'Add a device',
  nameLabel: 'Device name',
  nameHelp: '2 to 80 characters, for example "Front desk camera".',
  typeLabel: 'Device type',
  add: 'Add device',
  badName: 'The name must be 2 to 80 characters.',
  columns: ['Name', 'Type', 'Status', 'Added by', 'Added', 'Paired', 'Last seen', 'Request limit', 'Actions'],
  status: { pending: 'Waiting to be paired', active: 'Paired', revoked: 'Revoked' } as Record<string, string>,
  codeTitle: 'Pairing code',
  codeNote: (name: string, until: string) => `Give this code to the person setting up "${name}". It is shown only now, works once and runs out at ${until}.`,
  codeDone: 'I have noted the code',
  rename: 'Rename',
  save: 'Save',
  cancel: 'Cancel',
  revoke: 'Revoke',
  revokeAsk: 'Revoke this device? It stops working at once and cannot be paired again.',
  revokeYes: 'Yes, revoke',
  newCode: 'New code',
  limitNone: 'Same as the account',
  limitValue: (n: number) => `${n} a minute`,
  limitButton: 'Limit',
  limitLabel: 'Requests a minute',
  limitHelp: 'A whole number from 1 to 100000. It can only lower the limit of the account, never raise it.',
  limitBad: 'Enter a whole number from 1 to 100000.',
  limitClear: 'Use the account limit',
  refused: {
    invalid: 'The server did not accept that. Check the name and the type.',
    conflict: 'That cannot be done to this device now, or the most devices allowed is reached.',
    not_found: 'That device was not found. The list has been refreshed.',
    rate_limited: 'Too many requests. Wait a little and try again.',
    forbidden: 'You are not allowed to do that.',
    failed: 'That did not work. Try again in a moment.',
  } as Record<string, string>,
} as const;
