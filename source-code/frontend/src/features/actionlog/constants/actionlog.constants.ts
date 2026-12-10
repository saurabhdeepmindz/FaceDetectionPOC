/**
 * @file     src/features/actionlog/constants/actionlog.constants.ts
 * @module   Platform action log
 * @description
 *   The words and address of the Action Log screen.
 *   In plain words: every sentence of the screen is here.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-04
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT04-007
 * @subtask  ST-PLT04-007-FE-01
 * @contract C-PLT04-07
 */

export const ACTION_LOG_PATH = '/platform/action-log';

const clock = (iso: string): string => {
  const at = new Date(iso);
  if (Number.isNaN(at.getTime())) return iso;
  return new Date(at.getTime() + 5.5 * 3600 * 1000).toISOString().slice(0, 16).replace('T', ' ') + ' (IST)';
};

export const ACTION_LOG_TEXT = {
  title: 'Action Log',
  intro: 'What platform administrators did: sign-ins, additions, role changes, unlocks, removals and resets, newest first. Names are shortened. Nothing here can be changed or deleted.',
  readOnly: 'You can read the log. Entries cannot be changed from the console.',
  loading: 'Loading the log\u2026',
  retry: 'Try again',
  loadFailed: 'The log could not be loaded. Try again in a moment.',
  forbidden: 'This page is for platform administrators.',
  from: 'From',
  to: 'To',
  apply: 'Show',
  badFilter: 'The dates must be in the form YYYY-MM-DD, the first day not after the last, within the last 365 days.',
  refused: 'The server refused the dates. Check them and try again.',
  empty: 'No entries in this period.',
  columns: ['When', 'Who', 'What', 'On', 'Result'],
  more: 'Show more',
  clock,
} as const;
