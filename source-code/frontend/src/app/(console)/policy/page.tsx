/**
 * @file     src/app/(console)/policy/page.tsx
 * @module   Match policy
 * @description
 *   The Match Strictness and Policy page of the console.
 *   In plain words: the default export shows `MatchPolicyRoute`; an ended session opens the Session ended page with this page as the one to return to.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-06
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN06-005
 * @subtask  ST-TEN06-005-FE-06
 * @contract C-TEN06-01
 */
'use client';

import { useRouter } from 'next/navigation';
import { useCallback } from 'react';

import { ROUTES } from '../../../constants/addressMap';
import { MatchPolicyRoute, POLICY_PATH } from '../../../features/policy';

/**
 * @class page
 * @story US-TEN06-005
 * @subtask ST-TEN06-005-FE-06
 * In plain words: the page behind the Match Strictness and Policy menu item.
 */
export default function MatchPolicyScreen() {
  const router = useRouter();
  const toEnded = useCallback(() => router.replace(`${ROUTES.sessionEnded}?return_to=${encodeURIComponent(POLICY_PATH)}`), [router]);
  return <MatchPolicyRoute onSessionEnded={toEnded} />;
}
