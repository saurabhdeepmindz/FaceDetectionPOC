/**
 * @file     src/features/policy/constants/policy.constants.ts
 * @module   Match policy
 * @description
 *   The words of the Match Strictness and Policy page.
 *   In plain words: every sentence of the page is here; the server's numbers are put into them.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-06
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN06-005, US-TEN06-006, US-TEN06-007, US-TEN06-008, US-TEN06-009
 * @subtask  ST-TEN06-005-FE-02
 * @contract C-TEN06-01, C-TEN06-02
 */
import type { PolicyField } from '../types/policy.types';

export const POLICY_PATH = '/policy';

/** R133: the values filled in by the preset button (tested on the photos of the December 2026 customer testing); each is inside the platform range. */
export const PHONE_PHOTO_PRESET: Record<PolicyField, number> = {
  match_threshold: 0.5,
  min_face_px: 60,
  max_head_angle_deg: 35,
  liveness_threshold: 0.5,
  min_face_height_percent: 15,
  max_centre_offset_percent: 35,
  max_yaw_deg: 35,
  max_pitch_deg: 35,
  max_roll_deg: 25,
};

export const POLICY_TEXT = {
  title: 'Match Strictness and Policy',
  intro: 'Ask for different check values within the limits the platform administrator set. A change takes effect when the platform administrator approves it. The values are for the whole tenant.',
  loading: 'Loading the policy\u2026',
  retry: 'Try again',
  loadFailed: 'The policy could not be loaded. Try again in a moment.',
  forbidden: 'This page is for the Administrator of your organisation.',
  defaultsInUse: 'No change has been saved yet. The standard values are in use.',
  lastChange: (at: string): string => `Last changed on ${at} (IST).`,
  record: 'Who asked, who decided, when, the old and the new value are recorded for every change.',
  fields: {
    match_threshold: { label: 'Match strictness', help: 'Higher is stricter.', step: 0.01 },
    min_face_px: { label: 'Minimum face size (pixels)', help: 'A smaller face is refused.', step: 1 },
    max_head_angle_deg: { label: 'Largest head angle (degrees)', help: 'A head turned further is refused.', step: 1 },
    liveness_threshold: { label: 'Live-person pass mark', help: 'How sure the live-person check must be before a face counts.', step: 0.01 },
    min_face_height_percent: { label: 'Smallest face height (percent of the picture)', help: 'A face that fills less of the picture height is refused as too far.', step: 1 },
    max_centre_offset_percent: { label: 'Largest distance from the centre (percent)', help: 'A face further from the middle of the picture is refused.', step: 1 },
    max_yaw_deg: { label: 'Largest head turn left or right (degrees)', help: 'A head turned further to a side is refused.', step: 1 },
    max_pitch_deg: { label: 'Largest head nod up or down (degrees)', help: 'A head tilted further up or down is refused.', step: 1 },
    max_roll_deg: { label: 'Largest head roll (degrees)', help: 'A head tilted further towards a shoulder is refused.', step: 1 },
  } as Record<PolicyField, { label: string; help: string; step: number }>,
  groupMatch: 'Matching and the live-person check',
  groupPhoto: 'Photo quality limits',
  groupPhotoHelp: 'These decide which photos are refused before a face is matched. The standard values suit a person standing at a terminal; photos taken on phones or by a wall camera usually need wider limits.',
  presetButton: 'Fill in the values for photos from phones',
  presetNote: 'Fills the form with values tested on photos taken on phones in the field. Nothing is sent until you ask for approval; you can change any value first.',
  slider: (label: string): string => `${label} slider`,
  range: (min: number, max: number): string => `Allowed range ${min} to ${max}, set by the platform administrator.`,
  notNumber: 'Enter a number.',
  whole: 'Enter a whole number.',
  outside: (min: number, max: number): string => `Value outside the allowed range. Choose a value from ${min} to ${max}.`,
  save: 'Ask for approval',
  saving: 'Sending\u2026',
  reasonLabel: 'Reason for the change (3 to 300 characters)',
  reasonHelp: 'The platform administrator reads this before deciding.',
  waitingNote: (value: number): string => `A change to ${value} is waiting for approval. Until it is decided the value in force stays as shown.`,
  cancel: 'Cancel',
  noChange: 'Nothing has changed.',
  saved: (names: string[]): string => `Asked for approval: ${names.join(', ')}. You can follow it under Parameters and in the parameter history.`,
  saveErrors: {
    invalid: 'The server refused a value or the reason. The allowed ranges were read again; check the values and ask again.',
    conflict: 'A change for one of these values is already waiting for approval. Withdraw it under Parameters or wait for the decision.',
    rate_limited: 'Too many requests in the last hour. Try again later.',
    forbidden: 'You cannot ask for a change of the policy.',
    failed: 'The request could not be sent. Try again in a moment.',
  } as Record<string, string>,
  clock: (iso: string): string => {
    const at = new Date(iso);
    if (Number.isNaN(at.getTime())) return iso;
    return new Date(at.getTime() + 5.5 * 3600 * 1000).toISOString().slice(0, 16).replace('T', ' ');
  },
} as const;
