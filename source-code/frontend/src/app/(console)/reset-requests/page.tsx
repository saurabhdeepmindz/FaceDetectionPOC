/**
 * @file     src/app/(console)/reset-requests/page.tsx
 * @module   Approvals
 * @description
 *   The reset requests page of the console.
 *   In plain words: the default export shows `ResetRequestsRoute`; an ended session opens the Session ended page with this page as the one to return to.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-011
 * @subtask  ST-LGN01-011-FE-08
 * @contract C-LGN01-11
 */
'use client';

import { useRouter } from 'next/navigation';
import { useCallback } from 'react';

import { ROUTES } from '../../../constants/addressMap';
import { ResetRequestsRoute } from '../../../features/approvals';
import { APPROVALS_PATH } from '../../../features/approvals/constants/approvals.constants';

/**
 * @class page
 * @story US-LGN01-011
 * @subtask ST-LGN01-011-FE-08
 * In plain words: the page behind the Reset Requests menu item.
 */
export default function ResetRequestsScreen() {
  const router = useRouter();
  const toEnded = useCallback(() => router.replace(`${ROUTES.sessionEnded}?return_to=${encodeURIComponent(APPROVALS_PATH)}`), [router]);
  return <ResetRequestsRoute onSessionEnded={toEnded} />;
}
