/**
 * @file     src/features/policy/constants/groupLimits.constants.ts
 * @module   Match policy
 * @description
 *   The words of the group gate limits section.
 *   In plain words: every text the section shows, in one place.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-API-04
 * @pseudo-source none (R125)
 * @lld-synced v0.1
 * @status   built
 * @story    US-API04-003, US-API04-004
 * @subtask  ST-API04-004-FE-02
 * @contract C-API04-03, C-API04-04
 */
import type { LimitName } from '../services/groupLimits.service';

export const GROUP_LIMITS_TEXT = {
  title: 'Gate limits for each group',
  intro: 'Each group (gate or entrance) can have its own limits for the photo check at the camera. A limit you leave empty uses the standard value. The platform sets the allowed range of each limit; a change takes effect within 30 seconds, is saved at once and is recorded with who changed it.',
  loading: 'Loading the group limits\u2026',
  none: 'No group has limits of its own. Every group uses the standard values.',
  groupLabel: 'Group (as used by the terminal)',
  groupHelp: 'Letters, digits, underscore and dash, up to 64.',
  standard: (value: number): string => `Standard ${value}`,
  range: (min: number, max: number): string => `Allowed ${min} to ${max}`,
  colGroup: 'Group',
  colLimits: 'Own limits',
  colChanged: 'Last changed',
  save: 'Save limits',
  edit: 'Edit',
  reset: 'Use the standard values',
  saved: (group: string): string => `Limits saved for ${group}.`,
  resetDone: (group: string): string => `${group} uses the standard values again.`,
  nothing: 'Enter at least one limit.',
  errors: {
    invalid: 'A limit is outside its allowed range, is not a number, or the group name is not valid. Check the ranges shown and try again. Nothing was saved.',
    forbidden: 'Only the Administrator of your organisation can change gate limits.',
    unknown: 'That group has no limits of its own.',
    failed: 'The limits could not be saved or loaded. Try again in a moment.',
  } as Record<string, string>,
  limits: {
    min_height_pct: { label: 'Smallest face height (% of the picture)' },
    min_height_px: { label: 'Smallest face height (pixels)' },
    max_centre_offset_pct: { label: 'Furthest from the centre (%)' },
    max_yaw: { label: 'Head turned left or right (degrees)' },
    max_pitch: { label: 'Head up or down (degrees)' },
    max_roll: { label: 'Head tilted sideways (degrees)' },
    dominance_ratio: { label: 'How much larger the front face must be (times)' },
    min_confidence: { label: 'Face detection confidence' },
  } as Record<LimitName, { label: string }>,
} as const;
