/**
 * @file     src/features/authsettings/constants/authsettings.constants.ts
 * @module   Sign-in settings
 * @description
 *   The words and the address of the Sign-in Settings page.
 *   In plain words: every text of the page is here.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-005
 * @subtask  ST-LGN01-005-FE-01
 * @contract C-LGN01-05
 */

export const AUTH_SETTINGS_PATH = '/platform/sign-in-settings';
export const AUTH_SETTINGS_API = '/admin/v1/platform/auth-settings';

export const AUTH_SETTINGS_TEXT = {
  title: 'Sign-in Settings',
  intro: 'The limits that protect every sign-in on the platform. A change applies from the next sign-in or the next wrong try, to every tenant and every platform administrator, and is written to the Action Log.',
  readOnly: 'You can see the settings. Only a Super Administrator can change them.',
  loading: 'Loading the settings\u2026',
  retry: 'Try again',
  loadFailed: 'The settings could not be loaded. Try again in a moment.',
  forbidden: 'This page is for platform administrators.',
  rangeHelp: (min: number, max: number, def: number) => `A whole number from ${min} to ${max}. The built-in value is ${def}.`,
  bad: (min: number, max: number) => `Enter a whole number from ${min} to ${max}.`,
  save: 'Save',
  saving: 'Saving\u2026',
  reset: 'Back to the built-in values',
  saved: 'Saved. The new limits apply from now on.',
  unchanged: 'Nothing was changed.',
  refused: {
    invalid: 'The server did not accept those numbers. Check the ranges.',
    forbidden: 'You are not allowed to change these settings.',
    rate_limited: 'Too many requests. Wait a little and try again.',
    failed: 'That did not work. Try again in a moment.',
  } as Record<string, string>,
} as const;
